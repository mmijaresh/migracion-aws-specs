---
id: "HU-MAS-080"
title: "Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PROV"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMantLineaOpexProveedor"
  permission_db_id: 344
  endpoint: "/getMantLineaOpexProveedor"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Filter Form)"
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads)"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 8.00
effort_hours:
  backend: 10.00
  frontend: 2.00
  qa: 4.00
  total: 24.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-080: Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización y gobierno de la consola centralizada para la consulta, filtrado multicriterio y monitoreo de la matriz de asignación de **Líneas de Gasto Operativo (OPEX) por Empresa Colaboradora** (módulo legacy `getMantLineaOpexProveedor`). Esta solución permite al personal de Finanzas (GETEC) y Despliegue (Integratel) custodiar la cuádrupla presupuestaria (**Promotor - Línea Origen - Proveedor - Línea Proveedor**) que respalda la emisión de solicitudes de compra y contratos de servicio en Más Despliegue.

```mermaid
flowchart LR
    subgraph S1 ["1. Navegación y Filtros"]
        A["Acceso a /presupuesto/linea-opex-proveedor"] --> B["Filtros: Línea Prov, Promotor, Contrata, Estado"]
    end
    subgraph S2 ["2. Backend Query"]
        B --> C["GET /linea-opex-proveedor<br>Consulta indexada Aurora"]
    end
    subgraph S3 ["3. Grilla Tabular"]
        C --> D["tblLineaOpexProv<br>NRO | PROMOTOR | ORIGEN | PROVEEDOR | LINEA PROV | ESTADO | ACCIONES"]
    end
    subgraph S4 ["4. Acciones y Enlaces"]
        D --> E["Registrar Nuevo (HU-MAS-081)"]
        D --> F["Editar/Suspender (HU-MAS-082)"]
        D --> G["Carga Masiva (HU-MAS-083)"]
    end
```

---

## 2. Definición del Requerimiento Funcional

- **Como:** Analista GETEC (Finanzas) / Gestor Integratel (Despliegue).
- **Quiero:** Consultar en una grilla tabular interactiva la matriz consolidada de asignaciones presupuestarias operativas (OPEX) por Empresa Colaboradora, aplicando filtros por texto o criterios combinados, con visibilidad del estado de activación y accesos a la edición y carga masiva.
- **Para:** Monitorear y custodiar con total transparencia la distribución de techos presupuestales OPEX autorizados para cada contratista en Más Despliegue, asegurando que las contrataciones y órdenes de compra cuenten con respaldo contractual vigente.

---

## 3. Matriz de Trazabilidad de Reglas de Negocio

| Código Regla | Nombre de Regla | Impacto Operativo y Comportamiento del Sistema |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La consola gobierna exclusivamente líneas de gasto operativo (**OPEX**); no admite imputaciones de proyectos CAPEX ni estructuras WBS de capital. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | La consulta refleja el estado formal de las contratas homologadas y sus líneas autorizadas para emitir solicitudes de compra OPEX. |
| `RN-GLO-001` | Auditoría Inmutable | Los registros consultados exponen su fecha de registro y usuario creador desde la entidad de persistencia. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex_proveedor:read`. |

---

## 4. Criterios de Aceptación BDD (Gherkin Nuclear)

```gherkin
@HU-MAS-080 @smoke @happy_path
Escenario: Consulta general exitosa de asignaciones de Líneas OPEX por Proveedor
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex_proveedor:read" está autenticado
  Cuando accede a la ruta "/presupuesto/linea-opex-proveedor"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblLineaOpexProv" con las asignaciones vigentes
  Y muestra las columnas NRO, PROMOTOR, LINEA OPEX ORIGEN, PROVEEDOR, LINEA OPEX PROV., ESTADO y ACCIÓN

@HU-MAS-080 @happy_path @filter
Escenario: Filtrado dinámico por texto de Línea OPEX Proveedor
  Dado que la grilla "tblLineaOpexProv" contiene múltiples asignaciones registradas
  Cuando el operador ingresa "FIBRA" en el campo "txtFiltroLineaProv"
  Y presiona el botón "btnFiltrarLineaOpexProv"
  Entonces el sistema ejecuta la consulta filtrada en base de datos
  Y actualiza la grilla mostrando únicamente los registros cuya línea opex proveedor contenga "FIBRA"
  Y mantiene los valores de paginación sincronizados

@HU-MAS-080 @happy_path @clear_filters
Escenario: Limpieza de filtros y restauración de catálogo completo
  Dado que la grilla se encuentra filtrada con resultados parciales
  Cuando el operador presiona el botón "btnLimpiarFiltros"
  Entonces el sistema restablece todos los campos de búsqueda a su estado inicial
  Y consulta nuevamente el catálogo maestro sin restricciones
  Y despliega la totalidad de registros disponibles

@HU-MAS-080 @negative @empty_results
Escenario: Búsqueda sin coincidencias en catálogo
  Dado que el operador ingresa un criterio inexistente "ZZZ9999" en "txtFiltroLineaProv"
  Cuando presiona el botón "btnFiltrarLineaOpexProv"
  Entonces la grilla muestra un estado vacío con el mensaje "MSG-MAS-ERR-080"
  Y el indicador de registros totales refleja "0 resultados encontrados"
```

---

## 5. Diseño y Consideraciones Técnicas Principales

- **Endpoints To-Be:**
  - `GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor`: Listado paginado con filtros dinámicos (`lineaProv`, `idPromotor`, `idProveedor`, `estado`, `page`, `size`, `sort`).
  - `GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/catalogos`: Carga de catálogos maestros para combos.
- **Stack:** Spring Boot 3.3.x (Java 21 LTS con Virtual Threads), Angular 18+ (Standalone Components, Signals y `MatTable`).
- **Persistencia:** Amazon Aurora PostgreSQL 16 sobre la tabla `presupuesto.lineaopex_proveedor` con JOINs indexados a `promotor`, `lineaopex_origen` y `empresa_colaboradora`.
- **Seguridad:** OAuth2 Bearer JWT con scope `mas_despliegue:presupuesto:linea_opex_proveedor:read`.
- **Observabilidad:** Métricas Micrometer `presupuesto_linea_opex_prov_query_duration` y logging estructurado JSON con correlación `traceId`.

