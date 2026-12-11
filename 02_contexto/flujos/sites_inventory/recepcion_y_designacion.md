---
flow_id: FLUJO-SIT-REC-DES
name: Flujo Oficial de Recepción y Designación de Sitio (B&S Fase 2)
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
application: Site Inventory / HubLean
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Despliegue / Designador (Integratel)
  - Administrador de Sistema (Integratel)
  - HubLean (Sistema Orquestador)
  - Empresa Colaboradora Asignada (Torrero / Contratista)
---

# Flujo Oficial de Recepción y Designación de Sitio (B&S Fase 2)

> **Identificador del Flujo:** `FLUJO-SIT-REC-DES`  
> **Dominio de Negocio:** `sites_inventory`  
> **Bounded Context:** `busqueda_y_saneamiento`  
> **Sistema Orquestador:** `Site Inventory` / `HubLean`  
> **Fase del Ciclo de Vida:** Etapa 2 de 8 (`Recepción y Designación de Sitio`) dentro de `FLUJO-SIT-BYS`  
> **Historia de Usuario Relacionada:** `HU-SIT-046`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Definir el circuito operativo y las reglas de negocio para la **recepción, asignación de flujo de trabajo (Torrero vs. Contratista), parametrización de tipo y modalidad constructiva (BTS / TOR-NUEVO vs. Coubicación / TOR-COLO), selección de la empresa colaboradora (EECC), validación de vigencia del Contrato Marco y generación automática del Código de Seguimiento (`CSA-...` o `CSR-...`)**, permitiendo la transición del requerimiento de alta a estado `Asignado` e iniciando formalmente la primera etapa operativa de campo (**Gestión de Búsqueda**).

### 1.2 Alcance
Aplica a los roles con permisos de asignación (**`Designador`**, **`Administrador`** y **`DESPLIEGUE_MOVIL_CONTRATAS`** con el permiso `Asignar Req. Alta`) para requerimientos de alta en estado `Por asignar`, así como para candidatos previos que hayan resultado `Trunco en B&S` o `Trunco en Implementación` que requieran la designación de un nuevo candidato correlativo.

### 1.3 Matriz RACI

