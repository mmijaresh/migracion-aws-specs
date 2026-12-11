---
flow_id: "FL-FIJ-RT-BANDEJAIPMCV"
name: "Flujo Oficial de Bandeja Itemplan Madre CV Integral"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 346
permission_parent_id: 233
module_id: 2
route: "/bandejaIPMCV"
legacy_controller: "cf_crecimiento_vertical/C_bandeja_ipm_cv_integral"
legacy_view: "vf_crecimiento_vertical/v_bandeja_ipm_cv_integral"
legacy_model: "mf_crecimiento_vertical/m_reg_itemplan_madre_cv_integral"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-052"
participants:
  - "GESTOR PROYECTOS CV / GERENTE DESPLIEGUE (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT / CALIDAD (ID: 51)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-008"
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
  route: "/bandejaIPMCV"
  controller: "{'name': 'C_bandeja_ipm_cv_integral.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_bandeja_ipm_cv_integral_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['filtrarTabla', 'getDetalleIPHijosCV', 'index', 'makeHTMLItemPlanHijos', 'makeHTMLTablaConsulta'], 'post_inputs': ['itemplan', 'itemplan_m'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table', 'tbHijos'], 'dynamic_table_columns': ['ITEMPLAN MADRE', 'ITEMPLAN HIJOS', 'NOMBRE', 'PROYECTO', 'SUB PROYECTO', 'PRIORIDAD', 'EECC', 'ESTADO', 'ACCIÓN', 'ITEMPLAN', 'SUBPROYECTO', 'COSTO MATERIALES', 'COSTO MANO DE OBRA'], 'dynamic_onclick_events': ['openModalGetHijos', 'openModalUpdate'], 'dynamic_data_attributes': ['data-itemplan_m', 'data-placement', 'data-trigger']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:35:45'}"
  method: "bandejaIPMCV"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_bandeja_ipm_cv_integral', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_bandeja_ipm_cv_integral.php', 'encoding': 'UTF-8', 'modals': ['modalDetalleHijos', 'modalRegUpdateItemplan'], 'forms': ['formRegUpdate'], 'tables': ['data-table', 'tbHijos'], 'inputs': ['btnBuscar', 'btnSaveRegUp', 'coordex', 'coordey', 'departamento', 'direccion', 'distrito', 'monto_obra', 'nombreSitio', 'provincia', 'selectCodigoSitio2', 'selectPromotor2', 'selectProveedores', 'selectProyecto2', 'selectSubProyecto', 'selectTipo', 'txtitemplan_m'], 'ajax_endpoints': ['cancelarItemPlanMovil', 'getDetalleIPHijosCV', 'getIPMCVIntegralByFiltros', 'getRegUpdateItemplanMovil', 'regUpdateItemplanMovil'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_bandeja_ipm_cv_integral.md', 'updated_at': '2026-10-19 22:35:46'}]
---

# Flujo Oficial de Bandeja Itemplan Madre CV Integral (`/bandejaIPMCV`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJAIPMCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php`  
> **Permiso ID:** `346` (`Bandeja ItemPlan Madre CV Integral`, Padre: `233`, Módulo: `2`) | **Ruta:** `/bandejaIPMCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-052`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-008`, `RN-FIJ-016`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma la consulta consolidada, auditoría de trazabilidad jerárquica y supervisión de avance de los proyectos de **Cableado de Edificios (Crecimiento Vertical - CV / Modalidad Integral)** agrupados bajo la estructura de **Itemplan Madre (`itemplan_madre_cv`)** y sus obras hijas dependientes.

A través de la consola operativa, el Gestor de Crecimiento Vertical y la Gerencia de Despliegue supervisan el ciclo de vida macro de cada edificación o complejo inmobiliario, permitiendo:
1. **Auditoría de Jerarquía Madre / Hija:** Monitorear la relación 1:N entre el Itemplan Madre (`itemplan_m_cv`) y sus obras hijas dependientes (`planobra.itemPlanPE`), contabilizando obras activas y canceladas (`cant_hijos`, `cant_cancelados`).
2. **Exploración de Desglose Económico de Hijas:** Desplegar mediante ventana modal interactiva (`#modalDetalleHijos`) el listado analítico de todas las obras hijas vinculadas a la madre, auditando estado operativo, contratista adjudicada (EECC), costos unitarios de Materiales (`costo_mat`) y Mano de Obra (`costo_mo`), total general consolidado y enlace directo al análisis económico individual.
3. **Control Documental y Enlace de Gestión:** Visualizar atributos de prioridad, estado de Orden de Compra (OC), compromisos contractuales y descarga directa de la carta de compromiso/autorización en formato PDF (`carta_pdf`).
4. **Navegación hacia Alta de Nuevo Proyecto Macro:** Botón de acción para redirigir a la interfaz especializada de registro de Itemplan Madre (`/regIPMCVIntegral`).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor Proyectos CV / Gerente Despliegue (ID: 92) | Jefe de Obra EECC (ID: 91) | Validador PQT / Calidad (ID: 51) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Bandeja Madre CV** | **A / R** | C | I | **S** (Valida Permiso DB 346 y renderiza consola inicial) |
| **2. Búsqueda y Filtrado por Itemplan Madre** | **A / R** | C | I | **S** (Consulta proyectos madre y consolida conteo de hijas activas y canceladas) |
| **3. Consulta de Desglose de Obras Hijas** | **A / R** | **R** | I | **S** (Recupera obras hijas dependientes con costeo unitario MAT y MO) |
| **4. Descarga de Carta PDF y Enlaces Económicos** | **A / R** | I | I | **S** (Descarga expediente PDF y enlaza a análisis económico) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** El usuario debe poseer una sesión activa y contar con el **Permiso DB ID: 346** (`Bandeja ItemPlan Madre CV Integral`, dependiente del nodo padre `233 - C. Vertical`, Módulo Paquetizado).
2. **Existencia en Entidad Madre:** Los registros consultados deben existir previamente en la entidad de cabecera `itemplan_madre_cv`.
3. **Condición de Inspección de Hijas:** Para la inspección del detalle de obras hijas, el Itemplan Madre debe contar con al menos una obra vinculada en `planobra.itemPlanPE` (`cant_hijos > 0`).

### 2.2 Entidad Itemplan Madre CV (`itemplan_madre_cv`)
Cabecera del proyecto de verticalización que centraliza:
* `itemplan_m_cv`: Código único identificador del proyecto macro de edificio.
* `nombre`: Nombre comercial o denominación de la edificación/predio.
* `idSubProyecto`: Subproyecto paquetizado integral asociado.
* `idEmpresaColab`: Empresa colaboradora adjudicada a nivel integral.
* `idEstado`: Estado general del proyecto madre.
* `idPrioridad`: Prioridad estratégica (`1 = SI (Prioritario)`, `0 = NO`).
* `carta_pdf`: Ruta de almacenamiento del expediente/carta de compromiso firmada.
* `solicitud_oc`, `orden_compra`: Información presupuestal asociada.

### 2.3 Catálogo de Estados de Plan (`estadoplan`)
Catálogo corporativo de estados de avance técnico en red fija: `Pre-Registro (1)`, `Pre-Diseño (2)`, `Diseño (3)`, `En Obra (4)`, `Pre-Liquidado (5)`, `Diseño Ejecutado (7)`, `Terminado (9)`, `Cancelado (10)`.

### 2.4 Empresas Colaboradoras Autorizadas (`empresacolab`)
Contratistas homologadas para despliegue de Crecimiento Vertical Integral: `COBRA`, `COMFICA`, `DOMINION`, `ERICSSON`, `EZENTIS`, `LARI`, `LITEYCA`.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Consulta y Filtrado de Cartera de Itemplanes Madre
1. **Acceso a la Consola:** El usuario ingresa a la bandeja. El sistema valida el árbol de permisos verificando la asignación del Permiso DB `346`.
2. **Carga Inicial:** Se renderiza la consola con la tabla `#data-table` inicialmente vacía para optimizar rendimiento de red y base de datos.
3. **Filtrado por Código Madre:** El operador ingresa el código del Itemplan Madre en el campo de texto `#txtitemplan_m` (o lo deja vacío para consultar la cartera completa) y presiona *"Buscar"* (`#btnBuscar`).
4. **Consulta y Consolidación de Información:**
   - La interfaz solicita al servidor los datos correspondientes según los filtros ingresados.
   - El servidor consulta las cabeceras de proyectos madre (`itemplan_madre_cv`) y cruza relacionalmente con las obras dependientes en `planobra` sobre la relación madre-hija, agrupando y contabilizando la cantidad total de hijas (`cant_hijos`) y canceladas (`cant_cancelados`).
5. **Renderizado Tabular:** El sistema actualiza el contenedor `#contTabla` presentando en `#data-table`: Código Madre, Contador de Hijas, Nombre del Proyecto, Proyecto, Subproyecto, Prioridad (`SI`/`NO`), EECC adjudicada y Estado del Plan.

### Modalidad 2: Desglose y Auditoría de Obras Hijas
1. **Detección de Hijas:** Si `cant_hijos > 0`, la celda correspondiente se renderiza como enlace interactivo azul con cursor de mano. Si `cant_hijos == 0`, se muestra como texto estático sin interacción.
2. **Disparo de Inspección:** El gestor hace clic sobre el número de hijas. La interfaz captura el identificador del proyecto madre y activa el indicador visual de espera.
3. **Consulta de Obras Hijas y Costeo:**
   - La aplicación remite la solicitud de desglose con el código de obra madre seleccionado.
   - El servidor valida la presencia del identificador y extrae todas las obras de `planobra` vinculadas a la madre, obteniendo subproyecto, EECC, estado de obra, costo unitario de materiales (`costo_unitario_mat`) y costo unitario de mano de obra (`costo_unitario_mo`).
4. **Construcción Dinámica de Grilla de Hijas (`#tbHijos`):**
   - Para cada obra hija se inserta en la columna de acción un botón verde con icono monetario que enlaza al análisis económico detallado de la obra.
   - En el pie de la tabla, se calcula y presenta la sumatoria consolidada como **TOTAL GENERAL** sumando el costo acumulado de materiales y mano de obra.
5. **Despliegue Modal:** La información se inyecta en el contenedor `#contTbHijos` y se abre la ventana modal `#modalDetalleHijos`.

### Modalidad 3: Descarga Documental y Alta de Nuevo Itemplan Madre
1. **Descarga de Carta PDF:** Si la fila de la madre dispone de ruta registrada en `carta_pdf`, se renderiza el botón de descarga con icono de documento, permitiendo al usuario descargar directamente el expediente técnico de compromiso del edificio.
2. **Navegación al Formulario de Alta:** La interfaz dispone de un botón superior *"Nuevo ItemPlan Madre"* que abre en pestaña independiente la consola `/regIPMCVIntegral` para la creación y paquetización de un nuevo predio vertical.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_CONSULTA["Fase 1: Consulta y Búsqueda de Itemplanes Madre"]
        A["🟢 Inicio: Acceso a Consola de Proyectos Madre CV"] --> B["Validar Sesión y Permiso RBAC de Crecimiento Vertical"]
        B --> C["Renderizar Consola con Filtro de Búsqueda (#txtitemplan_m)"]
        C --> D["Operador ingresa código y presiona Buscar (#btnBuscar)"]
        D --> E["Solicitar Búsqueda de Proyectos Madre con Filtros"]
        E --> F["Consultar Proyectos Madre y Consolidar Conteo de Obras Hijas"]
        F --> G["Renderizar Grilla de Itemplanes Madre (#data-table)"]
    end

    subgraph SUB_HIJAS["Fase 2: Desglose y Auditoría de Obras Hijas"]
        G --> H{"❓ ¿La Obra Madre posee Hijas (cant_hijos > 0)?"}
        H -- No --> I["Mostrar Contador 0 en Texto Plano (Sin Interacción)"]
        H -- Sí --> J["Renderizar Enlace Activo con Contador de Hijas"]
        J --> K["Operador acciona Apertura de Detalle de Hijas"]
        K --> L["Consultar Obras Hijas Vinculadas a la Madre"]
        L --> M["Recuperar Subproyecto, Contratista, Estados y Costos MAT y MO"]
        M --> N["Construir Tabla #tbHijos con Fila de TOTAL GENERAL"]
        N --> O["Desplegar Ventana Modal #modalDetalleHijos con Detalle"]
        O --> P["Operador puede navegar a Consola de Análisis Económico"]
    end

    subgraph SUB_DOCS["Fase 3: Documentación y Alta"]
        G --> Q{"❓ ¿Dispone de Carta de Compromiso Registrada?"}
        Q -- Sí --> R["Icono de Documento: Descarga directa de Carta PDF"]
        Q -- No --> S["Sin enlace de descarga"]
        C --> T["Botón Nuevo ItemPlan Madre: Apertura de Registro Macro"]
    end

    I --> U["🔴 Fin del Proceso"]
    P --> U
    R --> U
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Proyectos CV / Gerente Despliegue
    participant UI as Consola Web (/bandejaIPMCV)
    participant Ctr as Controlador de Proyectos Madre
    participant ModReg as Gestor de Datos de Proyectos Madre
    participant DB as Base de Datos

    Gestor->>UI: 1. Ingresa a la consola de proyectos madre CV
    UI->>Ctr: 2. Carga inicial de interfaz de bandeja
    Ctr-->>UI: 3. Renderiza consola con formulario de filtros

    Gestor->>UI: 4. Ingresa Itemplan Madre (opcional) y pulsa "Buscar"
    UI->>Ctr: 5. Solicitar búsqueda de cartera madre filtrada
    Ctr->>ModReg: 6. Consultar proyectos madre con filtros aplicados
    ModReg->>DB: 7. Recuperar cabeceras madre y consolidar conteo de hijas y canceladas
    DB-->>ModReg: 8. Retorna conjunto de registros de proyectos madre
    ModReg-->>Ctr: 9. Entrega lista de proyectos consolidados
    Ctr->>Ctr: 10. Formatear grilla de visualización tabular
    Ctr-->>UI: 11. Retorna datos estructurados y grilla renderizada
    UI-->>Gestor: 12. Despliega grilla con enlaces interactivos en proyectos con hijas

    alt Inspección de Hijas (cant_hijos > 0)
        Gestor->>UI: 13. Clic sobre el enlace numérico de Hijas
        UI->>Ctr: 14. Solicitar desglose analítico de obras hijas
        Ctr->>ModReg: 15. Consultar obras hijas asociadas al código madre
        ModReg->>DB: 16. Recuperar obras dependientes con costos de materiales y mano de obra
        DB-->>ModReg: 17. Retorna conjunto de obras hijas
        ModReg-->>Ctr: 18. Entrega detalle de obras hijas
        Ctr->>Ctr: 19. Construir grilla modal y calcular sumatoria de TOTAL GENERAL
        Ctr-->>UI: 20. Retorna grilla modal formateada con totales consolidados
        UI-->>Gestor: 21. Despliega ventana modal con detalle de hijas y costos
    else Descarga de Documento
        Gestor->>UI: 22. Clic en icono PDF de la fila
        UI-->>Gestor: 23. Descarga de archivo de carta de compromiso en PDF
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Input Itemplan Madre** | `#txtitemplan_m` | Input Texto | Longitud máxima 14 | Entrada alfanumérica para búsqueda por código madre. |
| **Botón Buscar** | `#btnBuscar` | Botón Acción (`btn-success`) | `onclick="filtrarTabla()"` | Dispara la búsqueda de obras madre y bloquea botón durante la carga. |
| **Indicador de Carga** | `#loadGif1` | Imagen GIF | `indicator.gif` | Indicador visual de espera asíncrona durante peticiones. |
| **Botón Nuevo Itemplan** | `a.btn-success` | Enlace Externo | Ruta `/regIPMCVIntegral` | Abre en nueva pestaña el formulario de alta de Itemplan Madre. |
| **Contenedor de Grilla** | `#contTabla` | Panel Responsivo | Tabla dinámica `#data-table` | Despliega los resultados de la cartera madre con ordenamiento y paginación. |
| **Enlace Cantidad Hijas** | `td a[onclick*='openModalGetHijos']` | Hipervínculo Dinámico | Atributo `data-itemplan_m` | Activo solo si `cant_hijos > 0`; abre `#modalDetalleHijos`. |
| **Icono Descargar Carta** | `a[download] i.zmdi-collection-pdf` | Botón Descarga | Enlace `row->carta_pdf` | Descarga directa de la carta/compromiso técnico en PDF. |
| **Modal Detalle Hijas** | `#modalDetalleHijos` | Modal Dialog | `#contTbHijos` | Ventana emergente con la grilla de obras hijas asociadas. |
| **Grilla de Obras Hijas**| `#tbHijos` | Tabla Dinámica | Dataset de obras hijas | Detalle con costo de materiales, mano de obra y fila de totales. |
| **Botón Análisis Económico**| `a[href*='getAnalisisEconomico']` | Botón Acción (`zmdi-money`) | Parámetro de obra hija | Redirige al desglose analítico de partidas y costos de la hija. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario no detectada o expirada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Redirección forzada | Redirecciona a pantalla de autenticación |
| **Itemplan Madre ausente en consulta de hijas** | `MSG-FIJ-052A` | `Identificador madre nulo` | Validación de Negocio / UI | Notificación de error en pantalla | `"Hubo un error al recibir el itemplan madre!!"` |
| **Error general en filtrado de tabla** | `MSG-FIJ-052B` | `Fallo en filtrado de datos` | Frontend / UI Handler | Notificación flotante de error | `"Aviso: [Mensaje capturado del servidor]"` |
| **Error al cargar detalle de hijas** | `MSG-FIJ-052C` | `Fallo en consulta de hijas` | Frontend / UI Handler | Notificación flotante de error | `"Aviso: [Mensaje capturado del servidor]"` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la bandeja `/bandejaIPMCV` y a las operaciones de consulta de cartera madre y desglose de obras hijas exige contar con el Permiso DB `346` (`Bandeja ItemPlan Madre CV Integral`), nodo subordinado a Crecimiento Vertical (`Padre 233`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La consulta y navegación en la bandeja requiere sesión validada con privilegios corporativos.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** Las obras consultadas deben pertenecer a proyectos paquetizados de Crecimiento Vertical Integral.
* **`RN-FIJ-008` (Consolidación y Jerarquía de Predios MDU en Crecimiento Vertical):**
  1. El proyecto inmobiliario o edificio se gestiona mediante un **Itemplan Madre (`itemplan_m_cv`)** que centraliza la carta de autorización del edificio (`carta_pdf`), la empresa contratista y el subproyecto.
  2. Las obras ejecutivas de tendido vertical, acometida e infraestructura se estructuran como **Itemplanes Hijas** vinculados al código madre mediante el campo `planobra.itemPlanPE`.
  3. La bandeja expone de forma transparente la consolidación presupuestal sumando los costos de materiales y mano de obra de todas las hijas dependientes.
* **`RN-FIJ-016` (Parámetros y Control de Gestión en Cableado de Edificios):** La relación jerárquica madre/hija gobierna el seguimiento de las órdenes de compra y la liquidación por edificio en despliegues de fibra óptica vertical.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Supervisión de Itemplanes Madre CV, Desglose de Hijas y Control Documental [HU-FIJ-052]
* **Propósito Operativo:** Proveer una consola centralizada interactiva de supervisión jerárquica de proyectos de Crecimiento Vertical Integral (Cableado de Edificios), permitiendo la búsqueda reactiva de Itemplanes Madre (`itemplan_madre_cv`), el cómputo agrupado de obras hijas activas y canceladas (`cant_hijos`, `cant_cancelados`), la inspección analítica modal de obras hijas con auditoría y consolidación de costos de Materiales y Mano de Obra (TOTAL GENERAL), el acceso al análisis económico individual, la descarga directa de la carta de compromiso técnico en formato PDF (`carta_pdf`) y la derivación hacia el formulario de alta de nuevo proyecto madre (`/regIPMCVIntegral`).
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Proyectos CV / Gerente de Despliegue y Permiso DB `346`. Código opcional de Itemplan Madre (`itemplan_m`) en el filtro superior.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consulta y Búsqueda de Cartera Macro:** Inicializa la grilla vacía para optimizar rendimiento; al disparar la búsqueda, ejecuta consulta relacional entre `itemplan_madre_cv` y `planobra` (`itemplan_m_cv = po.itemPlanPE`), contabilizando hijas dependientes y canceladas. Renderiza `#data-table` desplegando el contador de hijas como hipervínculo activo únicamente si `cant_hijos > 0` (en caso contrario, texto plano sin interacción). Si el registro posee `carta_pdf`, renderiza el botón de descarga directa con icono de documento.
  - **Eje 2: Desglose Analítico Modal de Hijas y Consolidación de Costos:** Valida que `itemplan_m` no sea nulo. Consulta en `planobra` todas las obras hijas vinculadas a la madre, recuperando subproyecto, EECC, estado plan y costos unitarios de materiales y mano de obra. Suma iterativamente ambos rubros para construir en el pie de tabla la fila inmutable de **TOTAL GENERAL**. Para cada fila de obra hija, inserta el botón verde de acción monetaria que redirige a la consola de análisis económico individual de la obra. Despliega la grilla en el modal `#modalDetalleHijos`.
  - **Eje 3: Control Documental y Navegación al Alta (`/regIPMCVIntegral`):** Permite la descarga del expediente técnico/carta de autorización vinculada en `carta_pdf`, y provee acceso expedito al botón de registro para abrir el alta de nuevos Itemplanes Madre.
* **Resultado y Efecto de Negocio:** Supervisión integral de la cartera de edificios verticalizados en tiempo real, trazabilidad financiera consolidada entre proyecto madre y obras ejecutivas derivadas, y acceso seguro a expedientes legales y contractuales.
* 📌 **Traza Legacy de Verificación:** Endpoints `GET /bandejaIPMCV`, `POST /getIPMCVIntegralByFiltros` y `POST /getDetalleIPHijosCV` en `controllers/cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php`, vista `views/vf_crecimiento_vertical/v_bandeja_ipm_cv_integral.php` y modelo `models/mf_crecimiento_vertical/m_reg_itemplan_madre_cv_integral.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Análisis Económico:** Recibe las obras hijas desde el modal para la auditoría de partidas específicas y valorizaciones.
2. **Módulo de Registro de Itemplan Madre (`/regIPMCVIntegral`):** Punto de origen donde se crean y paquetizan los edificios que posteriormente se supervisan en esta bandeja.
3. **Plataforma de Despliegue Fija:** La trazabilidad madre/hija asegura la consistencia de inventario en las verticales de fibra óptica de predios residenciales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Búsqueda Exitosa de Cartera de Itemplanes Madre (Happy Path)**
  * **Dado que** un Gestor de Crecimiento Vertical con Permiso DB `346` accede a la bandeja de Itemplan Madre,
  * **Cuando** ingresa un código madre válido en `#txtitemplan_m` y presiona *"Buscar"*,
  * **Entonces** el sistema consulta los proyectos madre, renderiza la grilla `#data-table` con el nombre de edificio, EECC, prioridad y cantidad de obras hijas contabilizadas.

* **Escenario 2: Desglose Interactivo de Hijas con Cálculo de Total General**
  * **Dado que** una obra madre cuenta con 3 obras hijas asociadas (`cant_hijos = 3`),
  * **Cuando** el usuario hace clic sobre el enlace numérico `"3"`,
  * **Entonces** el sistema solicita el desglose analítico de hijas, recupera el detalle de las 3 obras, calcula la sumatoria consolidada de costo de materiales y mano de obra, y abre el modal `#modalDetalleHijos` mostrando la tabla con la fila de **TOTAL GENERAL**.

* **Escenario 3: Comportamiento para Obra Madre sin Hijas Derivadas**
  * **Dado que** un Itemplan Madre recién creado no posee aún obras hijas vinculadas en `planobra` (`cant_hijos = 0`),
  * **Cuando** el sistema renderiza la fila en la tabla,
  * **Entonces** la columna `ITEMPLAN HIJOS` muestra el valor `"0"` en texto plano sin enlace hipertexto ni cursor interactivo, impidiendo la apertura innecesaria del modal.

* **Escenario 4: Descarga Conforme de Carta de Autorización en PDF**
  * **Dado que** el Itemplan Madre dispone del campo `carta_pdf` con la ruta de archivo en el servidor,
  * **Cuando** el gestor pulsa el botón de descarga con icono de documento,
  * **Entonces** el navegador inicia la descarga directa del archivo PDF correspondiente para su revisión documental.

---
