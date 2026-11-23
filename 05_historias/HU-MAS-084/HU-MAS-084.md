---
id: "HU-MAS-084"
title: "Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto)"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-DESP-HUB"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/presupuesto_mas_despliegue.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-MAS-017"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "Presupuesto + Despliegues"
  permission_db_id: 319
  endpoint: "/cf_presupuesto/C_presupuesto_despliegues_hub"
target_architecture:
  frontend: "Angular 18+ (Standalone Dashboard Cards / Reactive Navigation Hub / Dynamic RBAC Directives)"
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads)"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 6.00
effort_hours:
  frontend: 6.00
  qa: 2.00
  backend: 4.00
  total: 18.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-084: Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto)

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización del **Hub y Enrutador Centralizado de Navegación para Presupuesto + Despliegues** (módulo legacy `Presupuesto + Despliegues`, acción `/cf_presupuesto/C_presupuesto_despliegues_hub`, permiso DB padre 319). Mediante una consola interactiva en cuadrícula responsiva (Bento-Grid), organiza y segrega formalmente los 3 pilares financieros de Más Despliegue: **Pilar A (Estructura Financiera CAPEX - Inversión SAP PS)**, **Pilar B (Arquitectura Presupuestal OPEX - Gasto Operativo)** y **Pilar C (ID Producto y Cuentas Contables)**. Cada tarjeta de submódulo incorpora métricas ejecutivas, búsqueda rápida reactiva y control granular de acceso mediante directivas estructurales RBAC (`*hasPermission`).

```mermaid
flowchart TD
    subgraph Hub ["Consola Hub: Presupuesto + Despliegues (HU-MAS-084)"]
        A["Acceso /presupuesto/hub<br>Scope mas_despliegue:presupuesto:hub:read"] --> B["Carga Métricas y Opciones<br>GET /hub/opciones"]
        B --> C["Búsqueda Rápida Reactiva<br>txtBusquedaRapidaHub"]
    end

    subgraph PilarA ["Pilar A: Estructura Financiera CAPEX (SAP PS)"]
        C --> A1["1. Bolsas PEP<br>(HU-MAS-049..052)"]
        C --> A2["2. Margen PEP<br>(HU-MAS-073..075)"]
        C --> A3["3. PEP Disponibles<br>(HU-MAS-076..077)"]
        C --> A4["4. Subproyecto-PEP-Grafo<br>(HU-MAS-078..079)"]
    end

    subgraph PilarB ["Pilar B: Arquitectura Presupuestal OPEX"]
        C --> B1["5. Línea Base<br>(HU-MAS-069..070)"]
        C --> B2["6. Combinatoria<br>(HU-MAS-058..060)"]
        C --> B3["7. Línea por Fase<br>(HU-MAS-065..068)"]
        C --> B4["8. Conf. Subproyecto<br>(HU-MAS-061..064)"]
        C --> B5["9. Línea Proveedor<br>(HU-MAS-080..083)"]
    end

    subgraph PilarC ["Pilar C: ID Producto"]
        C --> C1["10. Mantenimiento ID Producto<br>(HU-MAS-071..072)"]
    end
```

---

## 2. Especificación Funcional de Alto Nivel y Alcance

* **Como:** Analista GETEC (Finanzas) / Supervisor de Finanzas / Gestor Integratel.
* **Quiero:** Acceder a una consola centralizada protegida por el permiso padre DB 319 que organice visualmente los 3 pilares financieros (CAPEX, OPEX e ID Producto), presentando tarjetas interactivas de despacho con indicadores analíticos y habilitación contextual según los privilegios RBAC específicos de cada submódulo.
* **Para:** Disponer de un punto de entrada seguro, intuitivo y normado que centralice el gobierno de techos de inversión, gasto corriente y cuentas contables en Más Despliegue, evitando la dispersión de rutas y garantizando la coherencia operativa entre SAP ERP y las bandejas de compra.

### Matriz de Controles y Acciones UI (Estándar Canónico)

