---
flow_id: FL-FIJ-ADM-026
parent_flow: FL-FIJ-PADRE-217
name: "Flujo de Atención Masiva de Solicitudes OC Reembolso"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
permission_db_id: 401
route: /Reembolso/AtencionMasivaOC
controller: controllers/cf_certificacion/C_bandeja_oc_reembolso.php
view: views/vf_reembolso/v_atencion_masiva.php
participants:
  - sub_gestor
  - sub_eecc
  - sub_orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
---

# Flujo de Atención Masiva de Solicitudes OC Reembolso (`/Reembolso/AtencionMasivaOC`)

> **Identificador del Flujo:** `FL-FIJ-ADM-026`  
> **Flujo Padre:** `FL-FIJ-PADRE-217` (`Administrativo Orden de Compra`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Ruta Backend / Endpoint:** `/Reembolso/AtencionMasivaOC` (`controllers/cf_certificacion/C_bandeja_oc_reembolso.php`)  
> **Vista Principal HTML:** `views/vf_reembolso/v_atencion_masiva.php`  
> **Script JS de Eventos:** `public/js/js_certificacion/jsBandejaOcReembolso.js`  
> **Permiso RBAC DB:** `ID: 401` (Padre: `308` - `ID_MODULO_ADMINISTRATIVO`)  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión funcional, auditoría operacional y desensamblado transaccional profundo para la capacidad de negocio **Atención Masiva de Solicitudes de Orden de Compra Reembolso** (`/Reembolso/AtencionMasivaOC`). Este módulo permite la descarga consolidada de expedientes de reembolso, la carga masiva mediante archivo Excel (.xls, .xlsx), la validación de importes SAP (con tolerancia de margen máximo S/. 1.00), la aprobación jerárquica (Director/Gerente) y el registro masivo de Cesta, Orden de Compra, Código de Certificación y Fecha de Depósito.

### 1.2 Alcance
Aplica a los analistas presupuestales de reembolsos, directores y gerentes aprobadores, supervisores de finanzas y el módulo de certificación de Plan Obra 2.0 / HubLean.

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Carga y Gestión Masiva"]
        st_start(["🟢 Inicio: Acceso a Atención Masiva Reembolso OC"]) --> act_init["📋 Cargar Consola y Validar Permiso RBAC 401"]
        act_init --> act_down["📥 Descarga Masiva de Solicitudes (downloadMasivo)"]
        act_init --> act_upload["📄 Cargar Archivo Excel de Solicitudes (uploadFilePartida)"]
        act_upload --> act_render["📊 Desplegar Grilla de Solicitudes Cargadas (#contTabla)"]
    end

    subgraph sub_actions ["2. Operaciones Transaccionales y Atenciones"]
        act_render --> gw_choice{"¿Operación Seleccionada por el Usuario?"}
        
        gw_choice -->|Atención Masiva por Lote| act_batch["⚡ Procesar Lote de Solicitudes (procesarItems / saveAtencionMasiva)"]
        gw_choice -->|Registrar Cesta y OC| act_m_proc["✏️ Abrir Modal En Proceso (#modalEnProceso)"]
        gw_choice -->|Registrar Código Certificación| act_m_cert["✏️ Abrir Modal Atención Certificación (#modalAtenderCerti)"]
        gw_choice -->|Registrar Fecha Depósito| act_m_pago["✏️ Abrir Modal Atención Pago (#modalAtenderPago)"]
    end

    subgraph sub_exec ["3. Procesamiento y Mutaciones Backend"]
        act_batch --> act_val_monto["⚡ Validar Importe SAP vs Solicitud (Margen Múltiple ≤ S/. 1.00)"]
        act_val_monto --> act_save_db["💾 Actualizar Registros de Solicitud de Reembolso en BD"]
    end

    subgraph sub_end ["4. Notificación y Cierre"]
        act_save_db --> act_refresh["📊 Actualizar Estado de Solicitudes y Cierre de Lote (#contTabla)"]
        act_refresh --> st_end(["🔴 Fin: Atención Masiva de Reembolsos OC Finalizada"])
    end
```

### 2.2 Diagrama de Secuencia End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Analista de Reembolsos / Finanzas
    participant UI as Consola Atención Masiva Reembolso
    participant JS as Gestor Eventos Pantalla
    participant Ctrl as Controlador Bandeja Reembolso
    participant Model as Servicio Datos Reembolso
    participant DB as Registro Obra 2.0

    Gestor->>UI: 1. Ingresa a la consola (/Reembolso/AtencionMasivaOC)
    UI->>Ctrl: 2. Cargar consola y verificar permisos de acceso RBAC (308/401)
    Ctrl->>Model: 3. Consultar plantilla y estado de reembolsos pendientes
    Model->>DB: 4. Leer registros de solicitudes de reembolso
    DB-->>Model: 5. Retornar expedientes para atención
    Model-->>Ctrl: 6. Formatear grilla de gestión masiva
    Ctrl-->>UI: 7. Desplegar pantalla principal (#contTabla)

    alt Carga y Atención Masiva por Excel
        Gestor->>UI: 8. Carga archivo Excel (.xlsx) con lotes de reembolsos
        UI->>JS: 9. Transmitir el archivo mediante carga masiva
        JS->>Ctrl: 10. Enviar archivo Excel a módulo de carga masiva (uploadAtencionMasiva)
        Ctrl->>Ctrl: 11. Parsear hoja Excel y estructurar registros de lote
        Ctrl-->>JS: 12. Retornar vista previa estructurada con lista a procesar
        JS-->>UI: 13. Mostrar filas cargadas en grilla (#contTabla) y habilitar botón 'Atender'
        Gestor->>UI: 14. Clic en 'Atender Items'
        UI->>JS: 15. Invocar procesarItems()
        JS->>Ctrl: 16. Enviar confirmación de lote a guardar (saveAtencionMasiva)
        Ctrl->>Model: 17. Validar tolerancia de monto (≤ S/. 1.00) y actualizar Cesta, OC, Certificación y Depósito
        Model->>DB: 18. Actualizar registros en solicitud_oc_reembolso y guardar auditoría
        DB-->>Ctrl: 19. Confirmar transacción de atención
        Ctrl-->>JS: 20. Responder confirmación de proceso
        JS-->>UI: 21. Actualizar consola (#contTabla) con estado final
    end
```

---

## 3. Desglose de Componentes de Interfaz, Modales y Eventos JS

### 3.1 Componentes de Interfaz UI

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Texto en Pantalla | Evento JS / Función Asociada | Uso y Lógica de Negocio |
| :--- | :--- | :--- | :--- | :--- |
| `a.btn-success` | Button | `Descarga masiva de Solicitudes` | `downloadMasivo()` | Descarga la matriz consolidada de solicitudes de reembolso pendientes. |
| `input[type=file]` | File Input | `Seleccionar Archivo` | `uploadFilePartida` | Carga masiva de Excel (.xls, .xlsx) enviado a `/Reembolso/AtencionMasivaOC/carga`. |
| `a.btn-danger` | Button | `Limpiar datos` | `limpiarFilePartida` | Resetea la carga temporal de registros en pantalla. |
| `a.btn-success` | Button | `Atender items` | `procesarItems` | Invoca envío a `/Reembolso/AtencionMasivaOC/save` enviando la lista de elementos validados. |
| `#contTabla` | Div Contenedor | `GRILLA DE ATENCIÓN MASIVA` | `initDataTable('#data-table')` | Renderiza las columnas: Código Solicitud, OC, Validado Director, Validado Gerente, Cesta, Monto, Costo SAP, Código Certificación, Fecha Depósito. |

### 3.2 Modales Operativos y Disparadores Transaccionales

| Elemento / Modal UI | ID Selector | Disparador / Evento JS | Método Backend del Controlador | Payload / Parámetros Transmitidos |
| :--- | :--- | :--- | :--- | :--- |
| **Modal Detalle Reembolso** | `#modalDetalleSolReembolso` | `abrirModalDetalleReembolso` | `getDetalleOCReembolso` | `codigoSolicitud` |
| **Modal En Proceso (Cesta / OC)** | `#modalEnProceso` | `#sendEnProcesoForm` submit | `validarAntencionOcReembolso` | `txtCesta`, `txtOC`, `codigoSolicitud` |
| **Modal Atención Certificación** | `#modalAtenderCerti` | `#sendAtenderCertiForm` submit | `atenderCertiReembolso` | `txtCertificacion`, `codigoSolicitud` |
| **Modal Atención Pago** | `#modalAtenderPago` | `#sendAtenderPagoForm` submit | `atenderPagoReembolso` | `txtFechaDeposito`, `codigoSolicitud` |

---

## 4. Desensamblado Transaccional y Efectos Secundarios en Base de Datos

### 4.1 Método `uploadAtencionMasiva()`
1. **Recepción:** Procesa archivo subido a `uploads/reembolsoMasivoTmp/`.
2. **Lectura Excel:** Extrae columnas canónicas (`CODIGO SOLICITUD`, `ORDEN DE COMPRA`, `VALIDADO POR DIRECTOR`, `VALIDADO POR GERENTE`, `CESTA`, `MONTO`, `COSTO SAP`, `CÓDIGO CERTIFICACION`, `FECHA DE DEPOSITO`).
3. **Respuesta:** Devuelve la lista estructurada para pre-visualización en grilla UI.

### 4.2 Método `saveAtencionMasiva()`
1. **Validación de Tolerancia de Monto:** Compara el `monto_total` de la solicitud contra `costo_sap`. Si la diferencia es mayor a S/. 1.00 (`abs(monto_total - costo_sap) > 1`), rechaza el elemento con el error: *El importe que desea ingresar es diferente al de la solicitud. (margen permitido S./1)*.
2. **Validaciones Jerárquicas:** Si se valida Director o Gerente, invoca `lValidaDirector()` o `lValidaGerente()`.
3. **Atención Transaccional:** Invoca en cadena `lValidarAntencionOcReembolso()` (registra Cesta y OC), `lAtenderCertiReembolso()` (registra código de certificación) y `lAtenderPagoReembolso()` (registra fecha de depósito).

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción y Control Enforzado en Backend |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control de Acceso RBAC | Verificación estricta del permiso DB `401` mediante `$this->lib_utils->getHTMLPermisos($permisos, 308, 401, ID_MODULO_ADMINISTRATIVO)`. Si no cuenta con permiso, redirige a `login`. |
| **`RN-GLO-002`** | Trazabilidad Inmutable | Auditoría de aprobaciones y atenciones masivas de reembolsos en bitácora. |
| **`RN-FIJ-001`** | Tolerancia de Importe SAP | Restricción estricta de margen máximo de S/. 1.00 de diferencia entre el costo registrado en SAP y el monto total de la solicitud de reembolso. |
| **`RN-FIJ-002`** | Atención Completa de Reembolso | Exigencia de registro integrado de Cesta, Orden de Compra, Código de Certificación y Fecha de Depósito para dar por atendida la solicitud. |
