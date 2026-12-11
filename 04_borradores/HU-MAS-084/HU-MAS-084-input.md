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
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-084`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-DESP-HUB`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-084` (✅ Entregado)
* **Título de la Historia:** Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Supervisor de Finanzas / Gestor Integratel / Gestor Móvil Telefónica (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a una consola centralizada protegida por el permiso padre DB 319 que organice visualmente los 3 pilares financieros (Pilar A: Estructura Financiera CAPEX, Pilar B: Arquitectura Presupuestal OPEX, Pilar C: ID Producto y Cuentas), presentando tarjetas interactivas de despacho con indicadores analíticos y habilitación contextual según los privilegios RBAC específicos de cada submódulo (✅ Entregado)
* **Valor / Beneficio (Para):** Disponer de un punto de entrada seguro, intuitivo y normado que centralice el gobierno de techos de inversión, gasto corriente y cuentas contables en Más Despliegue, evitando la dispersión de rutas y garantizando la coherencia operativa entre SAP ERP y las bandejas de compra (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Lectura y Navegación Hub:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:hub:read` (equivalente al permiso padre DB `319` en módulo administrativo).
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Activación de la ruta `/presupuesto/hub` validando el scope padre. Cada tarjeta y botón de subflujo evalúa directivas estructurales `*hasPermission` con los scopes específicos hijos (`:bolsa_pep:read`, `:margen_pep:read`, `:linea_opex:read`, etc.), mostrando deshabilitadas o invisibles las opciones sin autorización.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/hub-opciones` (GET) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:hub:read')")`. Retorna el catálogo estructurado de los 3 pilares, métricas analíticas de alto nivel y el estado de habilitación de cada submódulo para el usuario autenticado.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La gobernanza presupuestal de Más Despliegue se bifurca formalmente entre capital (**CAPEX**) y gasto operativo (**OPEX**), complementada con la parametrización de identificadores de producto. La consola Hub actúa como la fachada unificada que guía a finanzas y operaciones hacia la herramienta exacta requerida.
* **Paso previo en la operación:** Autenticación institucional en HubLean con credenciales SSO/JWT corporativas.
* **Paso posterior en la operación:** Enrutamiento hacia cualquiera de los 10 submódulos presupuestales especializados: Bolsas PEP (`HU-MAS-049`..`052`), Margen PEP (`HU-MAS-073`..`075`), PEP Disponibles (`HU-MAS-076`..`077`), Subproyecto/PEP/Grafo (`HU-MAS-078`..`079`), Línea OPEX Base (`HU-MAS-069`..`070`), Combinatoria (`HU-MAS-058`..`060`), Línea por Fase (`HU-MAS-065`..`068`), Conf. Subproyecto (`HU-MAS-061`..`064`), Línea Proveedor (`HU-MAS-080`..`083`), o ID Producto (`HU-MAS-071`..`072`).
* **Premisas de Estado:** Usuario activo con perfil asignado en el sistema maestro de autorizaciones.
* 🚫 **Fuera de Alcance:**
  * Edición o mutación directa de datos maestros presupuestales (atendido en cada subflujo específico).
  * Emisión de solicitudes u órdenes de compra (atendido en bandejas de compra).
  * Aprobación contable en SAP ERP.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlHubPresupuesto` | Panel Contenedor Principal | **Sí** | Estructura el layout general del dashboard en rejilla responsiva. | Vista tipo portal con tarjetas distribuidas por pilar financiero. | ✅ Entregado |
| `lblTituloHub` | Etiqueta de Encabezado | **Sí** | Título institucional: "Hub de Presupuesto + Despliegues". | Tipografía destacada H1 con subtítulo descriptivo del alcance. | ✅ Entregado |
| `txtBusquedaRapidaHub` | Cuadro de Texto Reactivo | **No** | Filtra en tiempo real las tarjetas de los submódulos por texto. Dispara `input`. | Filtrado reactivo en cliente sobre títulos y descripciones de tarjetas. | ✅ Entregado |
| `pnlResumenMetricasPresupuesto` | Panel de Métricas / KPI | **No** | Despliega contadores ejecutivos de alto nivel. | Tarjeta superior con métricas sincronizadas del backend. | ✅ Entregado |
| `lblTotalBolsasCapex` | Etiqueta Numérica | **No** | Total de Bolsas PEP activas en el periodo fiscal vigente. | Métrica destacada con enlace directo a `btnNavBolsaPep`. | ✅ Entregado |
| `lblTotalLineasOpex` | Etiqueta Numérica | **No** | Total de Líneas OPEX parametrizadas en el ejercicio. | Métrica destacada con enlace directo a `btnNavLineaOpexBase`. | ✅ Entregado |
| `lblTotalIdProductos` | Etiqueta Numérica | **No** | Total de IDs de Producto configurados (CAPEX y OPEX). | Métrica destacada con enlace a `btnNavMantIdProducto`. | ✅ Entregado |
| `pnlPilarCapex` | Tarjeta Contenedora de Pilar | **Sí** | Agrupa los 4 submódulos de Estructura Financiera CAPEX. | Tarjeta con borde temático azul (Inversión SAP PS). | ✅ Entregado |
| `btnNavBolsaPep` | Botón / Card Interactivo | **Sí** | Enruta a Gestión de Bolsas PEP (`/presupuesto/bolsa-pep`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:bolsa_pep:read'"`. Permiso legacy 320. | ✅ Entregado |
| `btnNavMargenPep` | Botón / Card Interactivo | **Sí** | Enruta a Margen PEP y Monitoreo SAP (`/presupuesto/margen-pep`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:margen_pep:read'"`. Permiso legacy 323. | ✅ Entregado |
| `btnNavPepDisponibles` | Botón / Card Interactivo | **Sí** | Enruta a PEP Disponibles SAP WBS (`/presupuesto/pep-disponibles`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:pep_disponibles:read'"`. Permiso legacy 319. | ✅ Entregado |
| `btnNavSubproyectoPepGrafo`| Botón / Card Interactivo | **Sí** | Enruta a Matriz Subproyecto, PEP y Grafo (`/presupuesto/subproyecto-pep-grafo`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:pep_grafo:read'"`. Permiso legacy 319. | ✅ Entregado |
| `pnlPilarOpex` | Tarjeta Contenedora de Pilar | **Sí** | Agrupa los 5 submódulos de Arquitectura Presupuestal OPEX. | Tarjeta con borde temático verde (Gasto Operativo). | ✅ Entregado |
| `btnNavLineaOpexBase` | Botón / Card Interactivo | **Sí** | Enruta a Mant. Línea OPEX Base (`/presupuesto/linea-opex`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:linea_opex:read'"`. Permiso legacy 324. | ✅ Entregado |
| `btnNavCombinatoriaOpex` | Botón / Card Interactivo | **Sí** | Enruta a Mant. Combinatoria OPEX (`/presupuesto/linea-opex-combinatoria`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:combinatoria:read'"`. Permiso legacy 319. | ✅ Entregado |
| `btnNavLineaOpexFase` | Botón / Card Interactivo | **Sí** | Enruta a Mant. Línea por Fase y Transferencias (`/presupuesto/linea-opex-fase`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:linea_opex_fase:read'"`. Permiso legacy 319. | ✅ Entregado |
| `btnNavLineaOpexSubproyecto`| Botón / Card Interactivo | **Sí** | Enruta a Conf. Línea OPEX SubProyecto (`/presupuesto/linea-opex-fase-subproyecto`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:conf_subproyecto:read'"`. Permiso legacy 319. | ✅ Entregado |
| `btnNavLineaOpexProveedor` | Botón / Card Interactivo | **Sí** | Enruta a Mant. Línea OPEX Proveedor (`/presupuesto/linea-opex-proveedor`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:linea_opex_proveedor:read'"`. Permiso legacy 344. | ✅ Entregado |
| `pnlPilarIdProducto` | Tarjeta Contenedora de Pilar | **Sí** | Agrupa la gestión de IDs de Producto y Cuentas. | Tarjeta con borde temático púrpura (Catálogos Maestros). | ✅ Entregado |
| `btnNavMantIdProducto` | Botón / Card Interactivo | **Sí** | Enruta a Mant. ID Producto (`/presupuesto/mant-id-producto`). Dispara `onClick`. | Protegido con `*hasPermission="'mas_despliegue:presupuesto:id_producto:read'"`. Permiso legacy 343. | ✅ Entregado |
| `tstNotificacionHub` | Notificación Toast | **No** | Feedback visual informativo ante rechazos de navegación o alertas. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El Hub estructura y segrega de manera visible e infranqueable los submódulos de inversión CAPEX de los de gasto operativo OPEX. | Segregación Estructural |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales y Estructuras WBS | Custodia el acceso a las herramientas de configuración de bolsas y verificación de elementos PEP. | Gobernanza Presupuestal |
| `RN-MAS-016` | Control de Días Operativos y Vencimiento Presupuestal | Informa en el resumen de métricas la condición de vigencia de las bolsas y líneas activas. | Monitoreo Operativo |
| `RN-MAS-017` | Mapeo Estructural Subproyecto, PEP y Grafo | Canaliza la navegación hacia el mantenimiento de enlaces estructurales para obras móviles. | Integridad Estructural |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal OPEX y Contrato Marco | Conecta hacia las consolas de custodia de techos y cuotas por proveedor habilitadas para compras. | Gobernanza Financiera |
| `RN-GLO-001` | Auditoría Inmutable | Los accesos al Hub y el despacho hacia submódulos registran eventos de telemetría y auditoría de navegación. | Trazabilidad y Telemetría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión formal del scope padre `mas_despliegue:presupuesto:hub:read` (Permiso DB 319). | Control de Acceso Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PRE-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-PRE-002`: `"Acceso denegado: no cuenta con privilegios para el módulo Presupuesto + Despliegues."`
  * `MSG-MAS-PRE-003`: `"Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP."`
  * `MSG-MAS-PRE-004`: `"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."`
  * `MSG-MAS-PRE-005`: `"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX."`
  * `MSG-MAS-PRE-006`: `"Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX por Proveedor."`
  * `MSG-MAS-PRE-007`: `"Acceso denegado: no cuenta con privilegios para administrar IDs de Producto."`
  * `MSG-MAS-ERR-084`: `"No se encontraron submódulos presupuestales que coincidan con el criterio ingresado."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlHubPresupuesto` (Dashboard de Navegación):**
  * *Función Operativa:* Presenta una vista modular estructurada en 3 secciones principales correspondientes a los 3 pilares financieros:
    1. *Pilar A (CAPEX):* Tarjetas de Bolsas PEP, Margen PEP, PEP Disponibles y Matriz Subproyecto/PEP/Grafo.
    2. *Pilar B (OPEX):* Tarjetas de Línea Base, Combinatoria Contable, Línea por Fase/Transferencias, Conf. Subproyecto y Línea Proveedor.
    3. *Pilar C (ID Producto):* Tarjeta de Gestión de ID Producto (CAPEX y Cuentas OPEX).
* **`txtBusquedaRapidaHub` (Filtrado Reactivo en Cliente):**
  * *Función Operativa:* Permite al operador tipear palabras clave (ej: *"margen"*, *"proveedor"*, *"bolsa"*, *"combinatoria"*), ocultando instantáneamente las tarjetas no coincidentes.
* **Control de Autorizaciones RBAC por Tarjeta:**
  * *Comportamiento:* Cada tarjeta evalúa el claim de permisos del token JWT. Si el usuario posee el permiso padre 319 pero carece de un permiso hijo específico (ej: 320 para Bolsa PEP), la tarjeta muestra un candado visual con badge *"Requiere Permiso Adicional"* o no es renderizada según la directiva configurada.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera con migas de pan (`Inicio > Administrativo > Hub de Presupuesto + Despliegues`), barra de búsqueda rápida superior, panel de KPI ejecutivos y cuadrícula con diseño Bento-Grid responsivo para los 3 pilares.
* **Manejo de Estado Reactivo:** Store reactivo mediante Signals (`opcionesHub = signal<OpcionHubDTO[]>([])`, `filtroTexto = signal<string>('')`).
* **Flujo de Interacción:**
  1. El usuario navega hacia `/presupuesto/hub`.
  2. El sistema valida el token JWT y scope RBAC (`mas_despliegue:presupuesto:hub:read`).
  3. Al ingresar, se consultan las métricas y el estado de habilitación de cada submódulo.
  4. La pantalla renderiza los 3 pilares con sus tarjetas operacionales correspondientes.
  5. El usuario puede realizar búsqueda rápida o hacer clic en cualquier tarjeta autorizada.
  6. Angular Router ejecuta la transición hacia la ruta del subflujo seleccionado preservando el historial.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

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

@HU-MAS-084 @negative @security @child_rbac
Escenario: Intento de acceso a submódulo hijo sin el privilegio específico correspondiente
  Dado que el usuario tiene acceso al Hub general pero carece del scope "mas_despliegue:presupuesto:bolsa_pep:read"
  Cuando intenta interactuar con la tarjeta de Bolsa PEP
  Entonces la tarjeta se presenta en estado inactivo con icono de restricción
  Y si intenta la navegación forzada por URL, el sistema intercepta la petición y muestra "MSG-MAS-PRE-003"
```
