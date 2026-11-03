---
flow_id: "FL-FIJ-RT-REPORTEVR"
name: "Flujo Oficial de Estatus Vales de Reserva (VR) CV"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 107
permission_parent_id: 233
module_id: 2
route: "/reporteVR"
legacy_controller: "cf_crecimiento_vertical/C_bandeja_vr"
legacy_view: "vf_crecimiento_vertical/v_bandeja_vr"
legacy_model: "mf_crecimiento_vertical/m_bandeja_edit_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-057"
participants:
  - "GESTOR DE ALMACÉN / LOGÍSTICA (ID: 78)"
  - "GESTOR DE OBRA TDP (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "backend", "frontend"]
legacy_trace:
  route: "/reporteVR"
  controller: "{'name': 'C_bandeja_vr.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_bandeja_vr_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_bandeja_vr.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['getDetItemsPlan', 'getReportVRByFiltros', 'index', 'makeHTLMTablaBandejaVR', 'makeHTLMTablaItemPLanDetalle'], 'post_inputs': ['descEECC', 'fechaFin', 'fechaInicio', 'idEECC', 'idEmpresaColab', 'idMaterial'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table', 'tabla_detalle'], 'dynamic_table_columns': ['EECC', 'Código Material', 'Material', 'Cantidad VR', 'VR Registrada', 'VR Contabilizado', 'VR Pendiente', 'Liquidación PO', 'Stock Actual', '% Consumo', 'ITEMPLAN', 'PROYECTO', 'TOTAL MATERIAL'], 'dynamic_onclick_events': ['getDetalleItemPlans'], 'dynamic_data_attributes': ['data-desceecc', 'data-ideecc', 'data-idmaterial']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:57:15'}"
  method: "reporteVR"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_bandeja_vr', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_bandeja_vr.php', 'encoding': 'UTF-8', 'modals': ['modal_detalle'], 'forms': [], 'tables': ['data-table', 'tabla_detalle'], 'inputs': ['fechaFin', 'fechaInicio', 'selectEECC'], 'ajax_endpoints': ['getDetItemsPlan', 'getReportVRByFilt'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_bandeja_vr.md', 'updated_at': '2026-10-19 22:57:17'}]
---

# Flujo Oficial de Estatus Vales de Reserva (VR) CV (`/reporteVR`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTEVR`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_bandeja_vr.php`  
> **Permiso ID:** `107` (`Estatus VR CV`, Padre: `233`, Módulo: `2`) | **Ruta:** `/reporteVR`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-057`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma el control de existencias, conciliación de inventarios y trazabilidad de los **Vales de Reserva (VR)** de materiales emitidos por almacén frente a las cantidades efectivamente liquidadas en las Planillas de Orden (PO) de materiales para obras del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola unificada `/reporteVR`, el Gestor de Logística, el Gestor de Almacén y los Supervisores de Contratistas (EECC) auditan la rotación de insumos de fibra óptica, detectan desvíos de materiales no instalados y monitorean el porcentaje de consumo por contrata.

El módulo provee dos capacidades operacionales nativas:
1. **Consolidación de Balance de Materiales por EECC:** Cuadro de mando que contrasta la cantidad de vales emitidos, cantidades registradas en SAP, montos contabilizados, saldos pendientes, consumo liquidado en PO, stock actual disponible y porcentaje de consumo, permitiendo filtrar por contratista (`idEmpresaColab`) y rango de fechas de validación técnica de ficha (`fechaInicio`, `fechaFin`).
2. **Exploración Drill-Down a Detalle de Itemplans (`#modal_detalle`):** Al presionar la cifra hipervinculada de la columna *Liquidación PO*, el sistema abre la ventana modal `#modal_detalle` desplegando la grilla `#tabla_detalle` con la relación nominal de Itemplans, nombres de proyectos y cantidad exacta de material instalado en cada obra.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Almacén / Logística (ID: 78) | Gestor de Obra TDP (ID: 92) | Jefe de Obra EECC (ID: 91) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Bandeja de VR** | **A / R** | C | I | **S** (Valida Permiso DB 107 y renderiza grilla inicial) |
| **2. Filtrado de Balance por EECC y Rango** | **A / R** | C | I | **S** (Ejecuta cruce de materiales SAP frente a liquidaciones de obra) |
| **3. Consulta Drill-Down de Material por Obra** | **A / R** | **R** | I | **S** (Recupera obras asociadas al insumo y renderiza grilla modal) |
| **4. Conciliación y Liquidación de Inventarios** | **A / R** | **A** | **R** | **S** (Habilita imputación de sobrantes o mermas) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe contar con sesión activa y poseer el **Permiso DB ID: 107** (`Estatus VR CV`), dependiente del menú `C. Vertical` (**Nodo Padre DB: 233**), dentro del Módulo Paquetizado.
2. Los vales de reserva evaluados deben estar previamente registrados en la tabla `valereserva_x_empresacolab` e integrados desde SAP.
3. Para la liquidación de materiales en PO, se evalúan exclusivamente obras vinculadas a la ficha técnica de validación (`ficha_tecnica.fecha_validacion`) dentro de la vigencia consultada.

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Catálogo de Proyectos Involucrados
| ID Proyecto | Nombre Oficial del Proyecto | Rol en el Control de Materiales |
|---|---|---|
| **21** | **CABLEADO DE EDIFICIOS (CRECIMIENTO VERTICAL)** | Seguimiento de materiales despachados para instalación vertical en edificios (cables drop, riser, splitters, CTOs). |

#### Catálogo de Variables y Métricas de Balance de Materiales
| Campo / Métrica | Denominación en Pantalla | Origen Técnico / Fórmula | Interpretación de Negocio |
|---|---|---|---|
| `id_material` | **Código Material** | Catálogo `materiales_fija_sap` | Código de inventario SAP asignado al insumo. |
| `descrip_material` | **Material** | Descripción de texto de SAP | Denominación técnica y comercial del componente de red. |
| `cantidad_VR` | **Cantidad VR** | `COUNT(vr.codigo_vr)` | Número total de vales de reserva emitidos hacia la contrata. |
| `total_cant_nec` | **VR Registrada** | `SUM(vr.cant_nec)` | Cantidad teórica necesaria reservada en SAP. |
| `total_cant_red` | **VR Contabilizado** | `SUM(vr.cant_red)` | Cantidad física retirada del almacén de Telefónica. |
| `total_cant_dif` | **VR Pendiente** | `SUM(vr.cant_dif)` | Saldo de material retirado pero pendiente de regularización SAP. |
| `total_liqui` | **Liquidación PO** | `SUM(imc.total)` en `planobra` | Cantidad total de material justificado e instalado en campo mediante POs liquidadas. |
| `stock_actual` | **Stock Actual** | `total_cant_nec - total_liqui` | Saldo de material que permanece en custodia de la contrata sin instalar. |
| `porcentaje_consumo` | **% Consumo** | `ROUND((total_liqui / total_cant_nec) * 100, 0)` | Eficiencia de instalación respecto a lo despachado por almacén. |

#### Catálogo de Empresas Colaboradoras (`empresacolab`)
Contratistas homologadas activas sujetas a control de custodia de materiales: CAM (`8`), COBRA (`1`), COMFICA (`10`), DOMINION (`3`), EZENTIS (`4`), LARI (`2`), LITEYCA (`11`).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Balance Consolidado y Filtrado de Vales
1. **Acceso a la Consola:** El operador ingresa a la bandeja de estatus VR. El sistema valida la sesión activa y el Permiso DB `107`.
2. **Generación de la Grilla Inicial:**
   - El sistema calcula la agregación consolidada por empresa colaboradora y código de material.
   - Se renderiza la tabla `#data-table` con las 10 columnas de control de inventario: `EECC, Código Material, Material, Cantidad VR, VR Registrada, VR Contabilizado, VR Pendiente, Liquidación PO, Stock Actual, % Consumo`.
3. **Criterios de Filtrado:** El usuario puede acotar el balance seleccionando:
   - Empresa Colaboradora específica (`#selectEECC`). Si intenta filtrar sin seleccionar contrata (`idEmpresaColab == 0`), el sistema bloquea y muestra advertencia (`MSG-FIJ-057A`).
   - Rango de fechas de validación de ficha técnica (`#fechaInicio` y `#fechaFin`).
4. **Ejecución de Consulta Filtrada:** Al presionar *"Filtrar"*, el sistema solicita al servidor el recálculo del balance y actualiza dinámicamente el contenedor `#contTabla`.

### Modalidad 2: Exploración Drill-Down a Detalle de Itemplans (`#modal_detalle`)
1. **Selección de la Celda Liquidación PO:** En la fila del material deseado, el usuario hace clic sobre el valor numérico en azul (`data-idmaterial`, `data-ideecc`, `data-desceecc`).
2. **Disparo de Consulta:** La interfaz transmite la solicitud de desglose con el identificador del material y la contratista seleccionada.
3. **Consulta de Obras Implicadas:**
   - El servidor busca en el maestro de materiales liquidados cruzando con el plan de obras, centrales y subproyectos.
   - Recupera la lista de obras donde la contrata liquidó dicho material específico.
   - Construye la tabla `#tabla_detalle` con 3 columnas: **ITEMPLAN, PROYECTO y TOTAL MATERIAL**.
4. **Despliegue Modal:** Abre la ventana emergente `#modal_detalle` mostrando en el título `#tituloModal` el nombre de la contrata y en `#contTablaDetItemPlan` la distribución física del material entre las obras.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_ACCESO["Fase 1: Acceso y Carga de Balance de Vales de Reserva"]
        A["🟢 Inicio: Acceso a Consola de Estatus VR"] --> B["Validar Sesión y Permiso RBAC de Crecimiento Vertical"]
        B --> C["Cargar Filtros: Contratistas EECC y Rango de Fechas"]
        D_calc["Consultar Balance: Cruzar Vales SAP frente a Liquidaciones PO"] --> E["Renderizar Grilla de Balance de Materiales (#data-table)"]
        C --> D_calc
    end

    subgraph SUB_FILTRADO["Fase 2: Filtrado por Contratista y Rango Temporal"]
        E --> F{"❓ ¿Operador aplica filtros de auditoría?"}
        F -- Sí --> G["Seleccionar EECC (#selectEECC) y Rango Fechas (#fechaInicio, #fechaFin)"]
        G --> H{"❓ ¿Seleccionó EECC válida?"}
        H -- No --> I["Alerta Advertencia: Debe seleccionar una EECC para la búsqueda"]
        H -- Sí --> J["Presionar Botón Filtrar para Actualizar Balance"]
        J --> K["Recalcular Balance de Materiales con Criterios Seleccionados"]
        K --> E
    end

    subgraph SUB_DRILLDOWN["Fase 3: Auditoría Drill-Down por Obra e Insumo"]
        F -- "Auditar Obra" --> L["Clic en Cifra de Liquidación PO del Material"]
        L --> M["Capturar Identificador de Material y Empresa Colaboradora"]
        M --> N["Solicitar Obras Implicadas en la Liquidación del Insumo"]
        N --> O["Consultar Obras Asociadas con Consumos de Material"]
        O --> P["Construir Grilla de Obras con Itemplan, Proyecto y Total"]
        P --> Q["Desplegar Ventana Modal #modal_detalle con Desglose Nominal"]
    end

    E --> R["🔴 Fin de Monitoreo de Balance"]
    Q --> S["🔴 Fin de Auditoría por Itemplan"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Gestor de Almacén / Logística (ID: 78)
    participant UI as Consola Web (/reporteVR)
    participant Ctr as Controlador de Vales de Reserva
    participant ModVR as Gestor de Balance de Materiales
    participant DB as Base de Datos

    Auditor->>UI: 1. Ingresa a la consola de estatus VR
    UI->>Ctr: 2. Solicitar carga inicial de la consola
    Ctr->>ModVR: 3. Consultar balance consolidado de materiales
    ModVR->>DB: 4. Cruzar vales de reserva de contratas con materiales liquidados
    DB-->>ModVR: 5. Retorna dataset agrupado por material y contratista
    ModVR-->>Ctr: 6. Entrega balance con saldos y porcentajes de consumo
    Ctr->>Ctr: 7. Formatear grilla de balance de materiales
    Ctr-->>UI: 8. Renderiza consola con grilla de control de inventario

    alt Opción A: Filtrado de Balance
        Auditor->>UI: 9. Selecciona EECC y rango de fechas, pulsa "Filtrar"
        UI->>Ctr: 10. Solicitar balance filtrado por contratista y fechas
        Ctr->>ModVR: 11. Consultar balance con filtros temporales
        ModVR->>DB: 12. Recuperar registros de vales y liquidaciones según criterios
        DB-->>ModVR: 13. Retorna dataset acotado
        Ctr-->>UI: 14. Retorna grilla actualizada
        UI-->>Auditor: 15. Refresca grilla con recálculo de balance
    else Opción B: Drill-Down a Obras de la Contrata
        Auditor->>UI: 16. Clic sobre valor numérico en Liquidación PO
        UI->>Ctr: 17. Solicitar desglose de obras que liquidaron el material
        Ctr->>ModVR: 18. Consultar obras vinculadas al insumo y contratista
        ModVR->>DB: 19. Recuperar obras y consumos unitarios
        DB-->>ModVR: 20. Retorna lista de obras con metrados liquidados
        Ctr->>Ctr: 21. Construir grilla modal de obras
        Ctr-->>UI: 22. Retorna tabla detallada y razón social de la contrata
        UI-->>Auditor: 23. Despliega ventana modal con las obras auditadas
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Combo EECC** | `#selectEECC` | Dropdown Select2 | Catálogo `empresacolab` | Permite filtrar por contratista ejecutora. Requiere selección obligatoria (`!= 0`). |
| **Fecha Inicio** | `#fechaInicio` | Datepicker | Formato `YYYY-MM-DD` | Fecha inicial de validación de ficha técnica de obra. |
| **Fecha Fin** | `#fechaFin` | Datepicker | Formato `YYYY-MM-DD` | Fecha final de validación de ficha técnica de obra. |
| **Botón Filtrar** | `button[onclick='filtrarTabla()']` | Botón Acción | `onclick="filtrarTabla()"` | Aplica los filtros de contratista y rango de fechas para actualizar el balance de inventario. |
| **Grilla de Balance** | `#data-table` | Tabla Dinámica | Dataset de balance | Matriz de 10 columnas con balance de materiales por EECC. |
| **Enlace Liquidación PO**| `td a[data-idmaterial]` | Hipervínculo | `onclick="getDetalleItemPlans(this)"` | Almacena parámetros para disparar apertura de modal de detalle. |
| **Modal Detalle** | `#modal_detalle` | Ventana Modal | Bootstrap Modal | Contenedor emergente de obras implicadas. |
| **Título Modal** | `#tituloModal` | Etiqueta Dinámica | Inyección DOM | Muestra la razón social de la EECC auditada. |
| **Grilla de Obras** | `#tabla_detalle` | Tabla Dinámica | Dataset de obras unitarias | Despliega 3 columnas: ITEMPLAN, PROYECTO y TOTAL MATERIAL. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario no detectada o expirada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Redirección obligatoria | Redirige automáticamente al usuario a pantalla de autenticación |
| **Permiso RBAC denegado** | `MSG-GLO-001` | `Acceso no autorizado` | Seguridad / Autorización | Bloqueo de acceso | Redirige a inicio de sesión sin renderizar la consola |
| **Omisión de selección de EECC** | `MSG-FIJ-057A` | `Contratista no seleccionada` | Validación de Entrada / UI | Notificación warning | `"Debe seleccionar una ECC para realizar la búsqueda!!"` |
| **Error operacional al consultar detalle** | `MSG-FIJ-057B` | `Fallo en consulta de obras` | Backend / Controlador | Notificación error | `"Hubo un error al traer el detalle"` |
| **Error operacional al ejecutar filtrado** | `MSG-FIJ-057C` | `Fallo en recálculo de balance` | Backend / Controlador | Notificación error | `"Hubo problemas al filtrar los datos!"` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la bandeja de balance y a las operaciones de conciliación y auditoría exige contar con el Permiso DB `107` (`Estatus VR CV`), dependiente del menú Crecimiento Vertical (**Nodo Padre DB: 233**).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La consola verifica la identidad de sesión activa (`usernameSession`) en cada transacción.
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica a materiales despachados e instalados en obras de **Cableado de Edificios / Crecimiento Vertical (Proyecto ID: 21)**.
* **`RN-FIJ-016` (Parámetros y Control de Gestión en Cableado de Edificios):** Las Planillas de Orden (PO) de materiales deben conciliarse 1:1 contra los Vales de Reserva despachados por almacén central, bloqueando la certificación si existen mermas o diferencias injustificadas en la custodia de la contrata.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Conciliación de Vales de Reserva y Auditoría de Stock de Materiales CV [HU-FIJ-057]
* **Propósito Operativo:** Proveer al área de logística, almacén y control de obras una plataforma integral para conciliar los Vales de Reserva despachados desde SAP frente a lo liquidado en campo mediante Planillas de Orden (PO) de materiales en proyectos de Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21), permitiendo la consolidación del balance de materiales con cálculo automatizado de stock en custodia y porcentaje de consumo por contrata, junto con la auditoría drill-down granular hacia la relación nominal de obras implicadas en ventana modal (`#modal_detalle`, `#tabla_detalle`).
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Almacén / Logística o Gestor de Obra y Permiso DB `107` (Padre `233`, Módulo `2`). Parámetros opcionales de filtrado: `#selectEECC`, `#fechaInicio`, `#fechaFin`, o parámetros de detalle de material y contratista.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consolidación de Balance de Materiales por EECC y Filtrado Temporal:** Valida la sesión activa y el permiso RBAC `107`. Cruza las reservas de materiales en `valereserva_x_empresacolab` agrupadas por contrata e insumo contra las cantidades liquidadas en `itemplan_material_cantidad` vinculadas a la fecha de validación de ficha técnica (`ficha_tecnica.fecha_validacion`). Calcula métricas clave:
    * `stock_actual = total_cant_nec - total_liqui`
    * `porcentaje_consumo = ROUND((total_liqui / total_cant_nec) * 100, 0)`
    Valida selección obligatoria de EECC (`idEmpresaColab != 0`); en caso contrario, interrumpe con `MSG-FIJ-057A`. Renderiza la grilla `#data-table` con 10 columnas.
  - **Eje 2: Exploración Drill-Down Granular de Materiales Instalados por Itemplan:** Al accionar el enlace numérico en la columna *Liquidación PO*, extrae los atributos del material y contratista. Consulta en `planobra` cruzando con `central`, `subproyecto` y `itemplan_material_cantidad`. Renderiza la tabla `#tabla_detalle` con 3 columnas (`ITEMPLAN`, `PROYECTO`, `TOTAL MATERIAL`) y despliega `#modal_detalle`.
* **Resultado y Efecto de Negocio:** Conciliación transparente y automatizada del inventario de fibra óptica entregado a las contratas, previniendo fugas de materiales y sustentando el cierre de valorizaciones contables.
* 📌 **Traza Legacy de Verificación:** Endpoints `GET /reporteVR`, `POST /getReportVRByFilt` y `POST /getDetItemsPlan` en `controllers/cf_crecimiento_vertical/C_bandeja_vr.php`, vista `views/vf_crecimiento_vertical/v_bandeja_vr.php` y modelo `models/mf_crecimiento_vertical/m_bandeja_edit_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Certificación de Obras (`/certificacion`):** La ausencia de desvíos en vales de reserva es condición mandatoria para emitir el acta de certificación contable.
2. **Sistema SAP MM (Gestión de Materiales):** Permite emitir solicitudes de regularización contable (devoluciones de saldo remanente a almacén mediante código de movimiento de devolución).
3. **Control de Penalizaciones a Contratistas:** Provee la base probatoria para imputar cobros a empresas colaboradoras que mantengan materiales en custodia sin justificación física en obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Visualización del Balance de Materiales de una Contrata (Happy Path)
* **Dado que** un Gestor de Almacén con Permiso DB `107` accede a la bandeja de balance de materiales,
* **Cuando** selecciona la EECC `"CAM"` en `#selectEECC` y presiona *"Filtrar"*,
* **Entonces** el sistema ejecuta la consulta de balance, calcula los saldos y actualiza la tabla `#data-table` mostrando las filas de materiales con su Cantidad VR, VR Contabilizado, Liquidación PO, Stock Actual y % Consumo.

#### Escenario 2: Exploración Drill-Down de Itemplans que Justifican el Consumo
* **Dado que** para el material `"CABLE DROP 1 FO"` la contrata registra `"4500"` metros en la columna *Liquidación PO*,
* **Cuando** el auditor presiona el enlace numérico,
* **Entonces** el sistema solicita el desglose de obras del material, recupera la lista de expedientes asociados y abre el modal `#modal_detalle` mostrando la tabla `#tabla_detalle` con cada Itemplan, nombre de edificio y metrado unitario instalado.

#### Escenario 3: Bloqueo de Filtrado por Omisión de EECC
* **Dado que** el operador intenta presionar el botón *"Filtrar"* manteniendo la opción `"0: Seleccione EECC."`,
* **Cuando** se dispara la validación de entrada,
* **Entonces** el sistema detiene el procesamiento y muestra la notificación warning: `"Debe seleccionar una ECC para realizar la búsqueda!!"`.

#### Escenario 4: Bloqueo por Sesión Expirada
* **Dado que** la sesión del operador ha caducado por tiempo límite,
* **Cuando** intenta interactuar con la bandeja o aplicar un filtro,
* **Entonces** el sistema bloquea la transacción y redirige de manera segura a la pantalla de autenticación.

---
