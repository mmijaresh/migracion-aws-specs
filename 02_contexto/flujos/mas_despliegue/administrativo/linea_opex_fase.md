---
flow_id: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
name: "Flujo Administrativo: Presupuesto - Mantenimiento Línea OPEX por Fase y Transferencias"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-065"
    - "HU-MAS-066"
    - "HU-MAS-067"
    - "HU-MAS-068"
  antecessor_stories:
    - "HU-MAS-ADM-055"
  successor_stories:
    - "HU-MAS-ADM-057"
    - "HU-MAS-ADM-009"
legacy_trace:
  route: "getLineaOpexFase"
  permission_db_id: 319
  controller: "controllers/cf_linea_opex/C_lineaopex_fase.php"
  view: "views/vf_lineaopex/v_linea_opex_fase.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/js/js_linea_opex/jsLineaOpex.js"
    - "public/js/js_linea_opex/jsLineaOpexFaseImport.js"
    - "public/js/js_servicios/jsImport.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Mantenimiento Línea OPEX por Fase y Transferencias

> **Identificador:** `FLUJO-MAS-ADM-PRE-LINEA-FASE`  
> **Propósito Operativo:** Administrar la asignación presupuestal anualizada de las Líneas OPEX por Fase y gobernar las transferencias presupuestales entre líneas y fases en Más Despliegue. Este flujo permite registrar techos presupuestales anuales, importar cargas masivas de presupuestos vía Excel, modificar presupuestos vigentes y ejecutar reasignaciones (transferencias de presupuesto de una línea de origen a una de destino) con validación bloqueante de no-sobregiro (`"No existe el monto suficiente"`).  
> **Ruta Legacy de Acceso:** `/getLineaOpexFase` (Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermanas: `/saveTableOpexPresupuestotransferencia`, `/modificarpresupuestoLineaOpex`, `/ajaxSaveOpexLinea`, `/linea-opex/fase/import`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Custodiar los techos presupuestales anualizados por Línea OPEX y Fase en Más Despliegue (`Plan Obra 2.1 / HubLean`), proveyendo flexibilidad financiera controlada para reasignar partidas presupuestarias entre contratos y fases:

1. **CONSULTA DE LÍNEA OPEX POR FASE (`/getLineaOpexFase`):**
   * Grilla interactiva que despliega las asignaciones presupuestales en `lineaopex_fase`: Línea OPEX, Fase Anual, Presupuesto Base, Monto Real, Monto Proyectado y Saldo Disponible.
2. **ASIGNACIÓN UNITARIA Y MODIFICACIÓN PRESUPUESTAL (`/ajaxSaveOpexLinea`, `/modificarpresupuestoLineaOpex`):**
   * Configuración y ajuste interactivo del techo presupuestal asignado a una combinatoria Línea + Fase.
3. **TRANSFERENCIA PRESUPUESTAL ENTRE LÍNEAS/FASES (`/saveTableOpexPresupuestotransferencia`):**
   * Mecanismo transaccional que debita fondos de una línea/fase emisora (`inputLineaenvio`) y los acredita en una línea/fase receptora (`inputLinearecepcion`), validando que la emisora posea saldo disponible suficiente y que no se trate de la misma línea/fase.
4. **IMPORTACIÓN MASIVA EXCEL (`/linea-opex/fase/import`):**
   * Procesamiento en bloque de asignaciones anualizadas de líneas OPEX mediante plantilla estándar.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica / Integratel | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta y Monitoreo por Fase** | **A / R** | C | **S** (Valida Autenticación) |
| **2. Asignación y Ajuste de Presupuesto**| **A / R** | I | **R** (Valida y Persiste) |
| **3. Transferencia Presupuestal** | **A / R** | I | **R** (Valida Saldo y Ejecuta Débito/Crédito) |
| **4. Carga Masiva Excel por Fase** | **A / R** | I | **R** (Procesa Lote) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Sesión"]
        start_node(["🟢 Inicio: Acceso a Mant. Línea OPEX por Fase"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Líneas OPEX por Fase y Presupuestos"]
    end

    subgraph S2 ["2. Operaciones Presupuestales"]
        load_console --> user_action{"❓ ¿Acción Solicitada?"}
        
        user_action -- "Asignar Presupuesto Unitario" --> open_modal_add["📋 Abrir Modal: Seleccionar Línea, Fase y Presupuesto"]
        open_modal_add --> submit_add["👆 Guardar: Invocar ajaxSaveOpexLinea"]
        submit_add --> persist_add["⚙️ Registrar en lineaopex_fase"]

        user_action -- "Transferencia Presupuestal" --> open_modal_transf["📋 Abrir Modal Transferencia"]
        open_modal_transf --> input_transf["📝 Seleccionar Línea/Fase Emisora, Receptora y Monto"]
        input_transf --> submit_transf["👆 Confirmar Transferencia: Invocar saveTableOpexPresupuestotransferencia"]
        submit_transf --> val_transf{"❓ ¿Misma Línea/Fase o Saldo Insuficiente?"}
        val_transf -- "Sí" --> alert_transf_err["⚠️ Error: No existe monto suficiente o misma línea/fase"]
        alert_transf_err --> open_modal_transf
        val_transf -- "No" --> persist_transf["⚙️ Débito en Emisora y Crédito en Receptora"]

        user_action -- "Importar Masivo Excel" --> open_modal_import["📋 Abrir Modal Carga Masiva"]
        open_modal_import --> upload_file["📤 Subir Archivo Excel Diligenciado"]
        upload_file --> submit_import["👆 Procesar: Invocar linea-opex/fase/import"]
        submit_import --> persist_import["⚙️ Registrar Lote en Base de Datos"]
    end

    persist_add --> reload_grid["🔄 Actualizar Grilla data-table"]
    persist_transf --> reload_grid
    persist_import --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getLineaOpexFase)
    participant Core as Backend HubLean (C_lineaopex_fase)
    participant ModelFase as m_linea_opex_fase
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Transferencia Presupuestal entre Líneas OPEX
    Operador->>UI: 1. Clic en "Transferencia Presupuestal" (#modalTransferencia)
    UI->>Operador: 2. Despliega modal con selectores de línea emisora y receptora
    Operador->>UI: 3. Selecciona Línea Emisora, Receptora y Monto a transferir
    UI->>Core: 4. POST /saveTableOpexPresupuestotransferencia (datosTransferencia)
    Core->>Core: 5. Validar que emisora != receptora
    Core->>ModelFase: 6. Consultar saldo disponible en emisora
    ModelFase->>DB: 7. SELECT monto_disponible FROM lineaopex_fase WHERE id = idEmisora
    DB-->>ModelFase: 8. Saldo actual
    Core->>Core: 9. Validar saldo >= montoTransferir
    alt Saldo Insuficiente
        Core-->>UI: 10. Alerta: "No existe el monto suficiente"
    else Saldo Conforme
        Core->>DB: 11. BEGIN TRANSACTION
        Core->>ModelFase: 12. Actualizar débito en emisora y crédito en receptora
        ModelFase->>DB: 13. UPDATE lineaopex_fase (débito/crédito)
        DB-->>ModelFase: 14. Confirmación
        Core->>DB: 15. COMMIT
        Core-->>UI: 16. JSON { error: 0, msj: "Transferencia presupuestal exitosa." }
        UI->>UI: 17. Refresca grilla principal con nuevos saldos
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getLineaOpexFase`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Asignar Presupuesto**| `#btnAddPresupuesto`| Botón Modal | Texto: "Asignar Presupuesto" | Abre modal `#modalAddPresupuesto`. |
| **Botón Transferencia** | `#btnTransferencia` | Botón Modal | Texto: "Transferencia" | Abre modal `#modalTransferencia`. |
| **Botón Carga Masiva** | `#btnImportFase` | Botón Modal | Texto: "Carga Masiva" | Abre modal `#modalImportFase`. |
| **Grilla de Presupuestos** | `#data-table` | Grilla Tabular | Registros de `lineaopex_fase` | Columnas: `LÍNEA OPEX`, `FASE`, `PRESUPUESTO`, `REAL`, `PROYECTADO`, `DISPONIBLE`, `ACCIÓN`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión expirada al operar | `MSG-MAS-LNF-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Saldo insuficiente en emisora | `MSG-MAS-LNF-002` | `No existe el monto suficiente` | GESTIÓN GETEC | Bloqueo de transferencia | "No existe el monto suficiente." |
| Emisora y receptora idénticas | `MSG-MAS-LNF-003` | `No se puede transferir a la misma linea y fase` | GESTIÓN GETEC | Bloqueo de transferencia | "No se puede transferir a la misma linea y fase." |
| Error en procesamiento masivo | `MSG-MAS-LNF-004` | Error en parser de importación | SISTEMA / HUBLEAN | Notificación de error | "Error en las filas de la plantilla de carga masiva." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria OPEX):** Gobierna el presupuesto operativo asignado por año fiscal (fase) para obras no capitalizables.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal OPEX):** El saldo disponible por fase condiciona el cupo máximo que pueden cotizar los subproyectos asignados. Las transferencias permiten balancear partidas deficitarias sin necesidad de autorizaciones extraordinarias si se compensan entre contratos.
* **`RN-GLO-001` y `RN-GLO-002`:** Registro inmutable de transacciones presupuestales y control RBAC.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta de Presupuestos OPEX por Fase:** Monitoreo del consumo real y proyectado.
* **Capacidad 2: Asignación Unitaria y Ajuste de Presupuesto:** Configuración interactiva de techos presupuestales.
* **Capacidad 3: Transferencia Presupuestal Controlada:** Rebalanceo de fondos entre líneas con control bloqueante de saldo.
* **Capacidad 4: Importación Masiva Excel:** Carga batch de presupuestos por fase anual.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Transferencia Presupuestal Exitosa:**
  * **Dado que** la línea emisora cuenta con un saldo disponible mayor o igual al monto solicitado y es distinta a la receptora,
  * **Cuando** el analista confirma la transferencia en `/saveTableOpexPresupuestotransferencia`,
  * **Entonces** el sistema debita el monto en la emisora, lo acredita en la receptora de forma transaccional y actualiza la grilla.

* **Escenario 2: Rechazo por Saldo Insuficiente en Transferencia:**
  * **Dado que** la línea emisora tiene un saldo disponible menor al monto a transferir,
  * **Cuando** se intenta ejecutar la transferencia,
  * **Entonces** el sistema rechaza la operación con el mensaje: `"No existe el monto suficiente"` (`MSG-MAS-LNF-002`).

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta de Presupuestos OPEX por Fase** | `HU-MAS-065` | Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual | `presupuesto` | Consulta y Visualización | `04_borradores/HU-MAS-065/` (`Draft`) |
| **Capacidad 2: Asignación Unitaria y Ajuste de Presupuesto** | `HU-MAS-066` | Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase | `presupuesto` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-066/` (`Draft`) |
| **Capacidad 3: Transferencia Presupuestal Controlada** | `HU-MAS-067` | Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro | `presupuesto` | Transaccional / Rebalanceo | `04_borradores/HU-MAS-067/` (`Draft`) |
| **Capacidad 4: Importación Masiva Excel** | `HU-MAS-068` | Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel | `presupuesto` | Carga Masiva / Procesamiento Batch | `04_borradores/HU-MAS-068/` (`Draft`) |