| Identificador Control | Tipo de Control UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento Reactivo y Validación (Angular 18+) |
|---|---|:---:|---|---|
| `pnlHubPresupuesto` | Panel Contenedor Principal | Sí | Organiza el layout general en cuadrícula responsiva. | Vista tipo portal distribuida en 3 pilares financieros. |
| `lblTituloHub` | Etiqueta de Encabezado | Sí | Título institucional de la consola. | Tipografía destacada con migas de pan jerárquicas. |
| `txtBusquedaRapidaHub` | Cuadro de Búsqueda Reactivo | No | Filtra en tiempo real las tarjetas de los submódulos. Dispara `input`. | Filtrado en memoria de cliente por títulos y palabras clave. |
| `pnlResumenMetricasPresupuesto` | Panel de Métricas / KPI | No | Despliega contadores ejecutivos de alto nivel. | Tarjetas superiores: Bolsas activas, Líneas OPEX, IDs Producto. |
| `pnlPilarCapex` | Tarjeta Contenedora Pilar A | Sí | Agrupa los 4 submódulos de inversión CAPEX. | Borde temático azul; tarjetas con enlace a bolsas, márgenes y PEPs. |
| `btnNavBolsaPep` | Botón / Card Interactivo | Sí | Enruta a Gestión de Bolsas PEP (`/presupuesto/bolsa-pep`). | Protegido con `*hasPermission="'mas_despliegue:presupuesto:bolsa_pep:read'"`. |
| `btnNavMargenPep` | Botón / Card Interactivo | Sí | Enruta a Margen PEP (`/presupuesto/margen-pep`). | Protegido con `*hasPermission="'mas_despliegue:presupuesto:margen_pep:read'"`. |
| `btnNavPepDisponibles` | Botón / Card Interactivo | Sí | Enruta a PEP Disponibles WBS (`/presupuesto/pep-disponibles`). | Protegido con `*hasPermission="'mas_despliegue:presupuesto:pep_disponibles:read'"`. |
| `btnNavSubproyectoPepGrafo`| Botón / Card Interactivo | Sí | Enruta a Matriz Subproyecto-PEP-Grafo (`/presupuesto/subproyecto-pep-grafo`).| Protegido con `*hasPermission="'mas_despliegue:presupuesto:pep_grafo:read'"`. |
| `pnlPilarOpex` | Tarjeta Contenedora Pilar B | Sí | Agrupa los 5 submódulos de gasto operativo OPEX. | Borde temático verde; tarjetas con enlace a líneas base, combinatorias y proveedor. |
| `btnNavLineaOpexBase` | Botón / Card Interactivo | Sí | Enruta a Mant. Línea OPEX Base (`/presupuesto/linea-opex`). | Protegido con `*hasPermission="'mas_despliegue:presupuesto:linea_opex:read'"`. |
| `btnNavCombinatoriaOpex` | Botón / Card Interactivo | Sí | Enruta a Combinatoria OPEX (`/presupuesto/linea-opex-combinatoria`). | Protegido con `*hasPermission="'mas_despliegue:presupuesto:combinatoria:read'"`. |
| `btnNavLineaOpexFase` | Botón / Card Interactivo | Sí | Enruta a Línea por Fase (`/presupuesto/linea-opex-fase`). | Protegido con `*hasPermission="'mas_despliegue:presupuesto:linea_opex_fase:read'"`. |
| `btnNavLineaOpexSubproyecto`| Botón / Card Interactivo | Sí | Enruta a Conf. Subproyecto (`/presupuesto/linea-opex-fase-subproyecto`).| Protegido con `*hasPermission="'mas_despliegue:presupuesto:conf_subproyecto:read'"`. |
| `btnNavLineaOpexProveedor` | Botón / Card Interactivo | Sí | Enruta a Línea OPEX Proveedor (`/presupuesto/linea-opex-proveedor`).| Protegido con `*hasPermission="'mas_despliegue:presupuesto:linea_opex_proveedor:read'"`. |
| `pnlPilarIdProducto` | Tarjeta Contenedora Pilar C | Sí | Agrupa la parametrización de cuentas e IDs. | Borde temático púrpura; enlace a catálogo de ID Producto. |
| `btnNavMantIdProducto` | Botón / Card Interactivo | Sí | Enruta a Mant. ID Producto (`/presupuesto/mant-id-producto`). | Protegido con `*hasPermission="'mas_despliegue:presupuesto:id_producto:read'"`. |
| `tstNotificacionHub` | Notificación Toast | No | Mensaje informativo o de restricción de acceso. | Toast temporal en esquina superior derecha. |

---

## 3. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-MAS-084 @smoke @happy_path
Escenario: Acceso general exitoso a la Consola Hub de Presupuesto + Despliegues
  Dado que el analista de GETEC con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:hub:read" está autenticado
  Cuando accede a la ruta "/presupuesto/hub"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la consola "pnlHubPresupuesto" mostrando los 3 pilares financieros
  Y presenta las tarjetas de acceso correspondientes al Pilar A (CAPEX), Pilar B (OPEX) y Pilar C (ID Producto)

@HU-MAS-084 @happy_path @navigation
Escenario: Despacho operativo y navegación hacia un submódulo específico
  Dado que el usuario visualiza las tarjetas del Pilar B en la consola Hub
  Cuando hace clic sobre el botón "btnNavLineaOpexProveedor"
  Entonces el sistema verifica la posesión del scope específico "mas_despliegue:presupuesto:linea_opex_proveedor:read"
  Y navega de forma fluida hacia la ruta "/presupuesto/linea-opex-proveedor"
  Y actualiza las migas de pan reflejando el nuevo contexto operativo

