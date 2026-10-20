---
flow_id: "FLUJO-MAS-GES-REGISTRO-IP-GRUPAL"
name: "Flujo de Gestión de Obras: Registro y Alta de Itemplan Grupal (Bolsa)"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-003"
  antecessor_stories:
    - "HU-MAS-ADM-001"
  successor_stories:
    - "HU-MAS-GES-002"
    - "HU-MAS-ADM-003"
legacy_trace:
  route: "ItemplanBolsa/registro"
  permission_db_id: 449
  module_parent_id: 448
  controller: "controllers/cf_planobra_bolsa/C_registro_planobra_bolsa.php"
  view: "views/vf_planobra_bolsa/v_registro_planobra_bolsa.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Registro y Alta de Itemplan Grupal (Bolsa)

> **Identificador:** `FLUJO-MAS-GES-REGISTRO-IP-GRUPAL`  
> **Propósito Operativo:** Crear y parametrizar de manera atómica expedientes agrupadores de obras (*Itemplan Bolsa*) bajo el modelo de gestión OPEX para Más Despliegue. Este flujo permite seleccionar la combinatoria de subproyecto, empresa colaboradora (EECC), contrato marco padre y línea OPEX, generando el código correlativo oficial de bolsa (`itemplan_bolsa`) y asociando simultáneamente la nómina inicial de obras hijas candidatas, orquestando su transición sincronizada hacia el estado operativo correspondiente.  
> **Ruta Legacy de Acceso:** Menú Principal -> Itemplan Grupal + Despliegues -> *Registro IP Grupal* (`/ItemplanBolsa/registro`) | Permiso DB: `449` (Padre `448`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir el alta controlada de bolsas de obras para optimizar la certificación y emisión masiva de órdenes de compra:

1. **CONFIGURACIÓN DE PARÁMETROS MAESTROS DE LA BOLSA:**  
   Selección en cascada del Subproyecto (con flag OPEX activo), la Empresa Colaboradora adjudicada, el Contrato Marco Padre vigente y la Línea OPEX presupuestal asignada.
2. **SELECCIÓN Y ASOCIACIÓN DE OBRAS HIJAS:**  
   Búsqueda y filtrado de Itemplans individuales aptos para integración grupal (mismo subproyecto y EECC, sin bolsa previa asignada). Selección mediante casillas de verificación.
3. **GENERACIÓN DEL CORRELATIVO ATÓMICO:**  
   Cálculo inmutable del nuevo identificador de bolsa a través de `secuencia_itemplan_bolsa` y persistencia en `planobra_bolsa`.
4. **VINCULACIÓN ATÓMICA DE OBRAS HIJAS Y TRANSICIÓN DE ESTADO:**  
   Actualización de los Itemplans seleccionados en `planobra` asignándoles el `itemplan_bolsa` generado, actualizando su costo acumulado e insertando la bitácora en `log_planobra_bolsa`.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor de Despliegue (TDP) | Analista GETEC / Finanzas | Empresa Colaboradora (EECC) | HubLean / Backend Core | SAP ERP (Línea OPEX) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Selección de Parámetros de Bolsa** | **A / R** | C | I | **S** (Combos Dinámicos) | - |
| **2. Selección de Obras Hijas** | **A / R** | C | I | **R** (Valida No Colisión) | - |
| **3. Generación y Registro de Bolsa** | **A / R** | C | I | **R** (Transacción ACID) | I |
| **4. Asignación Presupuestal OPEX** | C | **A / R** | I | **R** (Vincula Línea) | **S** (Valida Techo SAP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Formulario de Alta de Itemplan Bolsa"]
        start_node(["🟢 Inicio: Acceso a Registro IP Grupal"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_form["📋 Cargar Formulario de Registro"]
        load_form --> select_subproy["Select: Subproyecto (flg_opex = 1)"]
        select_subproy --> select_eecc["Select: Empresa Colaboradora (EECC)"]
        select_eecc --> select_contrato["Select: Contrato Marco Padre Vigente"]
        select_contrato --> select_linea["Select: Línea OPEX / Combinatoria"]
    end

    subgraph S2 ["2. Selección de Obras Hijas Candidatas"]
        select_linea --> fetch_obras["🔍 Consultar Itemplans Aptos para la Bolsa"]
        fetch_obras --> render_obras_table["📊 Desplegar Grilla de Obras Disponibles"]
        render_obras_table --> pick_obras["👆 Marcar Checkboxes de Obras Hijas"]
        pick_obras --> calc_total["💰 Calcular Costo Total Acumulado en Vivo"]
        calc_total --> validate_min{"❓ ¿Al menos una obra hija seleccionada?"}
        validate_min -- "No" --> alert_min["⚠️ Alerta: Debe asociar por lo menos una obra a la bolsa"]
        alert_min --> render_obras_table
        validate_min -- "Sí" --> confirm_reg["👆 Confirmar Registro de Itemplan Bolsa"]
    end

    subgraph S3 ["3. Persistencia Transaccional y Asignación"]
        confirm_reg --> begin_tx["⚙️ Iniciar Transacción ACID"]
        begin_tx --> gen_correlativo["🔢 Obtener y Bloquear Próximo Correlativo de Bolsa"]
        gen_correlativo --> insert_bolsa["📝 INSERT en planobra_bolsa"]
        insert_bolsa --> link_hijos["📝 UPDATE planobra: SET itemplan_bolsa = ? WHERE itemplan IN (...)"]
        link_hijos --> log_audit["📝 INSERT en log_planobra_bolsa"]
        log_audit --> commit_tx["✅ Commit Transacción"]
        commit_tx --> notify_ok["🔔 Notificar: 'Itemplan Bolsa registrado exitosamente'"]
        notify_ok --> redirect_consulta["🔄 Redirigir a Consulta IP Grupal"]
        redirect_consulta --> end_node(["🔴 Fin: Proceso Concluido"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Despliegue
    participant UI as Consola Web (/ItemplanBolsa/registro)
    participant Core as Backend HubLean (C_registro_planobra_bolsa)
    participant ModelBolsa as planobrabolsa_model
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /ItemplanBolsa/registro
    UI->>Core: 2. GET /ItemplanBolsa/registro
    Core-->>UI: 3. Carga combos de configuración inicial

    Operador->>UI: 4. Selecciona Subproyecto y EECC
    UI->>Core: 5. POST /getObrasDisponiblesParaBolsa (idSubProyecto, idEmpresaColab)
    Core->>ModelBolsa: 6. getItemsDisponiblesParaBolsa(idSubProyecto, idEmpresaColab)
    ModelBolsa->>DB: 7. SELECT * FROM planobra WHERE idSubProyecto = ? AND idEmpresaColab = ? AND itemplan_bolsa IS NULL AND idEstadoPlan IN (1, 2)
    DB-->>ModelBolsa: 8. Obras disponibles
    Core-->>UI: 9. Grilla interactiva de obras con checkboxes

    Operador->>UI: 10. Selecciona obras, contrato marco, línea OPEX y pulsa Guardar
    UI->>Core: 11. POST /registrarItemplanBolsa (payloadRegistro)
    Core->>Core: 12. Validar campos obligatorios y array de obras no vacío
    Core->>DB: 13. BEGIN TRANSACTION
    Core->>ModelBolsa: 14. getNextCorrelativoBolsa()
    ModelBolsa->>DB: 15. SELECT nextval('secuencia_itemplan_bolsa') FOR UPDATE
    DB-->>ModelBolsa: 16. Retorna código bolsa (ej: IPB-2024-0045)
    Core->>ModelBolsa: 17. insertPlanObraBolsa(dataBolsa)
    ModelBolsa->>DB: 18. INSERT INTO planobra_bolsa VALUES (...)
    Core->>ModelBolsa: 19. updateItemplanHijos(itemplan_bolsa, arrayObras)
    ModelBolsa->>DB: 20. UPDATE planobra SET itemplan_bolsa = ? WHERE itemplan IN (...)
    Core->>ModelBolsa: 21. insertLogPlanobraBolsa(dataLog)
    ModelBolsa->>DB: 22. INSERT INTO log_planobra_bolsa VALUES (...)
    Core->>DB: 23. COMMIT
    Core-->>UI: 24. JSON { error: 0, msj: "Bolsa registrada con éxito", itemplan_bolsa: "IPB-2024-0045" }
    UI->>UI: 25. Redirige a /ItemplanBolsa/consulta
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles del Formulario de Registro (`/ItemplanBolsa/registro`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` (`flg_opex = 1`) | Obligatorio. Determina la tipología de obras. |
| **Empresa Colaboradora** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Obligatorio. Contratista único de la bolsa. |
| **Contrato Marco Padre** | `#selectContratoPadre` | Select Dropdown | Catálogo `contrato_padre` | Obligatorio. Marco legal que ampara las partidas. |
| **Línea OPEX** | `#selectLineaOpex` | Select Dropdown | Catálogo `lineaopex` | Obligatorio. Bolsa presupuestal que imputa el gasto. |
| **Descripción / Nombre Bolsa**| `#txtNombreBolsa` | Input Texto | Alfanumérico libre | Obligatorio. Identificación descriptiva de la bolsa. |
| **Grilla de Obras Candidatas** | `#tblObrasDisponibles` | Grilla Tabular con Checkboxes | Registros de `planobra` | Columnas: `[X]`, `ITEMPLAN`, `NOMBRE OBRA`, `ESTACIÓN`, `COSTO MO`. |
| **Botón Registrar** | `#btnGuardarBolsa` | Botón Primario | Texto: "Registrar Bolsa" | Dispara validación y confirmación. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-REGBOL-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Parámetros maestros incompletos | `MSG-MAS-REGBOL-002` | Campos requeridos vacíos | GESTIÓN DE OBRAS | Bloqueo en cliente/servidor | "Debe completar todos los campos obligatorios del formulario." |
| No seleccionó ninguna obra hija | `MSG-MAS-REGBOL-003` | `count($arrayObras) == 0` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Debe seleccionar por lo menos un Itemplan hijo para registrar la bolsa." |
| Obra seleccionada ya asignada a otra bolsa | `MSG-MAS-REGBOL-004` | `itemplan_bolsa IS NOT NULL` | GESTIÓN DE OBRAS | Bloqueo por concurrencia | "Uno de los Itemplans seleccionados ya fue asociado a otra bolsa por otro usuario." |
| Error en transacción BD | `MSG-MAS-REGBOL-005` | Fallo de inserción SQL | ARQUITECTURA / DB | Rollback transaccional | "Hubo un error al registrar la bolsa grupal, inténtelo de nuevo." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad y Campos Obligatorios):** La bolsa exige subproyecto, contratista, contrato marco y línea OPEX obligatorios.
* **`RN-MAS-011` (Gobierno de Itemplan Grupal):** Un Itemplan hijo solo puede pertenecer a una única bolsa a la vez.
* **`RN-MAS-020` (Transición Bolsa-Hijos):** La creación de la bolsa actualiza el estado de imputación de las obras hijas.
* **`RN-MAS-021` (Fast-Track Bolsa a EN OBRA):** Al generarse la bolsa y su OC, las obras hijas transicionan fluidamente a ejecución.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** Solo se admiten contratos marco vigentes asignados a la EECC seleccionada.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro inmutable de la creación de bolsa en `log_planobra_bolsa`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Parametrización Multicriterio de Bolsa:** Configuración en cascada con validación de contrato y presupuesto OPEX.
* **Capacidad 2: Asociación Atómica de Obras Hijas:** Selección de nómina de Itemplans compatibles sin duplicidad.
* **Capacidad 3: Transaccionalidad Segura y Generación de Correlativo:** Asignación de código oficial y trazabilidad.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Registro Exitoso de Itemplan Bolsa:**
  * **Dado que** un gestor ingresa a `/ItemplanBolsa/registro`, selecciona subproyecto, EECC, contrato marco y línea OPEX,
  * **Cuando** marca 3 obras hijas disponibles y pulsa "Registrar Bolsa",
  * **Entonces** el sistema genera el correlativo de bolsa, persiste `planobra_bolsa`, vincula las 3 obras actualizando `planobra.itemplan_bolsa` y redirige a la consulta de bolsas.

* **Escenario 2: Bloqueo por Ausencia de Obras Hijas:**
  * **Dado que** el operador completó los combos de cabecera pero no marcó ningún checkbox de obra,
  * **Cuando** intenta pulsar "Registrar Bolsa",
  * **Entonces** el sistema bloquea el registro con el mensaje: `"Debe seleccionar por lo menos un Itemplan hijo para registrar la bolsa."` (`MSG-MAS-REGBOL-003`).
