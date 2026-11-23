---
id: "HU-MAS-073"
code: "HU-MAS-073"
title: "Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
dev_hours: 10.00
qa_hours: 4.00
infra_hours: 2.00
total_hours: 24.00
author: "Carlos Alvarado"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
applicable_messages:
  - "MSG-MAS-SUC-073"
  - "MSG-MAS-MAR-001"
  - "MSG-MAS-MAR-002"
  - "MSG-MAS-ERR-073"
flow_reference: "FLUJO-MAS-ADM-PRE-MARGEN-PEP"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-073: Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-073` |
| **Título** | Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas CAPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-MARGEN-PEP` (`02_contexto/flujos/mas_despliegue/administrativo/margen_pep.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 4h QA, 2h Infra = 24h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Analista GETEC / Supervisor Financiero CAPEX |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Analista GETEC o Supervisor Financiero de Más Despliegue,  
**Quiero** consultar, filtrar por códigos PEP 1 o PEP 2 y auditar en una grilla interactiva las métricas financieras sincronizadas desde las transacciones WBS de SAP PS (Presupuesto, Real, Comprometido, Plan Restante, Disponible SAP, Saldo Proyectado, Margen de Maniobra y Categoría),  
**Para** supervisar en tiempo real la disponibilidad presupuestaria y capacidad de gasto de los proyectos de inversión CAPEX en Más Despliegue, detectando desbalances financieros y previniendo la derivación no programada de cotizaciones hacia quiebres presupuestales (`RN-MAS-010`, `RN-MAS-013`, `RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Denominación Oficial | Enunciado Lógico y Comportamiento Esperado | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El Margen PEP y las estructuras WBS rigen exclusivamente para proyectos de inversión de capital (CAPEX). Queda estrictamente prohibido aplicar o vincular márgenes PEP a cuentas operativas OPEX. | Negocio / Bloqueante |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Saldo Proyectado con Margen | El techo disponible de autorización para órdenes de compra en Más Despliegue se calcula dinámicamente como: $\text{Saldo Proyectado} = \text{Saldo Disponible SAP} + \text{Margen de Maniobra}$. Si el monto de una OC supera este techo resultante, la transacción se bloquea y se desvía a Quiebre CAPEX. | Financiero / Bloqueante |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | Las cotizaciones y atenciones de OC CAPEX contrastan el costo contra el saldo disponible proyectado del elemento PEP 1 antes de autorizar cualquier transición de estado. | Consistencia / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Toda consulta visualiza metadatos de auditoría y traza las peticiones con fecha, hora e identidad del usuario autenticado. | Auditoría / No Bloqueante |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | La consola exige token Bearer JWT con roles autorizados (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ADMINISTRADOR`) y el scope `mas_despliegue:presupuesto:margen_pep:read`. | Seguridad / Bloqueante |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-073`: *"Métricas presupuestales y saldos SAP consultados exitosamente. Se encontraron {total} registros."* (Feedback informativo).
* `MSG-MAS-MAR-001`: *"Su sesión ha caducado, actualizar la página."* (HTTP 401 Unauthorized).
* `MSG-MAS-MAR-002`: *"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."* (HTTP 403 Forbidden).
* `MSG-MAS-ERR-073`: *"No se encontraron registros de saldos SAP para los criterios de búsqueda especificados."* (Búsqueda vacía).

---

## 3. Criterios de Aceptación (Gherkin BDD Exhaustivos)

```gherkin
@HU-MAS-073 @smoke @happy_path
Escenario: Consulta general exitosa de métricas financieras y saldos SAP por PEP
  Dado que el usuario con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:margen_pep:read" está autenticado
  Cuando accede a la ruta de la consola de Margen PEP "/presupuesto/margen-pep"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblSaldosMargenPep" con los registros de saldos SAP y márgenes de maniobra
  Y muestra las columnas PEP, PRESUPUESTO, REAL, COMPROMETIDO, PLANRES, DISPONIBLE, DISP. PROYECTADO, MARGEN, TIPO y ACCIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-073" indicando el total de registros cargados

@HU-MAS-073 @happy_path @filtering
Escenario: Filtrado de saldos por código PEP 1 específico
  Dado que el usuario se encuentra en la consola de Margen PEP
  Cuando ingresa "P-2026-001" en "txtFiltroPep1" y presiona el botón "btnFiltrarMargenPep"
  Entonces el sistema realiza la búsqueda en el backend
  Y actualiza la grilla mostrando únicamente los registros cuyo código PEP 1 coincida con el criterio ingresado
  Y mantiene los valores calculados de Saldo Proyectado según la fórmula de la regla "RN-MAS-013"

@HU-MAS-073 @happy_path @null_values
Escenario: Manejo visual de elementos PEP sin datos sincronizados de SAP o sin margen
  Dado que existe un PEP 1 registrado en la base pero sin información sincronizada de SAP o sin margen de maniobra
  Cuando se renderiza la grilla "tblSaldosMargenPep"
  Entonces en la columna PRESUPUESTO se visualiza el texto alternativo "SIN PRESUPUESTO"
  Y en la columna DISPONIBLE PROYECTADO se visualiza "SIN SAP"
  Y en la columna MARGEN DE MANIOBRA se visualiza "SIN MARGEN ASIGNADO"
  Y en la columna TIPO se despliega un badge gris "SIN TIPO"

@HU-MAS-073 @negative @security
Escenario: Bloqueo de acceso por sesión caducada
  Dado que la sesión del usuario ha caducado
  Cuando intenta consultar la consola de Margen PEP
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige al usuario a la pantalla de login mostrando el mensaje oficial "MSG-MAS-MAR-001"

@HU-MAS-073 @negative @authorization
Escenario: Bloqueo de acceso por privilegios insuficientes
  Dado que un usuario autenticado no cuenta con el scope "mas_despliegue:presupuesto:margen_pep:read"
  Cuando intenta acceder a la ruta "/presupuesto/margen-pep"
  Entonces el sistema intercepta la petición respondiendo HTTP 403 Forbidden
  Y despliega el mensaje oficial de acceso denegado "MSG-MAS-MAR-002"

@HU-MAS-073 @alternative @empty
Escenario: Búsqueda sin coincidencias en el catálogo de saldos PEP
  Dado que el usuario ingresa un código PEP 1 inexistente en el filtro
  Cuando presiona "btnFiltrarMargenPep"
  Entonces la grilla se visualiza sin filas y muestra el mensaje informativo "MSG-MAS-ERR-073"
```

---

## 4. Arquitectura Target y Diseño Técnico de Alto Nivel

### 4.1 Componentes del Ecosistema
* **Frontend:** Single Page Application (SPA) Angular 18+ con componentes Standalone, Angular Material Data Table (`MatTableModule`), visualización de semáforos condicionales en saldos proyectados, y Signals para reactividad del estado de filtros.
* **Backend:** Microservicio `ms-obras-mas-despliegue` (Spring Boot 3.3.x, Java 21 LTS), arquitectura hexagonal con controladores REST, capa de servicio de dominio y persistencia JPA/Hibernate sobre PostgreSQL Aurora.
* **Base de Datos:** Entidades `presupuesto.pep1_margen`, `presupuesto.sap_fija` y `presupuesto.sap_detalle`, o vista consolidada `presupuesto.v_saldos_sap_pep1_margen`.

### 4.2 Contrato RESTful OpenAPI 3.0
* `GET /api/v1/mas-despliegue/presupuesto/margen-pep`:
  * **Query Params:** `pep1` (String, opcional), `pep2` (String, opcional), `tipo` (String, opcional), `page` (int, default 0), `size` (int, default 20), `sort` (String, default "pep1,asc").
  * **Headers:** `Authorization: Bearer <JWT>`
  * **Respuesta 200 OK:** PaginatedResponseDTO con array de objetos `SaldoMargenPepResponseDTO`.
  * **Cálculo Dinámico Backend:**
    $$\text{montoTemporal} = \text{disponibleSap} + \text{margenManiobra}$$
  * **Respuestas de Error:** 401 Unauthorized (`MSG-MAS-MAR-001`), 403 Forbidden (`MSG-MAS-MAR-002`).

---

## 5. Diagramas de Proceso y Secuencia (Mermaid Nativo)

### 5.1 Flujo Operativo de Consulta y Supervisión

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Verificación RBAC"]
        start_node(["🟢 Inicio: Acceso a Consola Margen PEP"]) --> check_auth{"❓ ¿Sesión Activa y Scope?"}
        check_auth -- "No" --> err_auth["🔴 Error MSG-MAS-MAR-001 / 002"]
        check_auth -- "Sí" --> load_console["📋 Consultar API: GET /margen-pep"]
    end

    subgraph S2 ["2. Carga y Procesamiento de Métricas"]
        load_console --> join_data["⚙️ Consolidar WBS SAP + Margen HubLean"]
        join_data --> calc_projected["🧮 Calcular: Saldo Proyectado = Disponible SAP + Margen"]
        calc_projected --> render_grid["📋 Renderizar tblSaldosMargenPep"]
        render_grid --> show_toast["ℹ️ Notificación MSG-MAS-SUC-073"]
    end

    subgraph S3 ["3. Interacción y Filtrado Operativo"]
        render_grid --> user_decision{"❓ ¿Acción Solicitada?"}
        user_decision -- "Filtrar por PEP1/PEP2" --> apply_filter["🔍 Aplicar Filtros y Reconsultar"]
        apply_filter --> load_console

        user_decision -- "Configurar Margen" --> to_hu_074["🔗 Derivar a HU-MAS-074 (addMargenPep)"]
        user_decision -- "Tipificar Margen" --> to_hu_075["🔗 Derivar a HU-MAS-075 (tipoMargenPep)"]
    end

    render_grid --> end_node(["🔴 Fin: Consulta Completada"])
```

### 5.2 Secuencia E2E: Consulta y Consolidación de Saldos SAP y Margen de Maniobra

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Consola Angular (SPA)
    participant Gateway as AWS API Gateway / Envoy
    participant MS as ms-obras-mas-despliegue
    participant DB as PostgreSQL Aurora (presupuesto)

    Operador->>UI: 1. Accede a /presupuesto/margen-pep
    UI->>Gateway: 2. GET /api/v1/mas-despliegue/presupuesto/margen-pep + Bearer JWT
    Gateway->>Gateway: 3. Valida token y scope "mas_despliegue:presupuesto:margen_pep:read"
    Gateway->>MS: 4. Enruta solicitud a controlador REST
    MS->>DB: 5. Consulta consolidada (pep1_margen LEFT JOIN sap_fija)
    DB-->>MS: 6. Retorna dataset de saldos WBS y márgenes
    MS->>MS: 7. Aplica RN-MAS-013: Saldo Proyectado = Disponible SAP + Margen
    MS-->>Gateway: 8. HTTP 200 OK + PaginatedResponseDTO
    Gateway-->>UI: 9. HTTP 200 OK
    UI->>UI: 10. Evalúa semáforo de disponibilidad y valores nulos
    UI->>Operador: 11. Renderiza grilla tblSaldosMargenPep y emite MSG-MAS-SUC-073
```

