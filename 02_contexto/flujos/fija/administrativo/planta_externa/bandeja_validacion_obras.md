---
flow_id: FL-FIJ-ADM-030
parent_flow: FL-FIJ-PADRE-250
name: "Flujo de Bandeja Validación de Obras Paquetizadas N1 y N2"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
permission_db_id: 294
route: /baVaPoPqt
controller: controllers/cf_pqt_plan_obra/C_bandeja_validados_pqt.php
view: views/vf_pqt_plan_obra/v_bandeja_validados_pqt.php
participants:
  - sub_gestor
  - sub_eecc
  - sub_orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-018
---

# Flujo Oficial de Bandeja de Validación de Obras Paquetizadas N1 y N2 (`baVaPoPqt`)

> **Identificador del Flujo:** `FL-FIJ-ADM-030`  
> **Flujo Padre:** `FL-FIJ-PADRE-250` (`Administrativo Planta Externa`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Ruta Backend / Endpoint:** `baVaPoPqt` / `getBaValPqt` (`cf_pqt_plan_obra/C_bandeja_validados_pqt.php`)  
> **Vista Principal HTML:** `vf_pqt_plan_obra/v_bandeja_validados_pqt.php`  
> **Permisos RBAC:** Padre: `250`, Hijo: `294` (`ID_MODULO_ADMINISTRATIVO`)  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-018`  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión funcional, auditoría administrativa y dictamen de validación N1/N2 para obras y planificaciones paquetizadas (`baVaPoPqt` / `getBaValPqt`). Permite evaluar expedientes de obras terminadas o en proceso, gestionar la certificación de hojas de gestión (HG), solicitar la emisión de Orden de Compra (OC) sin presupuesto inicial y validar la disponibilidad presupuestal CAPEX/OPEX de los Itemplans.

### 1.2 Alcance
Aplica a los analistas de gestión administrativa de Red Fija, supervisores de obras paquetizadas N1/N2, gestores de finanzas y contratos, Empresas Colaboradoras (EECC) y la plataforma orquestadora Plan Obra 2.0 / HubLean.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad Operativa | Analista Validador N1/N2 (ID 294) | Supervisor Administrativo (ID 250) | EECC / Contratista (ID 5) | Orquestador Backend |
| :--- | :---: | :---: | :---: | :---: |
| Consultar Bandeja de Obras Validadas | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **I** (Informed) |
| Validar Certificación de Hoja de Gestión | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |
| Solicitud OC Sin Presupuesto | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **C** (Consulted) |
| Asignar Estado En Proceso | **R** (Responsible) | **A** (Accountable) | **I** (Informed) | **I** (Informed) |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola y Filtrado de Obras N1/N2"]
        st_start(["🟢 Inicio: Acceso a Bandeja Validación Obras"]) --> act_init["📋 Cargar Consola de Validación Paquetizada N1/N2 (#contTabla)"]
        act_init --> act_query["🖱️ Aplicar Filtros de Búsqueda (#inputPep1)"]
        act_query --> act_render["⚡ Presentar Grilla de Expedientes N1/N2 (#contTabla)"]
    end

    subgraph sub_evaluation ["2. Evaluaciones y Acciones de Negocio"]
        act_render --> gw_choice{"❓ ¿Selección de Dictamen u Operación?"}
        
        gw_choice -->|Certificar HG| act_modal_cert["📋 Desplegar Ventana Certificación Hoja Gestión (#modalCertificarHG)"]
        gw_choice -->|Atender En Proceso| act_modal_proc["✏️ Desplegar Formulario Atención En Proceso (#modalEnProceso / #sendEnProcesoForm)"]
        gw_choice -->|Solicitud OC Sin Presupuesto| act_modal_no_pres["💰 Desplegar Ventana Solicitud OC Sin Presupuesto (#modalSolitudOcSinPresupuesto)"]
    end

    subgraph sub_persist ["3. Validaciones y Backend"]
        act_modal_cert --> act_val_cert["⚡ Validar Cierre de Partidas e Itemplan Certificable"]
        act_modal_proc --> act_save_proc["💾 Registrar Comentarios de Atención en Proceso (#mensajeForm2)"]
        act_modal_no_pres --> act_val_no_pres["⚡ Validar Justificación de Cesta Financiera (#txtCesta)"]

        act_val_cert --> gw_check_cert{"❓ ¿Validación Conforme?"}
        gw_check_cert -->|Sí| act_save_cert["💾 Consolidar Certificación IP y Liberar Hoja Gestión"]
        gw_check_cert -->|No| act_err_cert["🔴 Notificar Alerta: Partidas Pendientes (MSG-PQT-001)"]

        act_val_no_pres --> gw_check_pres{"❓ ¿Bolsa Financiera Válida?"}
        gw_check_pres -->|Sí| act_save_no_pres["💾 Emitir Solicitud OC Sin Presupuesto"]
        gw_check_pres -->|No| act_err_pres["🔴 Notificar Alerta: Cesta Inválida (MSG-PQT-002)"]
    end

    subgraph sub_end ["4. Cierre y Actualización"]
        act_save_cert --> act_refresh["📊 Actualizar Resumen de Obras Validadas (#contTabla)"]
        act_save_proc --> act_refresh
        act_save_no_pres --> act_refresh
        
        act_refresh --> st_end(["🔴 Fin: Dictamen de Validación Registrado"])
        act_err_cert --> st_end
        act_err_pres --> st_end
    end
```

### 2.2 Diagrama de Secuencia End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista Validador N1/N2
    participant UI as Consola Validación Obras
    participant JS as Gestor Eventos Pantalla
    participant Backend as Servicio Validación Paquetizada
    participant Modelo as Consultas Base Datos Obra
    participant DB as Registro Obra 2.0

    Operador->>UI: 1. Ingresa a la consola de validación N1/N2
    UI->>Backend: 2. Solicitar carga inicial con perfil autorizados
    Backend->>Modelo: 3. Consultar obras paquetizadas pendientes N1/N2
    Modelo->>DB: 4. Leer registros de obras y solicitudes aprobadas
    DB-->>Modelo: 5. Retornar expedientes pendientes
    Modelo-->>Backend: 6. Retornar dataset consolidado de obras
    Backend-->>UI: 7. Cargar consola de validación con expedientes
    UI-->>Operador: 8. Presentar grilla operativa de obras (#contTabla)

    alt Validar Certificación IP
        Operador->>UI: 9a. Acciona opción "Certificar HG" (#modalCertificarHG)
        UI->>JS: 10a. Disparar revisión de certificación de hoja
        JS->>Backend: 11a. Enviar dictamen de validación de certificación
        Backend->>Modelo: 12a. Verificar partidas adicionales e itemplan
        Modelo->>DB: 13a. Consolidar certificación y liberar hoja de gestión
        DB-->>Modelo: 14a. Confirmación de actualización
        Modelo-->>Backend: 15a. Retornar estado conforme
        Backend-->>JS: 16a. Notificar aprobación registrada
        JS-->>UI: 17a. Presentar mensaje de confirmación y actualizar grilla (#contTabla)
    end
```

---

## 3. Desglose de Componentes de Interfaz y Grilla Operativa

### 3.1 Componentes de Interfaz UI

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#inputPep1` | Campo de Texto | `PEP 1 / ELEMENTO` | Filtra el listado por código PEP 1 o elemento de red. |
| `#contTabla` | Contenedor DataTables | `GRILLA DE OBRAS VALIDADAS` | Presenta la relación de expedientes N1/N2 pendientes de validación. |
| `#btnSendEnProceso` | Botón Accionar (`btn-primary`) | `ATENDER EN PROCESO` | Envía el formulario `#sendEnProcesoForm` marcando el expediente en atención. |
| `#btnGeneraSolicitud` | Botón Primario | `EMITIR SOLICITUD OC` | Procesa la emisión de solicitud de Orden de Compra sin presupuesto. |
| `#modalCertificarHG` | Ventana Modal | `CERTIFICACIÓN DE HOJA GESTIÓN` | Permite la revisión y aprobación de Hoja de Gestión (HG). |
| `#modalEnProceso` | Ventana Modal | `REGISTRO DE ATENCIÓN` | Permite registrar observaciones y justificación de retraso de atención. |
| `#modalSolitudOcSinPresupuesto` | Ventana Modal | `SOLICITUD OC SIN PRESUPUESTO` | Captura datos de cesta financiera (`#txtCesta`) para emisión de OC. |

### 3.2 Campos y Datos de Negocio (Grilla de Expedientes)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| 1 | `ITEMPLAN` | Alfanumérico (13) | Código único de la obra o proyecto paquetizado N1/N2. |
| 2 | `SUBPROYECTO` | Texto | Nombre descriptivo del subproyecto asociado. |
| 3 | `ZONAL` | Texto | Zonal geográfica a la que pertenece la obra. |
| 4 | `EMPRESA COLABORADORA` | Texto | Nombre de la Contratista / EECC ejecutora. |
| 5 | `ESTADO PLAN` | Texto | Estado operacional del Itemplan en el ciclo de vida. |
| 6 | `MONTO MO` | Moneda (S/) | Valorización acumulada de Mano de Obra (MO). |
| 7 | `MONTO MAT` | Moneda (S/) | Valorización acumulada de Materiales (MAT). |
| 8 | `ESTADO VALIDADOR` | Texto | Dictamen del expediente (`PENDIENTE N1`, `APROBADO N2`). |

### 3.3 Escenarios de Excepción

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `ESC-PQT-001` | Intentar certificar HG con partidas incompletas | Bloqueo de certificación en backend | `MSG-PQT-001: Existen partidas adicionales pendientes de aprobación` |
| `ESC-PQT-002` | Cesta financiera no ingresada en Solicitud OC | Borde rojo en campo `#txtCesta` y bloqueo | `MSG-PQT-002: Debe ingresar el código de cesta financiera válida` |

---

## 4. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Autenticación y Control RBAC | Verificación obligatoria de Permiso Hijo `294` y Padre `250` para acceso a la bandeja. |
| **`RN-GLO-002`** | Trazabilidad Inmutable | Log obligatorio de auditoría en `log_planobra` al cambiar estado de validación N1/N2. |
| **`RN-FIJ-001`** | Certificación de Hoja de Gestión | Restricción de certificar la HG si el Itemplan no posee estado `EN OBRA` o `TERMINADO`. |
| **`RN-FIJ-018`** | Emisión OC Sin Presupuesto | Validación de cesta financiera SAP activa antes de registrar la solicitud de OC. |
