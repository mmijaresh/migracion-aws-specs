---
id: "HU-MAS-079"
title: "Supervisión y Auditoría de Imputación de Obras (Itemplan) a Grafos SAP"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-SPG"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/subproyecto_pep_grafo.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-078"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-017"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mspg"
  permission_db_id: 319
  endpoint: "/mspg"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Grid Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads)"
status: Validado_Funcional
priority: "Low"
estimate_story_points: 6.00
effort_hours:
  backend: 8.00
  frontend: 2.00
  qa: 4.00
  total: 20.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-079: Supervisión y Auditoría de Imputación de Obras (Itemplan) a Grafos SAP

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la bandeja de supervisión y auditoría para la asignación e imputación individual de obras físicas (**Itemplan**) a números de **Grafo de Operación SAP PS** (módulo legacy `mspg`). Esta capacidad permite al personal de Despliegue y Finanzas auditar la trazabilidad contable de cada obra móvil antes de la transmisión de adendas de edición, certificaciones o tramas de liquidación hacia SAP ERP, asegurando que los costos devengados se carguen en la posición WBS exacta.

```mermaid
flowchart LR
    subgraph S1 ["1. Navegación y Filtros"]
        A["Acceso a /mspg<br>tabItemplanGrafo"] --> B["Filtros por Itemplan,<br>PEP 2 o Grafo"]
    end
    subgraph S2 ["2. Backend Query"]
        B --> C["GET /itemplan-grafo<br>Consulta indexada Aurora"]
    end
    subgraph S3 ["3. Grilla Tabular"]
        C --> D["tblItemplanGrafo<br>NRO | ITEMPLAN | SUBPROYECTO | PEP 2 | GRAFO | ESTADO"]
    end
    subgraph S4 ["4. Auditoría y Cierre"]
        D --> E["Auditoría previa a Liquidación<br>Notificación MSG-MAS-SUC-079"]
    end
```

---

## 2. Definición del Requerimiento Funcional

- **Como:** Gestor Integratel (Despliegue) / Analista GETEC (Finanzas).
- **Quiero:** Consultar, filtrar por Itemplan, PEP 2 o Grafo, y auditar en una grilla dedicada el mapeo individual de obras físicas asignadas a grafos de red en SAP PS.
- **Para:** Verificar la trazabilidad de imputación contable de cada Itemplan antes de la transmisión de tramas de liquidación, adendas o certificaciones a SAP ERP, garantizando que los consumos reales se carguen exactamente en el grafo de obra asignado.

---

## 3. Matriz de Trazabilidad de Reglas de Negocio

| Código Regla | Nombre de Regla | Impacto Operativo y Comportamiento del Sistema |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El mapeo de obras a grafos aplica con exclusividad a proyectos de inversión de capital (CAPEX) de despliegue móvil. |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Consistencia WBS | Cada Itemplan hereda y mantiene la estructura de grafo del subproyecto y bolsa a la que pertenece dentro de la jerarquía financiera. |
| `RN-MAS-017` | Inicialización de Correlativo Base PEP 2 (001) | La posición PEP 2 asociada al Itemplan debe mantener la nomenclatura WBS normalizada de 3 dígitos correlativos finales. |
| `RN-GLO-001` | Auditoría Inmutable | Toda consulta de supervisión de imputaciones queda registrada en la auditoría del sistema con usuario, IP y timestamp. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:itemplan_grafo:read`. |

---

## 4. Criterios de Aceptación BDD (Gherkin Nuclear)

```gherkin
@HU-MAS-079 @smoke @happy_path
Escenario: Consulta general exitosa de la asignación de Itemplans a Grafos SAP
  Dado que el operador con rol "ROLE_GESTOR_INTEGRATEL" y scope "mas_despliegue:presupuesto:itemplan_grafo:read" está autenticado
  Cuando accede a la pestaña "Itemplan y Grafos" en la consola de matriz relacional
  Entonces el sistema valida los privilegios de acceso
  Y despliega la grilla "tblItemplanGrafo" con el mapeo de obras
  Y muestra las columnas NRO, ITEMPLAN, SUBPROYECTO, PEP 2, GRAFO SAP y ESTADO OBRA
  Y emite la notificación oficial "MSG-MAS-SUC-079" con el recuento total de registros

@HU-MAS-079 @happy_path @filtering
Escenario: Filtrado de asignación por código de Itemplan específico
  Dado que el operador se encuentra en la grilla de Itemplans y Grafos
  Cuando ingresa el código "26-3510900001" en "txtFiltroItemplan" y presiona "btnFiltrarItemplanGrafo"
  Entonces el sistema consulta al backend Genesis con dicho parámetro
  Y actualiza la grilla mostrando únicamente el registro de la obra "26-3510900001" con su PEP 2 y Grafo asociado

@HU-MAS-079 @negative @security
Escenario: Bloqueo de acceso por sesión caducada
  Dado que la sesión del usuario ha caducado
  Cuando intenta consultar la grilla de Itemplans y Grafos
  Entonces el sistema responde con código HTTP 401 Unauthorized
  Y redirige a la pantalla de login mostrando el mensaje oficial "MSG-MAS-SPG-001"

@HU-MAS-079 @alternative @empty
Escenario: Búsqueda sin coincidencias en el mapeo de obras
  Dado que el usuario ingresa un Itemplan inexistente en el filtro
  Cuando presiona "btnFiltrarItemplanGrafo"
  Entonces la grilla se visualiza vacía y muestra el mensaje informativo "MSG-MAS-ERR-079"
```

---

## 5. Diseño y Consideraciones Técnicas Principales

- **Endpoint To-Be:** `GET /api/v1/mas-despliegue/presupuesto/itemplan-grafo?itemplan={itemplan}&pep2={pep2}&grafo={grafo}&page=0&size=20`.
- **Stack:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads), Angular 18+ (Standalone Components, Signals y `MatTable`).
- **Persistencia:** Amazon Aurora PostgreSQL 16 con consulta optimizada que vincula `presupuesto.itemplan_pep2_grafo` con las tablas de obras y subproyectos móviles.
- **Seguridad:** OAuth2 Bearer JWT con validación del scope `mas_despliegue:presupuesto:itemplan_grafo:read`.
- **Observabilidad:** Métrica Micrometer `presupuesto_itemplan_grafo_query_duration` y logging estructurado JSON con correlación `traceId`.

