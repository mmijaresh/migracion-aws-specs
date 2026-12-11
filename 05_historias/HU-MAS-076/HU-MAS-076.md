---
id: "HU-MAS-076"
code: "HU-MAS-076"
title: "Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS"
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
  - "MSG-MAS-SUC-076"
  - "MSG-MAS-POR-001"
  - "MSG-MAS-POR-002"
  - "MSG-MAS-ERR-076"
flow_reference: "FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
created_at: "2026-11-11"
---

# HU-MAS-076: Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS

## 1. Resumen Ejecutivo y Metadatos de la Historia

| Parámetro | Valor Oficial |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-076` |
| **Título** | Consola de Consulta y Monitoreo de Elementos PEP 1 Origen SAP WBS |
| **Dominio / Bounded Context** | Más Despliegue (`mas_despliegue`) / Presupuesto y Finanzas CAPEX (`presupuesto`) |
| **Microservicio Asignado** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Épica Padre** | `HL-134` - Mantenimiento de Presupuestos y Enlaces Operativos OPEX |
| **Flujo de Proceso Vinculado** | `FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES` (`02_contexto/flujos/mas_despliegue/administrativo/pep_disponibles.md`) |
| **Complejidad / Estimación** | Media / 8.00 Story Points (10h Dev, 4h QA, 2h Infra = 24h Totales) |
| **Estado** | `Generated` |
| **Actores de Negocio** | Gestor Integratel (Despliegue) / Analista GETEC (Finanzas) |

### Declaración de la Historia (Perspectiva Product Owner)
**Como** Gestor de Integratel o Analista GETEC de Más Despliegue,  
**Quiero** consultar en una grilla interactiva el inventario completo de elementos PEP 1 originados en el módulo Project System (PS) de SAP WBS, auditando su origen presupuestal, montos iniciales, montos temporales y estado de situación operativa,  
**Para** verificar con total transparencia técnica y financiera la existencia y disponibilidad de fondos de inversión CAPEX en Más Despliegue antes de proceder a su parametrización en bolsas presupuestales o vinculación a proyectos de obra (`RN-MAS-010`, `RN-MAS-013`, `RN-MAS-022`).

---

## 2. Reglas de Negocio Oficiales (SSOT)

| Código Regla | Denominación Oficial | Enunciado Lógico y Comportamiento Esperado | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Los elementos PEP 1 visualizados representan estructuras WBS de capitalización CAPEX. Quedan estrictamente excluidos de imputaciones operativas corrientes OPEX. | Negocio / Bloqueante |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Un elemento PEP 1 solo es susceptible de ser asignado a una Bolsa PEP si su estado de situación contable en SAP es `LIBERADO` y su Monto Temporal es estrictamente mayor a cero ($> 0$). | Financiero / Bloqueante |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal en Tiempo Real | El inventario de PEPs refleja la disponibilidad contable sincronizada desde SAP ERP para el direccionamiento y autorización de compras. | Consistencia / Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo acceso y consulta al inventario WBS queda registrado con identificación de usuario y estampa de tiempo en la bitácora de auditoría. | Auditoría / No Bloqueante |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados (`ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`) con el scope `mas_despliegue:presupuesto:pep_origen:read`. | Seguridad / Bloqueante |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-076`: *"Inventario de PEPs origen SAP consultado exitosamente. Se encontraron {total} registros."* (Toast informativo).
* `MSG-MAS-POR-001`: *"Su sesión ha expirado, ingrese nuevamente."* (HTTP 401 Unauthorized).
* `MSG-MAS-POR-002`: *"Error al consultar los PEPs disponibles en el sistema."* (HTTP 500 Internal Error).
* `MSG-MAS-ERR-076`: *"No se encontraron elementos PEP origen para los criterios especificados."* (Búsqueda vacía).

---

## 3. Criterios de Aceptación (Gherkin BDD Exhaustivos)

```gherkin
@HU-MAS-076 @smoke @happy_path
Escenario: Consulta general exitosa del inventario de PEPs origen SAP
  Dado que el usuario con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:pep_origen:read" está autenticado
  Cuando accede a la ruta de la consola "/presupuesto/pep-disponibles"
  Entonces el sistema valida satisfactoriamente sus privilegios de acceso
  Y despliega la grilla "tblPepsOrigen" con el inventario de elementos PEP disponibles
  Y muestra las columnas NRO, ORIGEN, PEP 1, MONTO INICIAL, MONTO TEMPORAL y SITUACIÓN
  Y emite la notificación oficial "MSG-MAS-SUC-076" con el total de registros recuperados

@HU-MAS-076 @happy_path @filtering
Escenario: Filtrado de elementos PEP por situación operativa liberada
  Dado que el usuario se encuentra en la consola de PEPs disponibles
  Cuando selecciona la opción "LIBERADO" en "cboFiltroSituacionPep" y presiona "btnFiltrarPepOrigen"
  Entonces el sistema consulta al backend con dicho parámetro
  Y actualiza la grilla mostrando únicamente los elementos PEP cuyo estado de situación sea LIBERADO
  Y resalta en color verde el badge de situación correspondiente

@HU-MAS-076 @negative @security
Escenario: Bloqueo de acceso a usuario con sesión expirada
  Dado que la sesión del usuario ha caducado
  Cuando intenta consultar la consola de PEPs disponibles
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige a la pantalla de login mostrando el mensaje oficial "MSG-MAS-POR-001"

@HU-MAS-076 @negative @error_backend
Escenario: Gestión de falla en servicio de sincronización WBS
  Dado que ocurre una indisponibilidad temporal en la base de datos o servicio SAP
  Cuando el usuario intenta consultar los PEPs disponibles
  Entonces el sistema intercepta la excepción respondiendo HTTP 500 Internal Server Error
  Y despliega la alerta oficial en pantalla "MSG-MAS-POR-002"

@HU-MAS-076 @alternative @empty
Escenario: Búsqueda sin registros coincidentes en el inventario PEP
  Dado que el usuario selecciona una combinación de filtros sin elementos registrados
  Cuando presiona "btnFiltrarPepOrigen"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-076"
```

