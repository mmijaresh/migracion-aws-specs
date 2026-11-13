---
id: "HU-MAS-065"
code: "HU-MAS-065"
title: "Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual"
status: "Generated"
priority: "Low"
estimate_story_points: 6.00
dev_hours: 8.00
qa_hours: 2.00
arch_hours: 4.00
total_hours: 20.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-065"
  - "MSG-MAS-LNF-001"
  - "MSG-MAS-ERR-065"
  - "MSG-MAS-SEC-002"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-065: Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-065` |
| **Título** | Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas OPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Configuración de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`) |
| **Complejidad / Estimación** | Baja / 6.00 Story Points (8h Dev, 2h QA, 4h Arq = 20h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero OPEX / Gestor Integratel |

### Declaración de la Historia
**Como** Analista GETEC o Supervisor Financiero de la Unidad de Gestión Operativa,  
**Quiero** acceder a una consola interactiva de consulta para filtrar por Línea OPEX y Fase Anual, y visualizar en una grilla de datos el estado presupuestal de cada línea de gasto corriente con el detalle de Presupuesto Base, Monto Real ejecutado, Monto Proyectado y Saldo Disponible,  
**Para** supervisar en tiempo real la disponibilidad de fondos de gasto operativo en Más Despliegue, identificando líneas con riesgo de sobregiro o déficit para coordinar oportunamente ampliaciones o rebalanceos presupuestales antes de la emisión de órdenes de compra (`RN-MAS-022`).

---

## 2. Especificación Funcional

### 2.1 Alcance y Componentes del Negocio
- **Ruta de Acceso:** `/presupuesto/linea-opex/fases`, protegida por el scope `mas_despliegue:presupuesto:linea_fase:read`.
- **Barra de Acciones Globales:**
  - Botón `btnAbrirModalAsignacionPresupuesto`: Dispara el modal de alta/ajuste unitario (`HU-MAS-066`).
  - Botón `btnAbrirModalTransferencia`: Dispara el modal de transferencia presupuestal entre líneas (`HU-MAS-067`).
  - Botón `btnAbrirModalCargaMasiva`: Dispara el modal de importación masiva de techos vía Excel (`HU-MAS-068`).
- **Panel de Filtros Dinámicos (`pnlFiltrosLineaFase`):**
  - `cboFiltroLineaOpex`: Selector con autocompletado de líneas operativas activas.
  - `cboFiltroFase`: Selector por año fiscal o fase presupuestal activa.
  - Botón `btnFiltrarPresupuestos`: Ejecuta la consulta y recarga la grilla.
  - Botón `btnLimpiarFiltros`: Restablece los selectores y carga el universo completo.
- **Grilla de Consulta Financiera (`tblPresupuestosLineaFase`):**
  - Despliega 7 columnas: Línea OPEX, Fase, Presupuesto Base, Monto Real, Monto Proyectado, Monto Disponible y Acciones.
  - **Fórmula de Cálculo Dinámico:**
    $$\text{Monto Disponible} = \text{Presupuesto Base} - (\text{Monto Real} + \text{Monto Proyectado})$$
  - **Semáforo de Saldo Disponible:**
    - 🟢 **Verde:** Saldo remanente $> 20\%$ del presupuesto base (Saludable).
    - 🟡 **Ámbar:** Saldo remanente entre $0\%$ y $20\%$ (Alerta de agotamiento).
    - 🔴 **Rojo:** Saldo remanente $\le 0$ (Agotado / Sobregiro bloqueante).
  - Icono de edición en fila `icnAccionEditarPresupuesto`: Permite invocar el ajuste de techo para la línea seleccionada (`HU-MAS-066`).

### 2.2 Diagrama de Flujo Funcional

```mermaid
flowchart TD
    subgraph Actores ["Actores de Negocio"]
        A(["👤 Analista GETEC / Supervisor Finanzas"])
    end

    subgraph UI ["Interfaz de Usuario (Consola de Presupuestos)"]
        UI_NAV["1. Acceso a /presupuesto/linea-opex/fases"]
        UI_FILT["2. Selección opcional de Línea OPEX o Fase"]
        UI_BTN["3. Clic en 'btnFiltrarPresupuestos'"]
        UI_GRID["4. Despliegue de grilla con semáforo de saldo"]
        UI_MODALS["5. Clic en botones de acción: Alta, Transferencia o Excel"]
    end

    subgraph Core ["Motor de Negocio (+Despliegue)"]
        VAL_RBAC{"¿Sesión activa y scope read? (RN-GLO-002)"}
        FETCH_DATA["Consultar presupuestos en lineaopex_fase (RN-MAS-010)"]
        CALC_SALDO["Calcular: Saldo = Presupuesto - (Real + Proyectado) (RN-MAS-022)"]
        APPLY_SEMAFORO["Clasificar color semáforo: Verde (>20%), Ámbar (<=20%), Rojo (<=0)"]
        AUDIT_LOG["Registrar log de consulta (RN-GLO-001)"]
    end

    A --> UI_NAV
    UI_NAV --> VAL_RBAC
    VAL_RBAC -- "No autorizado" --> A
    VAL_RBAC -- "Autorizado" --> FETCH_DATA

    FETCH_DATA --> CALC_SALDO
    CALC_SALDO --> APPLY_SEMAFORO
    APPLY_SEMAFORO --> UI_GRID

    UI_GRID --> UI_FILT
    UI_FILT --> UI_BTN
    UI_BTN --> FETCH_DATA

    UI_GRID --> UI_MODALS
    UI_MODALS --> A
```

### 2.3 Reglas de Negocio Vinculadas
- **`RN-MAS-010` (Clasificación de Gasto OPEX):** Los presupuestos visualizados aplican exclusivamente a líneas operativas corrientes vinculadas a fases anuales.
- **`RN-MAS-022` (Validación de Disponibilidad Presupuestal OPEX):** El saldo disponible remanente gobierna el cupo máximo para autorizar nuevas obras en el sistema.
- **`RN-GLO-001` (Auditoría Transaccional):** Toda consulta y modificación conserva la trazabilidad del usuario de sesión y la fecha de última actualización.
- **`RN-GLO-002` (Control RBAC):** Requiere scope `mas_despliegue:presupuesto:linea_fase:read`.

---

## 3. Especificación Técnica y Arquitectura de Integración

### 3.1 Contrato REST OpenAPI 3.0
- **Método y Ruta:** `GET /presupuesto/lineas-fases`
- **Query Parameters:**
  - `idLineaOpex` (int64, opcional): Identificador de la línea.
  - `idFase` (int64, opcional): Identificador del año o fase presupuestal.
  - `page` (int, default: 0), `size` (int, default: 20)
- **Seguridad:** Bearer JWT (Scope: `mas_despliegue:presupuesto:linea_fase:read`)
- **Respuesta Exitosa (HTTP 200 OK):**
  ```json
  {
    "totalRegistros": 2,
    "pagina": 0,
    "tamano": 20,
    "elementos": [
      {
        "idLineaOpexFase": 201,
        "idLineaOpex": 10,
        "lineaOpex": "Mantenimiento Preventivo Red Fibra",
        "idFase": 2026,
        "fase": "2026",
        "presupuestoBase": 1500000.00,
        "montoReal": 450000.00,
        "montoProyectado": 200000.00,
        "montoDisponible": 850000.00,
        "porcentajeDisponible": 56.67,
        "alertaSemaforo": "VERDE",
        "estado": 1
      },
      {
        "idLineaOpexFase": 202,
        "idLineaOpex": 12,
        "lineaOpex": "Soporte Técnico Operativo Sitios",
        "idFase": 2026,
        "fase": "2026",
        "presupuestoBase": 800000.00,
        "montoReal": 650000.00,
        "montoProyectado": 120000.00,
        "montoDisponible": 30000.00,
        "porcentajeDisponible": 3.75,
        "alertaSemaforo": "AMBAR",
        "estado": 1
      }
    ]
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

    User->>FE: Accede a /presupuesto/linea-opex/fases
    FE->>AGW: GET /api/v1/presupuesto/lineas-fases?idFase=2026 (Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:linea_fase:read'
    AGW->>MS: Enruta petición de consulta

    MS->>DB: Consulta tabla lineaopex_fase con JOIN a lineaopex y fase
    DB-->>MS: Retorna filas con montos base, reales y proyectados

    loop Cálculo de saldo y semáforo
        MS->>MS: Disponible = Presupuesto - (Real + Proyectado)
        MS->>MS: Determina semáforo: VERDE (>20%), AMBAR (<=20%), ROJO (<=0)
    end

    MS-->>AGW: HTTP 200 OK (ConsultaLineaFasePageResponse)
    AGW-->>FE: HTTP 200 OK
    FE->>FE: Renderiza tblPresupuestosLineaFase con colores semánticos
    FE-->>User: Visualiza estado financiero en tiempo real
```

---

## 4. Criterios de Aceptación (BDD / Gherkin)

### Escenario 1: Consulta general exitosa de presupuestos de Líneas OPEX por Fase (Camino Feliz)
- **Dado que** el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:read" está autenticado en la consola,
- **Cuando** accede a la ruta "/presupuesto/linea-opex/fases",
- **Entonces** el sistema valida los privilegios RBAC,
- **Y** despliega la grilla con las columnas LÍNEA OPEX, FASE, PRESUPUESTO, REAL, PROYECTADO, DISPONIBLE y ACCIONES,
- **Y** calcula correctamente el monto disponible aplicando el semáforo condicional de alerta,
- **Y** muestra el mensaje de éxito `MSG-MAS-SUC-065`: *"Presupuestos de Líneas OPEX por Fase consultados exitosamente. Se encontraron {total} registros."*.

### Escenario 2: Filtrado por Fase anual activa
- **Dado que** el usuario se encuentra en la consola de presupuestos OPEX,
- **Cuando** selecciona la fase "2026" en `cboFiltroFase` y presiona `btnFiltrarPresupuestos`,
- **Entonces** el sistema realiza la consulta filtrada al backend,
- **Y** actualiza la grilla mostrando únicamente las líneas presupuestarias de la fase 2026.

### Escenario 3: Bloqueo de acceso por sesión expirada
- **Dado que** la sesión del usuario ha caducado,
- **Cuando** intenta interactuar con la consola de presupuestos,
- **Entonces** el sistema intercepta la petición con código HTTP 401 Unauthorized,
- **Y** redirige a la pantalla de login con el mensaje `MSG-MAS-LNF-001`: *"Su sesión ha expirado, ingrese nuevamente."*.

---

## 5. Trazabilidad, Dependencias y Enlaces

### 5.1 Enlaces de Documentación Local
- **Especificación Funcional Detallada:** [HU-MAS-065-funcional.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-065/HU-MAS-065-funcional.md)
- **Visor Funcional Interactivo:** [HU-MAS-065-funcional.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-065/HU-MAS-065-funcional.html)
- **Especificación Técnica Detallada (SDD):** [HU-MAS-065-tecnica.md](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-065/HU-MAS-065-tecnica.md)
- **Visor Técnico Interactivo (SDD):** [HU-MAS-065-tecnica.html](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-065/HU-MAS-065-tecnica.html)

### 5.2 Dependencias del Framework HubLean
- **Historias Prerrequisito:** Ninguna (Consola raíz del módulo de techos presupuestarios).
- **Historias Posteriores / Acciones Modales:**
  - `HU-MAS-066`: Asignación unitaria y ajuste de techo presupuestal OPEX.
  - `HU-MAS-067`: Transferencia y rebalanceo de fondos entre líneas OPEX.
  - `HU-MAS-068`: Carga masiva de presupuestos vía Excel.

