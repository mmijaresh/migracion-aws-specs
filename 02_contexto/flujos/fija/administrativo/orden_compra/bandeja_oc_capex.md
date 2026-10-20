---
flow_id: FL-FIJ-ADM-020
parent_flow: FL-FIJ-PADRE-217
name: "Flujo Oficial de Creación y Solicitud de Orden de Compra CAPEX"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
permission_db_id: 217
route: /createOC
controller: controllers/cf_certificacion/C_creacion_oc.php
view: views/vf_certificacion/v_creacion_oc.php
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

# Flujo Oficial de Creación y Solicitud de Orden de Compra CAPEX (`/createOC`)

> **Identificador del Flujo:** `FL-FIJ-ADM-020`  
> **Flujo Padre:** `FL-FIJ-PADRE-217` (`Administrativo Orden de Compra`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Ruta Backend / Endpoint:** `/createOC` (`controllers/cf_certificacion/C_creacion_oc.php`)  
> **Vista Principal HTML:** `views/vf_certificacion/v_creacion_oc.php`  
> **Permiso RBAC DB:** `ID: 217`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión funcional, auditoría operacional y dictamen de procesamiento para la capacidad de negocio **Flujo Oficial de Creación y Solicitud de Orden de Compra CAPEX** (`/createOC`). Garantiza la trazabilidad del circuito de Ordenes de Compra (OC CAPEX / OPEX), el control presupuestal y la observancia de las reglas de negocio `RN-GLO-001` a `RN-FIJ-002`.

### 1.2 Alcance
Aplica a los analistas de gestión presupuestal, supervisores de finanzas y certificaciones, administradores de contratos SAP ERP, Empresas Colaboradoras (EECC) y la plataforma orquestadora Plan Obra 2.0 / HubLean.

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Solicitudes OC"]
        st_start(["🟢 Inicio: Acceso a Flujo Oficial de Creación y Solicitud de Orden de Compra CAPEX"]) --> act_init["📋 Presentar Grilla de Solicitudes Presupuestales (#contTabla)"]
        act_init --> act_query["🖱️ Aplicar Filtros de Búsqueda (#selectPromotores)"]
        act_query --> act_render["⚡ Desplegar Expedientes Filtrados (#contTabla)"]
    end

    subgraph sub_actions ["2. Modales Operativos y Dictamen"]
        act_render --> gw_choice{"¿Selección de Dictamen u Operación?"}
        
        gw_choice -->|Atender Solicitud| act_modal_op["📋 Abrir Pantalla Operativa (#modaldQuiebre)"]
        gw_choice -->|Liberar Presupuesto| act_modal_lib["✏️ Abrir Pantalla de Liberación (#modalCertifica)"]
    end

    subgraph sub_persist ["3. Validaciones de Negocio"]
        act_modal_op --> act_val_op["⚡ Verificar Saldo Presupuestal y Estado Obra"]
        act_modal_lib --> act_val_lib["⚡ Verificar Cesta Financiera en ERP"]

        act_val_op --> gw_check_op{"¿Saldo Disponible Suficiente?"}
        gw_check_op -->|Sí| act_save_op["💾 Registrar Aprobación de Orden de Compra"]
        gw_check_op -->|No| act_err_op["🔴 Presentar Alerta: Saldo Insuficiente (MSG-OC-001)"]
    end

    subgraph sub_end ["4. Nofiticación y Cierre"]
        act_save_op --> act_refresh["📊 Presentar Grilla de Solicitudes Actualizada (#contTabla)"]
        
        act_refresh --> st_end(["🔴 Fin: Gestión de Orden de Compra Finalizada"])
        act_err_op --> st_end
    end
```

### 2.2 Diagrama de Secuencia End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista Presupuestal OC
    participant UI as Consola Orden de Compra
    participant JS as Gestor Eventos Pantalla
    participant Backend as Servicio Controlador OC
    participant Modelo as Consultas Transaccionales BD
    participant DB as Registro Obra 2.0

    Operador->>UI: 1. Ingresa a la pantalla de gestión (/createOC)
    UI->>Backend: 2. Solicitar lista de expedientes y catálogos
    Backend->>Modelo: 3. Consultar solicitudes OC y bolsas presupuestales
    Modelo->>DB: 4. Leer registros de solicitudes y planobra
    DB-->>Modelo: 5. Retornar expedientes y saldos de obras
    Modelo-->>Backend: 6. Retornar dataset consolidado
    Backend-->>UI: 7. Cargar pantalla principal con datos
    UI-->>Operador: 8. Presentar grilla de solicitudes (#contTabla)

    alt Procesar Solicitud de Orden de Compra
        Operador->>UI: 9. Selecciona expediente (#modaldQuiebre)
        UI->>JS: 10. Disparar verificación de saldo y cesta financiera
        JS->>Backend: 11. Transmitir aprobación de solicitud OC
        Backend->>Modelo: 12. Validar reglas de negocio y registrar auditoría
        Modelo->>DB: 13. Actualizar estado en solicitud_orden_compra
        DB-->>Modelo: 14. Confirmación exitosa de actualización
        Modelo-->>Backend: 15. Retornar estado conforme
        Backend-->>JS: 16. Transmitir confirmación de aprobación
        JS-->>UI: 17. Presentar confirmación y actualizar grilla (#contTabla)
    end
```

---

## 3. Desglose de Componentes de Interfaz y Grilla Operativa

### 3.1 Componentes de Interfaz UI

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectPromotores` | Desplegable Select2 | `PROMOTOR / PROYECTO` | Filtra las solicitudes por dirección promotora. |
| `#contTabla` | Contenedor DataTables | `GRILLA DE SOLICITUDES OC` | Presenta la relación de expedientes y estados de procesamiento. |

### 3.2 Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#modaldQuiebre` | Componente Modal | `VENTANA DQUIEBRE` | Permite procesar la operación de DQUIEBRE en la bandeja. |
| Ventana Modal `#modalEvidenciaAws` | Componente Modal | `VENTANA EVIDENCIAAWS` | Permite procesar la operación de EVIDENCIAAWS en la bandeja. |
| Ventana Modal `#modalCodigoSiom` | Componente Modal | `VENTANA CODIGOSIOM` | Permite procesar la operación de CODIGOSIOM en la bandeja. |
| Ventana Modal `#modalEnProceso` | Componente Modal | `VENTANA ENPROCESO` | Permite procesar la operación de ENPROCESO en la bandeja. |
| Ventana Modal `#modalAlertaAceptacion` | Componente Modal | `VENTANA ALERTAACEPTACION` | Permite procesar la operación de ALERTAACEPTACION en la bandeja. |
| Ventana Modal `#modalReenviarTrama` | Componente Modal | `VENTANA REENVIARTRAMA` | Permite procesar la operación de REENVIARTRAMA en la bandeja. |
| Ventana Modal `#modalNuevoEnvioEstacion` | Componente Modal | `VENTANA NUEVOENVIOESTACION` | Permite procesar la operación de NUEVOENVIOESTACION en la bandeja. |
| Ventana Modal `#modalCertificarHG` | Componente Modal | `VENTANA CERTIFICARHG` | Permite procesar la operación de CERTIFICARHG en la bandeja. |
| Ventana Modal `#modalCertifica` | Componente Modal | `VENTANA CERTIFICA` | Permite procesar la operación de CERTIFICA en la bandeja. |


### 3.3 Escenarios de Excepción

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-OC-001` | Intento de aprobar solicitud sin bolsa presupuestal disponible | Rechazo de transacción en backend | `MSG-OC-001: La bolsa presupuestal no cuenta con saldo disponible` |

---

## 4. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Autenticación y Control RBAC | Verificación obligatoria del Permiso DB `217` para acceso a la consola. |
| **`RN-GLO-002`** | Trazabilidad Inmutable | Log obligatorio de auditoría en `log_bandeja_quiebre` al modificar solicitudes OC. |
| **`RN-FIJ-001`** | Integridad Presupuestal Obra | Restricción de emitir OC si la bolsa asignada al subproyecto no cuenta con saldo disponible. |
| **`RN-FIJ-002`** | Auditoría Transaccional SAP | Registro inmutable de tramas ERP y estados de solicitudes de Orden de Compra. |
