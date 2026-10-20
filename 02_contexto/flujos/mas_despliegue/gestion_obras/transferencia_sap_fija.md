---
flow_id: "FLUJO-MAS-GES-TRANSF-SAP-FIJA"
name: "Flujo de Gestión de Obras: Transferencia y Conciliación SAP Fija v2"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-017"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-FIN-001"
legacy_trace:
  route: "sapfiv2"
  permission_db_id: 322
  module_parent_id: 321
  controller: "controllers/cf_tranferencias/C_tranferencia_sap_fija_v2.php"
  view: "views/vf_tranferencias/v_tranferencia_sap_fija_v2.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Transferencia y Conciliación SAP Fija v2

> **Identificador:** `FLUJO-MAS-GES-TRANSF-SAP-FIJA`  
> **Propósito Operativo:** Administrar la consola de conciliación, auditoría y reprocesamiento de tramas de interfaz transaccional entre HubLean y SAP ERP (módulos MM/PS) a través de la pasarela **SAP Fija v2**. Este flujo permite monitorear el estado de sincronización de las Solicitudes de Pedido (Solped), Códigos de Pedido / Órdenes de Compra y Hojas de Entrada de Servicios (HES) generadas para las obras de telecomunicaciones, identificando discrepancias de comunicación, tramas encoladas o respuestas de error de SAP para su reenvío atómico y consistencia contable.  
> **Ruta Legacy de Acceso:** Menú Principal -> Transferencia + Despliegues -> *Sap Fija* (`/sapfiv2`) | Permiso DB: `322` (Padre `321`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Garantizar la consistencia bidireccional entre las transacciones operativas de HubLean y los registros contables en SAP ERP:

1. **MONITOREO DE TRAMAS TRANSACCIONALES SAP FIJA V2 (`/sapfiv2`):**  
   Grilla interactiva que consolida: Itemplan, Subproyecto, EECC, Número de Solicitud OC, Pedido SAP, Estado de Trama (`PENDIENTE`, `ENVIADO`, `PROCESADO`, `ERROR`), Mensaje de Respuesta RFC y Timestamp.
2. **AUDITORÍA DE DISCREPANCIAS Y LOGS DE INTERFAZ:**  
   Inspección del payload JSON/XML exacto transmitido y recibido de SAP en `sap_detalle` y `sap_fija`, facilitando el diagnóstico de inconsistencias por centros de costo, PEPs bloqueadas o partidas no homologadas.
3. **REPROCESO Y REENVÍO ATÓMICO DE TRAMAS:**  
   Mecanismo de reintento para aquellas transacciones caídas por timeout de red o mantenimiento temporal de los servidores centrales de SAP.
4. **TRAZABILIDAD INMUTABLE:**  
   Registro de cada intento de transferencia en `log_tranferencia_wu` con el usuario que forzó la sincronización.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Integración / Sistemas | Gestor Financiero / GETEC | Administrador de Despliegue | HubLean / Backend Core | SAP ERP (Middleware / RFC) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Monitoreo de Tramas** | **A / R** | C | I | **S** (Grilla Tramas) | **S** (Respuestas SAP) |
| **2. Diagnóstico de Errores** | **A / R** | C | I | **S** (Visor Payload) | - |
| **3. Reprocesamiento y Reintento**| **A / R** | I | I | **R** (Ejecuta RFC) | **R** (Valida y Persiste) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Consulta de Tramas (DB 322)"]
        start_node(["🟢 Inicio: Acceso a Transferencia SAP Fija v2"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 322?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola de Transferencias SAP"]
        load_console --> apply_filters["🔍 Filtrar por Itemplan, Pedido SAP, Estado de Trama, Rango Fechas"]
        apply_filters --> render_grid["📊 Desplegar Grilla de Tramas SAP Fija v2"]
    end

    subgraph S2 ["2. Auditoría y Diagnóstico de Respuestas"]
        render_grid --> check_row{"❓ ¿Estado de la Fila Seleccionada?"}
        check_row -- "Procesado / OK" --> view_details["✅ Visualizar Detalle y Nro de Pedido Confirmado"]
        check_row -- "Error / Fallido" --> view_error["⚠️ Inspeccionar Mensaje de Error RFC retornado por SAP"]
        
        view_error --> decide_retry{"❓ ¿Error de Conectividad o Datos Subsanables?"}
        decide_retry -- "No: Requiere Corrección Funcional" --> notify_admin["📢 Escalar a Finanzas para Corrección de PEP/Cesta"]
        decide_retry -- "Sí: Reintentable" --> trigger_retry["👆 Clic en 'Reintentar Trama'"]
    end

    subgraph S3 ["3. Reprocesamiento y Sincronización"]
        trigger_retry --> send_rfc["⚙️ Re-enviar Solicitud a Pasarela SAP RFC"]
        send_rfc --> eval_response{"❓ ¿Respuesta SAP Exitosa?"}
        eval_response -- "Sí" --> upd_ok["📝 UPDATE sap_detalle: SET flg_estado = PROCESADO"]
        eval_response -- "No" --> upd_fail["📝 Registrar Nuevo Log de Error en sap_detalle"]
        
        upd_ok --> log_audit["📝 Inserción en log_tranferencia_wu"]
        upd_fail --> log_audit
        log_audit --> refresh_table["🔄 Refrescar Grilla"]
        refresh_table --> end_node(["🔴 Fin: Operación Concluida"])
        view_details --> end_node
        notify_admin --> end_node
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Integración
    participant UI as Consola Web (/sapfiv2)
    participant Core as Backend HubLean (C_tranferencia_sap_fija_v2)
    participant SAPService as Middleware SAP RFC
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /sapfiv2
    UI->>Core: 2. GET /sapfiv2
    Core->>Core: 3. Validar sesión y permiso DB 322
    Core-->>UI: 4. Carga interfaz con lista de tramas y estados

    Operador->>UI: 5. Clic en "Reintentar Trama" sobre una fila con error
    UI->>Core: 6. POST /actualizarTramaSapFija (idSapDetalle, itemplan)
    Core->>DB: 7. SELECT * FROM sap_detalle WHERE id = ?
    DB-->>Core: 8. Carga payload original
    Core->>SAPService: 9. Invocación RFC BAPI (BAPI_PO_CREATE1 / Solped)
    SAPService-->>Core: 10. Respuesta SAP: { type: 'S', message: 'Pedido 4500012345 creado' }
    Core->>DB: 11. BEGIN TRANSACTION
    Core->>DB: 12. UPDATE sap_detalle SET estado = 'PROCESADO', pedido = '4500012345' WHERE id = ?
    Core->>DB: 13. INSERT INTO log_tranferencia_wu VALUES (...)
    Core->>DB: 14. COMMIT
    Core-->>UI: 15. JSON { error: 0, msj: "Trama sincronizada exitosamente con SAP." }
    UI->>UI: 16. Actualiza fila con badge de éxito
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/sapfiv2`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Filtro Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico (13 dígitos) | Opcional. Búsqueda exacta de obra. |
| **Filtro Pedido SAP** | `#txtPedidoSap` | Input Texto | Numérico de 10 dígitos | Opcional. Búsqueda por documento SAP. |
| **Filtro Estado Trama** | `#selectEstadoTrama` | Select Dropdown | `PENDIENTE`, `ENVIADO`, `PROCESADO`, `ERROR` | Filtra por situación de interfaz. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Acción | Texto: "Filtrar" | Recarga la grilla según criterios. |
| **Grilla de Transferencias** | `#tblSapFija` | Grilla Tabular | Registros de `sap_detalle` | Columnas: `ITEMPLAN`, `SUBPROYECTO`, `EECC`, `SOLICITUD`, `PEDIDO SAP`, `ESTADO`, `RESPUESTA SAP`, `FECHA ENVÍO`, `ACCIÓN`. |
| **Botón Reintentar Fila** | `.btnReintentarTrama` | Botón Primario en Fila | Atributo `data-id_sap` | Dispara `/actualizarTramaSapFija`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-SAP-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Trama no encontrada | `MSG-MAS-SAP-002` | `empty($sapData)` | INTEGRACIÓN | Notificación | "No se encontraron datos para la trama seleccionada." |
| Timeout en llamada RFC a SAP | `MSG-MAS-SAP-003` | Error de conexión SAP | INFRAESTRUCTURA | Mantiene encolada la trama | "Error de comunicación con el servicio SAP RFC, reintente en unos minutos." |
| Rechazo de negocio por SAP | `MSG-MAS-SAP-004` | Código de retorno 'E' de SAP | FINANZAS / CONTROL | Muestra mensaje literal de SAP | "SAP: El elemento PEP no cuenta con presupuesto suficiente para la operación." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda transacción transferida debe corresponder a un Itemplan válido y activo.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX vs CAPEX):** El tipo de imputación y documento SAP generado depende del modelo de gasto.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La emisión exitosa en SAP requiere contrato marco vigente y saldo en el acreedor.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro en `log_tranferencia_wu`.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `322`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Monitoreo Bidireccional de Interfaz SAP:** Control de sincronización en tiempo real.
* **Capacidad 2: Reprocesamiento Asíncrono de Errores:** Resiliencia ante caídas temporales de la pasarela ERP.
* **Capacidad 3: Diagnóstico y Trazabilidad de Auditoría:** Exposición transparente de mensajes de error de SAP.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Reprocesamiento Exitoso de Trama Fallida:**
  * **Dado que** una trama se encuentra en estado `ERROR` en `/sapfiv2` por una caída momentánea de red,
  * **Cuando** el analista pulsa "Reintentar Trama" tras restablecerse la conectividad con SAP,
  * **Entonces** el sistema retransmite el payload, recibe el número de pedido oficial de SAP, actualiza `sap_detalle` a `PROCESADO` y refresca la fila con éxito.

* **Escenario 2: Notificación de Rechazo Presupuestal de SAP:**
  * **Dado que** SAP rechaza la trama por fondos insuficientes,
  * **Cuando** se ejecuta el reintento,
  * **Entonces** el sistema actualiza el estado a `ERROR`, registra el motivo exacto devuelto por SAP y lo expone en la grilla para acción de Finanzas.