| Actividad Operativa | Designador / Gestor Despliegue | Administrador | HubLean (Sistema Orquestador) | Empresa Colaboradora (EECC) |
| :--- | :---: | :---: | :---: | :---: |
| **Selección individual o múltiple en Bandeja Req. Alta** | **A / R** | **A / R** | C | - |
| **Definición de Flujo (Torrero / Contratista)** | **A / R** | **A / R** | C | - |
| **Definición de Tipo de Construcción y Construcción** | **A / R** | **A / R** | C | - |
| **Selección de Empresa Colaboradora Asignada** | **A / R** | **A / R** | C | - |
| **Validación de Contrato Marco Vigente** | I | I | **A / R** | - |
| **Generación de Código de Seguimiento y Candidato** | I | I | **A / R** | - |
| **Transición de Estado a Asignado y Movimiento Inicial** | I | I | **A / R** | - |
| **Notificación Interna en Sistema a Usuarios de la EECC** | I | I | **A / R** | I |
| **Recepción en Bandeja de Gestión de Búsqueda (Etapa 3)**| - | - | C | **A / R** |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Bandeja de Entrada: Requerimientos de Alta (HU-SIT-045)"]
        StartNode(["🟢 Inicio: Selección de Req. Alta"]) --> CheckRole{"¿Usuario tiene rol<br>Designador o Administrador?"}
        CheckRole -- "No" --> BlockAccess["Visualización sin controles de asignación"] --> EndBlock(["🔴 Acceso no autorizado"])
        CheckRole -- "Sí" --> SelectMode{"¿Tipo de selección<br>del requerimiento?"}

        SelectMode -- "Individual" --> ClickRow["Clic en acción de fila<br>asignar individual"]
        SelectMode -- "Múltiple (Batch)" --> CheckEligible{"¿Todos los registros<br>están en Por asignar,<br>Trunco B&S o Trunco Imp.?"}
        CheckEligible -- "No" --> WarnIneligible["Excluir no elegibles o alertar"] --> SelectMode
        CheckEligible -- "Sí" --> ClickBatch["Pulsar botón superior<br>ASIGNAR SELECCIONADOS"]
        
        ClickRow --> TransferToRecDes["Transferir ID(s) de Req. Alta<br>y abrir pestaña RECEPCIÓN Y DESIGNACIÓN"]
        ClickBatch --> TransferToRecDes
    end

    subgraph G2 ["2. Formulario de Recepción y Designación (HU-SIT-046)"]
        TransferToRecDes --> OpenForm["Cargar formulario:<br>ASIGNAR REQUERIMIENTO DE ALTA"]
        OpenForm --> DefWorkflow["1. Seleccionar Flujo *<br>(Defecto: 'torrero' | Alternativa: 'contratista')"]
        
        DefWorkflow --> SelConstType["2. Seleccionar Tipo de construcción *<br>('Nuevo' | 'Existente')"]
        SelConstType --> FilterConst["Filtrar opciones de Construcción *<br>según Tipo seleccionado"]
        
        FilterConst --> SelConst["3. Seleccionar Construcción *<br>(Si Nuevo: 'BTS' | Si Existente: 'Coubicación Torrero')"]
        
        DefWorkflow -.->|"Si Flujo = 'torrero'"| FilterEECC1["Cargar empresas tipo Torrero<br>(excluyendo cuentas internas)"]
        DefWorkflow -.->|"Si Flujo = 'contratista'"| FilterEECC2["Cargar empresas tipo Contratista"]
        
        FilterEECC1 --> SelEECC["4. Seleccionar Razón Social de la Empresa *<br>(Selector con búsqueda reactiva)"]
        FilterEECC2 --> SelEECC
        
        SelEECC --> ClickGuardar["Pulsar botón GUARDAR"]
    end

    subgraph G3 ["3. Motor de Validación y Transacción Backend"]
        ClickGuardar --> ValMandatory{"¿Todos los campos<br>mandatorios completos?"}
        ValMandatory -- "No" --> ErrMandatory["Mostrar alerta de validación:<br>campos obligatorios requeridos"] --> OpenForm
        
        ValMandatory -- "Sí" --> QueryContract["Consultar Contrato Marco de la Empresa<br>para la modalidad de construcción seleccionada"]
        QueryContract --> CheckContractActive{"¿Existe Contrato Marco vigente?<br>(fecha_fin_contrato >= req_alta.created_at)"}
        
        CheckContractActive -- "No" --> ErrContract["Bloquear guardado:<br>'El contrato marco no esta vigente.<br>Porfavor verifique!'"] --> OpenForm
        
        CheckContractActive -- "Sí" --> CheckTrunco{"¿El requerimiento cuenta con<br>seguimiento previo trunco?"}
        
        CheckTrunco -- "Sí (Re-designación)" --> IncCandidate["Crear nuevo registro de seguimiento<br>e incrementar correlativo de candidato<br>(Candidato N + 1)"]
        CheckTrunco -- "No (Primer candidato)" --> CreateFirst["Crear registro de seguimiento inicial<br>(Candidato = 1)"]
        
        IncCandidate --> BuildCode["Construir Código de Seguimiento:<br>[Prefijo]-[AbrevConst]-[YYYY&mm]-[ID]-[Candidato]<br>Prefijos: CSA (Plan Móvil) / CSR (Reubicación)<br>Abrev: TOR-NUEVO / TOR-COLO"]
        CreateFirst --> BuildCode
        
        BuildCode --> PersistData["Persistir seguimiento:<br>- Estado Req. Alta = 'Asignado' (ID 2)<br>- Etapa de Alta = 'Gestión Búsqueda' (ID 1)<br>- Workflow ID = Torrero (1) / Contratista (2)<br>- Empresa asignada y usuario designador"]
        
        PersistData --> ResetInventory["Si existe Código Único vinculado:<br>Actualizar estado a 'asignado' y<br>mantener Inactivo e Inoperativo"]
        
        ResetInventory --> InitMovement["Registrar primer movimiento en bitácora:<br>Etapa = 'Gestión Búsqueda'<br>Estado de Validación = 'Pendiente Validación'"]
        
        InitMovement --> SendInAppNotification["Generar notificación interna en el sistema:<br>Crear registro en campana para usuarios<br>de la empresa colaboradora asignada"]
        
        SendInAppNotification --> ShowSuccess["Emitir notificación de éxito:<br>'Los datos se han guardado correctamente.<br>[Código de Seguimiento]'"]
    end

    subgraph G4 ["4. Habilitación de la Siguiente Etapa Operativa"]
        ShowSuccess --> CleanState["Limpiar selección en localStorage<br>y resetear formulario"]
        CleanState --> EnableStage3["Habilitar acceso en pestaña<br>GESTIÓN DE BÚSQUEDA (HU-SIT-047)<br>para la empresa colaboradora asignada"]
        EnableStage3 --> EndSuccess(["🔴 Fin: Sitio Asignado a EECC"])
    end