---

## 4. Arquitectura Target y Diseño Técnico de Alto Nivel

### 4.1 Componentes del Ecosistema
* **Frontend:** Single Page Application (SPA) Angular 18+ con componentes Standalone, Angular Material Data Table (`MatTableModule`), selectores de filtro `MatSelectModule`, y Signals para reactividad del estado de filtros.
* **Backend:** Microservicio `ms-obras-mas-despliegue` (Spring Boot 3.3.x, Java 21 LTS), arquitectura hexagonal con controlador REST `@GetMapping("/pep-origen")`, capa de servicio y persistencia JPA sobre `presupuesto.sap_detalle`.
* **Base de Datos:** PostgreSQL Aurora Serverless v2 con tabla `presupuesto.sap_detalle`.

### 4.2 Contrato RESTful OpenAPI 3.0
* `GET /api/v1/mas-despliegue/presupuesto/pep-origen`:
  * **Query Params:** `origen` (String, opcional), `situacion` (String, opcional), `pep1` (String, opcional), `page` (int, default 0), `size` (int, default 20), `sort` (String, default "pep1,asc").
  * **Headers:** `Authorization: Bearer <JWT>`
  * **Respuesta 200 OK:** PaginatedResponseDTO con array de objetos `PepOrigenResponseDTO`.
  * **Respuestas de Error:** 401 Unauthorized (`MSG-MAS-POR-001`), 403 Forbidden, 500 Internal Server Error (`MSG-MAS-POR-002`).

---

## 5. Diagramas de Proceso y Secuencia (Mermaid Nativo)

### 5.1 Flujo Operativo de Consulta y Monitoreo de PEPs SAP

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Verificación RBAC"]
        start_node(["🟢 Inicio: Acceso a PEPs Disponibles"]) --> check_auth{"❓ ¿Sesión Activa y Scope?"}
        check_auth -- "No" --> err_auth["🔴 Error MSG-MAS-POR-001"]
        check_auth -- "Sí" --> load_console["📋 Consultar API: GET /pep-origen"]
    end

    subgraph S2 ["2. Carga y Filtros de Inventario"]
        load_console --> query_sap["⚙️ Recuperar Registros de sap_detalle"]
        query_sap --> render_grid["📋 Renderizar tblPepsOrigen"]
        render_grid --> show_toast["ℹ️ Notificación MSG-MAS-SUC-076"]
        
        render_grid --> user_filter{"❓ ¿Filtro por Origen / Situación?"}
        user_filter -- "Sí" --> apply_filter["🔍 Seleccionar Criterios y Filtrar"]
        apply_filter --> load_console
    end

    subgraph S3 ["3. Derivaciones Operativas"]
        render_grid --> next_actions{"❓ ¿Acción Posterior?"}
        next_actions -- "Búsqueda Reactiva" --> to_hu_077["🔗 Derivar a HU-MAS-077 (ajaxBusqueda)"]
        next_actions -- "Asignar a Bolsa PEP" --> to_hu_050["🔗 Derivar a HU-MAS-050 (Bolsa PEP)"]
    end

    render_grid --> end_node(["🔴 Fin: Inventario Consultado"])
```

### 5.2 Secuencia E2E: Consulta de Inventario de PEPs Origen SAP

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor Integratel / Finanzas
    participant UI as Consola Angular (SPA)
    participant Gateway as AWS API Gateway / Envoy
    participant MS as ms-obras-mas-despliegue
    participant DB as PostgreSQL Aurora (presupuesto)

    Operador->>UI: 1. Accede a /presupuesto/pep-disponibles
    UI->>Gateway: 2. GET /api/v1/mas-despliegue/presupuesto/pep-origen + Bearer JWT
    Gateway->>Gateway: 3. Valida token y scope "mas_despliegue:presupuesto:pep_origen:read"
    Gateway->>MS: 4. Enruta petición al controlador REST
    MS->>DB: 5. SELECT origen, pep1, monto_inicial, monto_temporal, situacion FROM presupuesto.sap_detalle
    DB-->>MS: 6. Dataset paginado de elementos PEP origen
    MS-->>Gateway: 7. HTTP 200 OK + PaginatedResponseDTO
    Gateway-->>UI: 8. HTTP 200 OK
    UI->>UI: 9. Formatea moneda y evalúa semáforos de situación
    UI->>Operador: 10. Despliega grilla tblPepsOrigen y emite MSG-MAS-SUC-076
```