@HU-MAS-084 @happy_path @quick_search
Escenario: Búsqueda rápida reactiva de submódulos en el Hub
  Dado que la consola Hub muestra la totalidad de las 10 tarjetas presupuestales
  Cuando el usuario ingresa el texto "Margen" en "txtBusquedaRapidaHub"
  Entonces la cuadrícula filtra instantáneamente los elementos
  Y mantiene visible únicamente la tarjeta "btnNavMargenPep"
  Y oculta las tarjetas que no contengan dicho criterio

@HU-MAS-084 @negative @quick_search_no_results
Escenario: Búsqueda reactiva sin coincidencias en tarjetas
  Dado que el operador ingresa un término inexistente "CuentasPorPagar" en "txtBusquedaRapidaHub"
  Cuando se evalúa el filtro reactivo
  Entonces todas las tarjetas se ocultan temporalmente
  Y se despliega el mensaje de aviso "MSG-MAS-ERR-084"

@HU-MAS-084 @negative @security @parent_rbac
Escenario: Bloqueo de acceso general por carencia del permiso padre DB 319
  Dado que un usuario autenticado carece del scope "mas_despliegue:presupuesto:hub:read"
  Cuando intenta navegar directamente hacia la URL "/presupuesto/hub"
  Entonces el sistema bloquea el enrutamiento con código HTTP 403 Forbidden
  Y despliega la alerta "MSG-MAS-PRE-002"
  Y redirige la sesión hacia la página de inicio
```

---

## 4. Arquitectura de Integración y Servicios To-Be

* **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084).
* **Contratos REST:**
  * `GET /api/v1/mas-despliegue/presupuesto/hub/opciones`: Retorna los pilares, tarjetas de navegación, scopes requeridos y estado de habilitación para el usuario autenticado.
  * `GET /api/v1/mas-despliegue/presupuesto/hub/metricas`: Retorna contadores analíticos ejecutivos (bolsas activas, líneas OPEX, IDs producto).
* **Seguridad y Autorización:**
  * Scope Padre: `mas_despliegue:presupuesto:hub:read` (Permiso DB 319).
  * Directivas estructurales Angular: `*hasPermission` con scopes hijos específicos.
  * Roles RBAC: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Persistencia y Entidad BD:** Vistas y consultas agregadas optimizadas en esquemas `presupuesto` y `maestro` en Aurora PostgreSQL.

---

## 5. Matriz de Trazabilidad y Dependencias

| Código Requerimiento | Descripción | Tipo | Estado | Dependencia |
|---|---|:---:|:---:|---|
| `HU-MAS-084` | Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues | Actual | **Generated** | Enrutador raíz y punto de entrada al módulo financiero. |
| `HU-MAS-049`..`052` | Gestión y Custodia de Bolsas PEP (Pilar A) | Submódulo | Formalizada | Enlazado desde `btnNavBolsaPep`. |
| `HU-MAS-073`..`075` | Margen PEP y Monitoreo SAP (Pilar A) | Submódulo | Formalizada | Enlazado desde `btnNavMargenPep`. |
| `HU-MAS-076`..`077` | PEP Disponibles SAP WBS (Pilar A) | Submódulo | Formalizada | Enlazado desde `btnNavPepDisponibles`. |
| `HU-MAS-078`..`079` | Matriz Subproyecto, PEP y Grafo (Pilar A) | Submódulo | Formalizada | Enlazado desde `btnNavSubproyectoPepGrafo`. |
| `HU-MAS-069`..`070` | Mantenimiento Línea OPEX Base (Pilar B) | Submódulo | Formalizada | Enlazado desde `btnNavLineaOpexBase`. |
| `HU-MAS-058`..`060` | Combinatoria Contable OPEX (Pilar B) | Submódulo | Formalizada | Enlazado desde `btnNavCombinatoriaOpex`. |
| `HU-MAS-065`..`068` | Línea por Fase y Transferencias (Pilar B) | Submódulo | Formalizada | Enlazado desde `btnNavLineaOpexFase`. |
| `HU-MAS-061`..`064` | Conf. Línea OPEX SubProyecto (Pilar B) | Submódulo | Formalizada | Enlazado desde `btnNavLineaOpexSubproyecto`. |
| `HU-MAS-080`..`083` | Línea OPEX por Proveedor (Pilar B) | Submódulo | Formalizada | Enlazado desde `btnNavLineaOpexProveedor`. |
| `HU-MAS-071`..`072` | Mantenimiento ID Producto (Pilar C) | Submódulo | Formalizada | Enlazado desde `btnNavMantIdProducto`. |

