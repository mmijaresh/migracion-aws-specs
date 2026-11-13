---
id: "HU-MAS-066"
code: "HU-MAS-066"
title: "Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase"
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 10.00
qa_hours: 2.00
arch_hours: 4.00
total_hours: 24.00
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
  - "MSG-MAS-SUC-066"
  - "MSG-MAS-ERR-066"
  - "MSG-MAS-CFS-001"
  - "MSG-MAS-CNF-066"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-066: Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-066` |
| **Título** | Asignación Unitaria y Ajuste de Techo Presupuestal OPEX por Línea y Fase |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Configuración de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 2h QA, 4h Arq = 24h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX |

### Declaración de la Historia
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** disponer de un formulario modal interactivo (`mdlGestionPresupuestoLinea`) para asignar un nuevo techo presupuestal o ajustar el importe vigente de una Línea OPEX en una Fase anual específica,  
**Para** gobernar formalmente la capacidad de gasto de las operaciones ante ampliaciones corporativas o reducciones programadas, garantizando que el nuevo techo cubra estrictamente los montos ya comprometidos y preservando la trazabilidad financiera inmutable (`RN-MAS-022`, `RN-GLO-001`).

---

## 2. Especificación Funcional

### 2.1 Alcance y Componentes del Negocio
- **Modos de Operación:**
  1. **Modo Creación:** Invocado desde `btnAbrirModalAsignacionPresupuesto` en la consola (`HU-MAS-065`). Permite seleccionar una Línea OPEX y Fase anual que aún no tengan techo asignado, e ingresar el monto inicial.
  2. **Modo Edición / Ajuste:** Invocado desde el icono `icnAccionEditarPresupuesto` de una fila existente en la grilla. Muestra la línea y fase bloqueadas (`read-only`), visualiza el importe comprometido actual ($\text{Real} + \text{Proyectado}$) y permite ingresar el nuevo techo presupuestal.
- **Validación de Techo Mínimo Comprometido (`RN-MAS-022`):**
  - El nuevo presupuesto no puede ser inferior a la suma del monto real liquidado y el monto proyectado en trámite:
    $$\text{Presupuesto Nuevo} \ge \text{Monto Real} + \text{Monto Proyectado}$$
  - En caso de intentar reducir el techo por debajo de dicho umbral, el sistema bloquea el guardado con código HTTP 422 y emite el mensaje `MSG-MAS-ERR-066`.
- **Auditoría Inmutable (`RN-GLO-001`):** Se registran el usuario responsable, timestamp oficial y estado activo en `lineaopex_fase`.
- **Actualización Reactiva:** Cierre de modal con notificación `MSG-MAS-SUC-066` y recálculo automático del saldo disponible en la grilla principal.

### 2.2 Diagrama de Flujo Funcional

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Modal mdlGestionPresupuestoLinea)"]
        UI_OPEN["1. Clic en 'Asignar Techo' o icono de edición en HU-MAS-065"]
        UI_FORM["2. Formulario: Selección de Línea, Fase y Captura de Monto"]
        UI_VERIF["3. Validación reactiva de monto en cliente"]
        UI_SAVE["4. Clic en 'Guardar Presupuesto'"]
        UI_ERR["5a. Alerta de error: Monto inferior a comprometido"]
        UI_OK["5b. Notificación de éxito MSG-MAS-SUC-066 y recarga de grilla"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_AUTH{"¿Usuario cuenta con scope write? (RN-GLO-002)"}
        VAL_OPEX{"¿Línea es de naturaleza OPEX? (RN-MAS-010)"}
        VAL_MINIMO{"¿Monto >= Real + Proyectado? (RN-MAS-022)"}
        PERSIST_DB["Insertar o Actualizar lineaopex_fase con auditoría (RN-GLO-001)"]
    end

    A --> UI_OPEN
    UI_OPEN --> UI_FORM
    UI_FORM --> UI_VERIF
    UI_VERIF --> UI_SAVE
    UI_SAVE --> VAL_AUTH

    VAL_AUTH -- "No autorizado" --> UI_ERR
    VAL_AUTH -- "Autorizado" --> VAL_OPEX

    VAL_OPEX -- "Válido" --> VAL_MINIMO
    VAL_MINIMO -- "Monto inferior (Inválido)" --> UI_ERR
    VAL_MINIMO -- "Monto suficiente (Válido)" --> PERSIST_DB

    PERSIST_DB --> UI_OK
    UI_OK --> A
```

### 2.3 Reglas de Negocio Vinculadas
- **`RN-MAS-010` (Exclusividad de Gasto OPEX):** Los techos aplican únicamente a líneas operativas corrientes sin admitir mezcla con fondos CAPEX.
- **`RN-MAS-022` (Techo Mínimo Comprometido):** Se prohíbe generar saldos negativos mediante ajustes de presupuesto. El nuevo techo debe cubrir la totalidad de compromisos preexistentes ($\text{Real} + \text{Proyectado}$).
- **`RN-GLO-001` (Auditoría Inmutable):** Se audita inmutablemente el usuario de registro o modificación y timestamp en `lineaopex_fase`.
- **`RN-GLO-002` (Control RBAC):** Requiere scope `mas_despliegue:presupuesto:linea_fase:write`.

---

## 3. Especificación Técnica y Arquitectura de Integración

