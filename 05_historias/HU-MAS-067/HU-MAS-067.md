---
id: "HU-MAS-067"
code: "HU-MAS-067"
title: "Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro"
status: "Generated"
priority: "High"
estimate_story_points: 8.00
dev_hours: 12.00
qa_hours: 2.00
arch_hours: 6.00
total_hours: 28.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-065"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-067"
  - "MSG-MAS-LNF-002"
  - "MSG-MAS-LNF-003"
  - "MSG-MAS-ERR-067"
  - "MSG-MAS-CNF-067"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-067: Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-067` |
| **Título** | Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX con Control de Sobregiro |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Configuración de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`) |
| **Complejidad / Estimación** | Media (Prioridad Alta) / 8.00 Story Points (12h Dev, 2h QA, 6h Arq = 28h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX |

### Declaración de la Historia
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** disponer de un diálogo modal para seleccionar una Línea OPEX emisora y una Línea OPEX receptora, ingresar un importe y transferir fondos entre ellas con validación atómica en caliente,  
**Para** rebalancear oportunamente partidas presupuestarias entre contratos con holgura hacia líneas deficitarias con demanda operativa urgente, evitando bloqueos en la emisión de órdenes de compra sin alterar el techo presupuestal global corporativo (`RN-MAS-022`, `RN-GLO-001`).

---

## 2. Especificación Funcional

### 2.1 Alcance y Componentes del Negocio
- **Disparador:** Botón *"Transferencia entre Líneas"* (`btnAbrirModalTransferencia`) en la consola de presupuestos (`HU-MAS-065`).
- **Modal de Rebalanceo (`mdlTransferenciaPresupuestal`):**
  - Selector `cboLineaEmisora`: Lista líneas operativas con saldo disponible $> 0$. Al seleccionar, muestra su saldo actual y saldo proyectado resultante.
  - Selector `cboLineaReceptora`: Lista líneas destino activas. Valida en caliente que no sea idéntica a la emisora (`RN-MAS-022`).
  - Campo `txtMontoTransferir`: Input numérico con máscara de moneda (`S/ #,##0.00`). Valida que el monto sea mayor a cero y no exceda el saldo disponible de la emisora.
  - Visualizadores de Saldo Proyectado en Tiempo Real:
    - $\text{Saldo Proyectado Emisora} = \text{Saldo Actual Emisora} - \text{Monto a Transferir}$
    - $\text{Saldo Proyectado Receptora} = \text{Saldo Actual Receptora} + \text{Monto a Transferir}$
- **Validaciones de Negocio Bloqueantes (`RN-MAS-022`):**
  1. Si `cboLineaEmisora == cboLineaReceptora`, se emite alerta `MSG-MAS-LNF-003`: *"No se puede transferir a la misma linea y fase."*
  2. Si `montoTransferir > saldoDisponibleEmisora`, se emite alerta `MSG-MAS-LNF-002`: *"No existe el monto suficiente."*
- **Persistencia Transaccional Atómica (Débito y Crédito):**
  - Se debita el monto en la línea emisora y se acredita en la receptora bajo una misma transacción de base de datos.
  - Se registra el movimiento en la tabla de bitácora `lineaopex_fase_transferencia` con auditoría inmutable (`RN-GLO-001`).
- **Feedback:** Cierre de modal con notificación `MSG-MAS-SUC-067` y refresco automático de los saldos de ambas líneas en la grilla principal.

### 2.2 Diagrama de Flujo Funcional

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Modal mdlTransferenciaPresupuestal)"]
        UI_OPEN["1. Clic en 'Transferir' en HU-MAS-065"]
        UI_SELECT["2. Selección de Línea Emisora y Receptora"]
        UI_MONTO["3. Ingreso de Monto y Cálculo de Saldos Proyectados"]
        UI_CONFIRM["4. Clic en 'Confirmar Transferencia'"]
        UI_ERR["5a. Despliegue de Alerta de Bloqueo / Sobregiro"]
        UI_OK["5b. Notificación Toast MSG-MAS-SUC-067 y recarga de grilla"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_SCOPE{"¿Usuario cuenta con scope transfer? (RN-GLO-002)"}
        VAL_MISMA{"¿Línea Emisora == Línea Receptora? (RN-MAS-022)"}
        VAL_FONDOS{"¿Saldo Disponible Emisora >= Monto? (RN-MAS-022)"}
        TX_ATOMIC["Transacción Atómica: Débito en Emisora + Crédito en Receptora"]
        AUDIT_LOG["Persistir histórico en lineaopex_fase_transferencia (RN-GLO-001)"]
    end

    A --> UI_OPEN
    UI_OPEN --> UI_SELECT
    UI_SELECT --> UI_MONTO
    UI_MONTO --> UI_CONFIRM
    UI_CONFIRM --> VAL_SCOPE

    VAL_SCOPE -- "No autorizado" --> UI_ERR
    VAL_SCOPE -- "Autorizado" --> VAL_MISMA

    VAL_MISMA -- "Es la misma línea" --> UI_ERR
    VAL_MISMA -- "Distintas" --> VAL_FONDOS

    VAL_FONDOS -- "Saldo insuficiente" --> UI_ERR
    VAL_FONDOS -- "Saldo suficiente" --> TX_ATOMIC

    TX_ATOMIC --> AUDIT_LOG
    AUDIT_LOG --> UI_OK
    UI_OK --> A
```

### 2.3 Reglas de Negocio Vinculadas
- **`RN-MAS-010` (Exclusividad OPEX):** Los fondos transferidos corresponden estrictamente a gasto corriente sin mezcla con fondos de capitalización CAPEX.
- **`RN-MAS-022` (Control de Sobregiro y Exclusión Mutua):** La emisora debe poseer fondos suficientes para no incurrir en sobregiro, y no se permite la transferencia entre la misma línea y fase.
- **`RN-GLO-001` (Auditoría Transaccional Inmutable):** Toda transferencia genera un registro histórico inmutable con emisor, receptor, importe, fecha y usuario de sesión.
- **`RN-GLO-002` (Control RBAC):** Requiere scope `mas_despliegue:presupuesto:linea_fase:transfer`.

---

## 3. Especificación Técnica y Arquitectura de Integración

### 3.1 Contrato REST OpenAPI 3.0
- **Método y Ruta:** `POST /presupuesto/lineas-fases/transferir`
- **Seguridad:** Bearer JWT con scope `mas_despliegue:presupuesto:linea_fase:transfer`
- **Payload Request:**
  ```json
  {
    "idLineaEmisora": 201,
    "idLineaReceptora": 202,
    "montoTransferir": 30000.00
  }
  ```
- **Respuesta Exitosa (HTTP 200 OK):**
  ```json
  {
    "idTransferencia": 8801,
    "idLineaEmisora": 201,
    "idLineaReceptora": 202,
    "montoTransferido": 30000.00,
    "nuevoSaldoEmisora": 70000.00,
    "nuevoSaldoReceptora": 50000.00,
    "fechaTransferencia": "2026-11-11T18:30:00Z",
    "idUsuarioRegistro": "calvarado",
    "mensaje": "Transferencia presupuestal exitosa."
  }
  ```
- **Respuesta Conflicto Financiero (HTTP 422 Unprocessable Entity - RFC 7807):**
  ```json
  {
    "type": "https://api.telefonica.com/errors/financial-overdraft",
    "title": "Unprocessable Entity",
    "status": 422,
    "detail": "No existe el monto suficiente.",
    "instance": "/api/v1/presupuesto/lineas-fases/transferir"
  }
  ```

### 3.2 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Selecciona emisora, receptora e ingresa monto
    User->>FE: Clic en "Confirmar Transferencia"
    FE->>AGW: POST /api/v1/presupuesto/lineas-fases/transferir (Payload JSON, Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:linea_fase:transfer'
    AGW->>MS: Enruta transacción

    Note over MS,DB: Inicio de Transacción Serializable con Bloqueo Pesimista
    MS->>DB: SELECT * FROM lineaopex_fase WHERE id_linea_opex_fase IN (201, 202) FOR UPDATE
    DB-->>MS: Retorna ambas entidades bloqueadas

    MS->>MS: Valida idEmisora != idReceptora (RN-MAS-022)
    MS->>MS: Valida saldoDisponibleEmisora >= montoTransferir (RN-MAS-022)

    alt Si el saldo es insuficiente
        MS-->>FE: HTTP 422 Unprocessable Entity (MSG-MAS-LNF-002)
        FE-->>User: Despliega alerta "No existe el monto suficiente"
    else Fondos suficientes
        MS->>DB: UPDATE lineaopex_fase SET presupuesto_base = presupuesto_base - 30000 WHERE id_linea_opex_fase = 201
        MS->>DB: UPDATE lineaopex_fase SET presupuesto_base = presupuesto_base + 30000 WHERE id_linea_opex_fase = 202
        MS->>DB: INSERT INTO lineaopex_fase_transferencia (id_linea_emisora, id_linea_receptora, monto, fecha_registro, id_usuario_registro) VALUES (...)
        DB-->>MS: Confirmación de transacción
        MS-->>AGW: HTTP 200 OK (TransferenciaPresupuestoResponse)
        AGW-->>FE: HTTP 200 OK
        FE->>FE: Cierra modal, emite MSG-MAS-SUC-067 y refresca grilla
        FE-->>User: Muestra Toast de éxito
    end
```

---

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Transferencia presupuestal exitosa entre dos líneas OPEX distintas (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:transfer" está autenticado en la consola,
- **Y** la línea emisora cuenta con un saldo disponible de S/ 100,000.00 y la receptora de S/ 20,000.00,
- **Cuando** abre el modal de transferencia, selecciona ambas líneas e ingresa un monto de S/ 30,000.00,
- **Y** presiona el botón "btnConfirmarTransferencia",
- **Entonces** el sistema ejecuta la transferencia atómica debitando S/ 30,000.00 en la emisora y acreditando S/ 30,000.00 en la receptora,
- **Y** registra el movimiento en `lineaopex_fase_transferencia` (`RN-GLO-001`),
- **Y** cierra el modal mostrando el mensaje oficial `MSG-MAS-SUC-067`: *"Transferencia presupuestal exitosa."*,
- **Y** actualiza la grilla mostrando los nuevos saldos (Emisora: S/ 70,000.00, Receptora: S/ 50,000.00).

### Escenario 2: Bloqueo de transferencia por saldo insuficiente en la línea emisora (`RN-MAS-022`)
- **Dado que** la línea emisora cuenta con un saldo disponible de S/ 15,000.00,
- **Cuando** el usuario intenta transferir un monto de S/ 25,000.00,
- **Entonces** el sistema bloquea la operación con código HTTP 422 Unprocessable Entity,
- **Y** despliega la alerta oficial `MSG-MAS-LNF-002`: *"No existe el monto suficiente."*,
- **Y** no realiza ningún débito ni crédito en la base de datos.

### Escenario 3: Bloqueo de transferencia hacia la misma línea y fase (`RN-MAS-022`)
- **Dado que** el usuario selecciona una línea como emisora,
- **Cuando** intenta seleccionar exactamente la misma línea como receptora,
- **Entonces** el sistema valida la regla de exclusión mutua,
- **Y** muestra la alerta oficial `MSG-MAS-LNF-003`: *"No se puede transferir a la misma linea y fase."*,
- **Y** mantiene inactivo el botón de confirmación.

---

## 5. Trazabilidad, Dependencias y Enlaces

### 5.1 Enlaces de Documentación Local
- **Especificación Funcional Detallada:** [HU-MAS-067-funcional.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-067/HU-MAS-067-funcional.md)
- **Visor Funcional Interactivo:** [HU-MAS-067-funcional.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-067/HU-MAS-067-funcional.html)
- **Especificación Técnica Detallada (SDD):** [HU-MAS-067-tecnica.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-067/HU-MAS-067-tecnica.md)
- **Visor Técnico Interactivo (SDD):** [HU-MAS-067-tecnica.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-067/HU-MAS-067-tecnica.html)

### 5.2 Dependencias del Framework HubLean
- **Historia Prerrequisito:** `HU-MAS-065` (Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase).
- **Historias Hermanas:**
  - `HU-MAS-066`: Asignación unitaria y ajuste de techo presupuestal OPEX.
  - `HU-MAS-068`: Carga masiva de presupuestos vía Excel.