```

---

## 3. Matriz de Estados, Transiciones y Reglas Operativas

| Estado Inicial | Evento / Acción | Estado Resultante | Efectos Colaterales en el Sistema |
| :--- | :--- | :--- | :--- |
| **`Por asignar`** | Ejecutar Designación exitosa con Contrato Marco vigente | **`Asignado`** | Se genera el Código de Seguimiento `CSA-...` o `CSR-...` con correlativo `-1`. Se genera el movimiento inicial en Gestión de Búsqueda. Se registra la notificación interna en el sistema para los usuarios de la EECC. |
| **`Trunco en B&S`** | Re-designar requerimiento tras inviabilidad de candidato previo | **`Asignado`** | Se crea un nuevo registro de seguimiento con el correlativo de candidato incrementado (`-2`, `-3`...). Se reinicia el circuito en Gestión Búsqueda. |
| **`Trunco en Implementación`** | Re-designar requerimiento tras fallo en fases de energización/obra | **`Asignado`** | Se crea un nuevo candidato correlativo reseteando atributos de inventario no consolidados. |

---

## 4. Puntos de Control y Reglas de Negocio Vinculadas

1. **`RN-SIT-019`: Nomenclatura del Código de Seguimiento:**
   - La estructura oficial es: `[Prefijo]-[AbrevConst]-[YYYY&mm]-[ID_ReqAlta]-[NroCandidato]`.
   - `Prefijo`: `CSA` (Plan de Obras, Regulatorio, Easy Macros); `CSR` (Reubicaciones).
   - `AbrevConst`: `TOR-NUEVO` para Construcción BTS (Nueva); `TOR-COLO` para Coubicación Torrero (Existente).
   - `Año&Mes`: Fecha de la designación en formato `YYYY&mm` (ej: `2024&05`).
   - `ID_ReqAlta`: Identificador único del Requerimiento de Alta.
   - `NroCandidato`: Correlativo incremental que arranca en `1` y aumenta por cada re-designación posterior a un truncamiento.
2. **Validación de Contrato Marco y Preciario Vigente:**
   - Toda asignación requiere que la empresa colaboradora cuente con un Contrato Marco registrado para la modalidad de construcción elegida, cuya fecha de fin de contrato sea igual o posterior a la fecha de creación del Requerimiento de Alta.
3. **Segregación de Workflow (Torrero vs. Contratista):**
   - El flujo `torrero` (ID 1) incluye la etapa 4 (`Gestión de Proyecto / Anteproyecto`).
   - El flujo `contratista` (ID 2) omite la etapa de Anteproyecto y pasa directamente de Búsqueda + Celdas a Licencias Municipales.
4. **Gobierno RBAC y Seguridad:**
   - Permiso mandatorio `Asignar Req. Alta`, reservado para roles `Designador`, `Administrador` y `DESPLIEGUE_MOVIL_CONTRATAS`.