### 3.1 Contratos REST OpenAPI 3.0
1. **Creación de Techo Presupuestal:**
   - `POST /presupuesto/lineas-fases` (HTTP 201 Created)
2. **Ajuste / Modificación de Techo Presupuestal:**
   - `PUT /presupuesto/lineas-fases/{idLineaOpexFase}` (HTTP 200 OK)
3. **Payload Request:**
   ```json
   {
     "idLineaOpex": 10,
     "idFase": 2026,
     "presupuestoBase": 1800000.00
   }
   ```
4. **Respuesta Conflicto / Validación Financiera (HTTP 422 Unprocessable Entity):**
   ```json
   {
     "type": "https://api.telefonica.com/errors/financial-validation",
     "title": "Unprocessable Entity",
     "status": 422,
     "detail": "El monto de presupuesto ingresado debe ser mayor a cero y no puede ser inferior a la suma del monto real y proyectado ya comprometido (S/ 1,570,000.00).",
     "instance": "/api/v1/presupuesto/lineas-fases/201"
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

    User->>FE: Ingresa nuevo monto en modal y pulsa "Guardar"
    FE->>AGW: PUT /api/v1/presupuesto/lineas-fases/201 (Payload JSON, Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:linea_fase:write'
    AGW->>MS: Enruta petición con usuario propagado

    MS->>DB: SELECT * FROM lineaopex_fase WHERE id_linea_opex_fase = 201 AND estado = 1
    DB-->>MS: Retorna registro actual (Real: 450k, Proy: 200k)

    MS->>MS: Evalúa RN-MAS-022: ¿Monto >= 650,000.00?

    alt Si el monto propuesto es menor a lo comprometido
        MS-->>FE: HTTP 422 Unprocessable Entity (MSG-MAS-ERR-066)
        FE-->>User: Muestra alerta en modal resaltando monto mínimo
    else Monto válido
        MS->>DB: UPDATE lineaopex_fase SET presupuesto_base = :monto, fecha_modificacion = NOW(), id_usuario_modificacion = :user WHERE id_linea_opex_fase = 201
        DB-->>MS: Confirmación de actualización
        MS-->>AGW: HTTP 200 OK (GestionPresupuestoResponse)
        AGW-->>FE: HTTP 200 OK
        FE->>FE: Cierra modal, emite MSG-MAS-SUC-066 y recarga grilla
        FE-->>User: Notificación Toast de éxito
    end
```

---

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Asignación unitaria exitosa de nuevo presupuesto para Línea OPEX y Fase (Camino Feliz)
- **Dado que** el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:write" está autenticado en la consola,
- **Y** abrió el modal `mdlGestionPresupuestoLinea` en modo creación,
- **Cuando** selecciona la línea "Mantenimiento Fibra", la fase "2026" e ingresa el monto "1500000.00",
- **Y** presiona el botón `btnGuardarPresupuesto`,
- **Entonces** el sistema valida que no existe techo previo activo para dicha combinación,
- **Y** persiste el registro en `lineaopex_fase` con estado ACTIVO y datos de auditoría (`RN-GLO-001`),
- **Y** cierra el modal mostrando la confirmación oficial `MSG-MAS-SUC-066`,
- **Y** actualiza la grilla principal reflejando el nuevo presupuesto y saldo disponible.

### Escenario 2: Bloqueo de ajuste por monto inferior a lo ya comprometido (`RN-MAS-022`)
- **Dado que** una línea OPEX registra una suma de Monto Real + Proyectado de S/ 650,000.00,
- **Cuando** el usuario intenta reducir el presupuesto ingresando un valor de S/ 500,000.00,
- **Entonces** el sistema rechaza la operación con código HTTP 422 Unprocessable Entity,
- **Y** despliega la alerta `lblErrorMontoInvalido` con el mensaje oficial `MSG-MAS-ERR-066`: *"El monto de presupuesto ingresado debe ser mayor a cero y no puede ser inferior a la suma del monto real y proyectado ya comprometido."*,
- **Y** mantiene el modal abierto sin alterar los valores en base de datos.

### Escenario 3: Cancelación de la gestión presupuestal sin guardar cambios
- **Dado que** el usuario modificó el monto en el modal de presupuesto,
- **Cuando** hace clic en el botón `btnCancelarPresupuesto`,
- **Entonces** el modal se cierra y restaura los valores previos en pantalla sin impacto en base de datos.

---

## 5. Trazabilidad, Dependencias y Enlaces

### 5.1 Enlaces de Documentación Local
- **Especificación Funcional Detallada:** [HU-MAS-066-funcional.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-066/HU-MAS-066-funcional.md)
- **Visor Funcional Interactivo:** [HU-MAS-066-funcional.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-066/HU-MAS-066-funcional.html)
- **Especificación Técnica Detallada (SDD):** [HU-MAS-066-tecnica.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-066/HU-MAS-066-tecnica.md)
- **Visor Técnico Interactivo (SDD):** [HU-MAS-066-tecnica.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-066/HU-MAS-066-tecnica.html)

### 5.2 Dependencias del Framework HubLean
- **Historia Prerrequisito:** `HU-MAS-065` (Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase).
- **Historias Hermanas:**
  - `HU-MAS-067`: Transferencia y rebalanceo de fondos entre líneas OPEX.
  - `HU-MAS-068`: Carga masiva de presupuestos vía Excel.

