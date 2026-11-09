---
flow_id: "FL-FIJ-RT-REPORTECV"
name: "Flujo Oficial de Cuadro Mando Despliegue CV"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 173
permission_parent_id: 233
module_id: 2
route: "/reporteCV"
legacy_controller: "cf_reportes_v/C_reporte_crecimiento_vertical"
legacy_view: "vf_reportes_v/v_reporte_crecimiento_vertical"
legacy_model: "mf_extractor/m_extractor"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-056"
participants:
  - "GERENTE DE OPERACIONES / DESPLIEGUE (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-REP-001"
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
  route: "/reporteCV"
  controller: "C_reporte_crecimiento_vertical"
  method: "reporteCV"
  permission_db_id: 173
  tables_read: ["planobra", "itemplan_cv"]
  views: ["v_crecimiento_vertical"]
---

# Flujo Oficial de Cuadro Mando Despliegue CV (`/reporteCV`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTECV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_reportes_v/C_reporte_crecimiento_vertical.php`  
> **Permiso ID:** `173` (`Reporte CV`, Padre: `233`, Módulo: `2`) | **Ruta:** `/reporteCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-056`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-REP-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma la consolidación analítica, monitoreo de indicadores clave de desempeño (KPIs) y trazabilidad multidimensional de obras del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola unificada `/reporteCV` (titulada en vista *REPORTE CRECIMIENTO VERTICAL*), la Gerencia de Operaciones, el Jefe de Despliegue y los Gestores de Red supervisan la distribución de proyectos por EECC y Jefatura Zonal a lo largo de las 5 macro-etapas del ciclo de vida constructivo: **Pdte. Acceso (Pre Registro), Diseno, En Obra, Ejecutado y Cancelado**.

El cuadro de mando provee dos capacidades operacionales nativas:
1. **Consolidación Matricial de Obras por Estado:** Agrupa en tiempo real la cantidad de Itemplans cruzando Contratista (`idEmpresaColab`), Jefatura (`jefatura`), Subproyecto (`idSubProyecto`) y Fase anual (`idFase`), calculando totales consolidados por columna y fila en la grilla `#data-table`.
2. **Exploración Drill-Down Detallada de Itemplans (`#modal_detalle`):** Al accionar cualquier cifra hipervinculada, el sistema recupera la lista de códigos de obra asociados y despliega la grilla modal `#tabla_detalle` con el detalle unitario: Itemplan, Nombre del Proyecto, Subproyecto, Zonal, EECC, Jefatura y Estado de Plan exacto.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gerente de Operaciones / Despliegue (ID: 92) | Jefe de Obra EECC (ID: 91) | Validador PQT (ID: 51) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Cuadro de Mando** | **A / R** | C | I | **S** (Valida Permiso DB 173 y renderiza grilla inicial) |
| **2. Filtrado Multicriterio de Indicadores** | **A / R** | C | I | **S** (Ejecuta consulta matricial agrupada por etapas del plan de obra) |
| **3. Consulta Drill-Down de Detalle** | **A / R** | **R** | I | **S** (Recupera obras unitarias y renderiza grilla modal pormenorizada) |
| **4. Exportación y Auditoría Gerencial** | **A / R** | I | I | **S** (Genera reportes tabulares para toma de decisiones) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe poseer una sesión activa y contar con el **Permiso DB ID: 173** (`Reporte CV`), dependiente del menú `C. Vertical` (**Nodo Padre DB: 233**), dentro del Módulo Paquetizado.
2. Para la ejecución de la consulta drill-down, el sistema configura preventivamente la capacidad de agregación de texto para evitar el truncamiento de listas masivas de códigos de obra.
3. La consulta de cartera se restringe estrictamente a obras del proyecto Cableado de Edificios (`idProyecto: 21`).

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Catálogo de Proyectos Involucrados
| ID Proyecto | Nombre Oficial del Proyecto | Rol en el Cuadro de Mando |
|---|---|---|
| **21** | **CABLEADO DE EDIFICIOS (CRECIMIENTO VERTICAL)** | Cartera de obras de verticalización en edificios multifamiliares y corporativos (MDU). |

#### Mapeo de Macro-Columnas de Reporte vs. Estados de Plan (`idEstadoPlan`)
El motor de reporte agrupa los estados de base de datos en 5 columnas gerenciales de control:
| Macro-Columna de Gestión | Estados del Itemplan Agrupados (`idEstadoPlan`) | Interpretación Operativa de Negocio |
|---|---|---|
| **Pdte. Acceso** | **Pre Registro (`8`)** | Solicitudes y predios prospectados pendientes de validación técnica preliminar y acceso. |
| **Diseno** | **Pre Diseño (`1`), Diseño (`2`), Diseño Ejecutado (`7`), Diseño Parcial (`11`)** | Obras en fase de elaboración, aprobación y revisión de ingeniería de detalle. |
| **En Obra** | **En Obra (`3`)** | Obras civiles y tendido vertical de cableado en ejecución física por la contrata. |
| **Ejecutado** | **Terminado (`4`), Pre Liquidado (`9`)** | Obras finalizadas físicamente y en proceso de cierre o liquidación de materiales/MO. |
| **Cancelado** | **Cancelado (`6`), Trunco (`10`)** | Obras abortadas o inviables por controversias edilicias, comerciales o técnicas. |

#### Catálogo de Filtros de Gestión
* **Empresas Colaboradoras (`empresacolab`):** Contratistas activas homologadas (`idEmpresacolab NOT IN (5,6,9,12)`).
* **Fases Operativas (`fase`):** Fases presupuestales anuales activas (`idFase != 1 AND estado = 1`).
* **Jefaturas Zonales (`central.jefatura`):** Cuencas territoriales operativas (Lima, Norte, Sur, Centro, etc.).
* **Subproyectos CV (`subproyecto`):** Subproyectos asociados a Crecimiento Vertical (`Parámetro de Catálogo`).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Consolidación y Filtrado Gerencial
1. **Acceso Inicial a la Consola:** El usuario accede al cuadro de mando. El backend valida la sesión activa y el Permiso DB `173`.
2. **Carga de Filtros Maestros:** Se inicializan los combos desplegables:
   - `#selectEECC`: Empresas Colaboradoras contratistas.
   - `#selectJefatura`: Jefaturas territoriales.
   - `#selectFase`: Fases anuales presupuestales.
   - `#selectSubProy`: Subproyectos de Crecimiento Vertical.
3. **Generación de la Grilla Inicial:** El sistema prepara los parámetros de sesión, ejecuta la consulta agregada y construye dinámicamente la grilla `#data-table` mostrando las cantidades agrupadas por EECC y Jefatura.
4. **Filtrado Dinámico:** El operador selecciona cualquier combinación de filtros y presiona *"Filtrar"*, ejecutando la consulta en el servidor para actualizar la matriz de indicadores consolidados en `#contTablaReporte`.

### Modalidad 2: Exploración Drill-Down a Detalle de Itemplans (`#modal_detalle`)
1. **Selección de Celda de Interés:** El usuario hace clic sobre cualquier cifra numérica hipervinculada en azul dentro de las columnas *Pdte. Acceso, Diseno, En Obra, Ejecutado o Cancelado*.
2. **Captura de Códigos de Obra:** La interfaz captura el atributo conteniendo la lista de obras agrupadas asociadas a la celda seleccionada.
3. **Petición de Desglose Drill-Down:** La plataforma transmite la lista de códigos de obra seleccionados al servidor.
4. **Consulta Unitaria y Consolidación:**
   - El servidor segmenta los códigos recibidos.
   - Consulta el maestro de obras (`planobra`) cruzando con central, zonal, subproyecto y estado de plan.
   - Construye la tabla `#tabla_detalle` con 7 columnas: `ITEMPLAN`, `PROYECTO`, `SUBPROY`, `ZONAL`, `EE.CC.`, `JEFATURA`, `ESTADO PLAN`.
5. **Despliegue Modal:** Abre la ventana emergente `#modal_detalle` desplegando la lista pormenorizada de obras con sus datos zonales, contrata y estado de plan traducido.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_ACCESO["Fase 1: Acceso y Carga del Tablero de Control"]
        A["🟢 Inicio: Acceso a Cuadro de Mando CV"] --> B["Validar Sesión y Permiso RBAC de Crecimiento Vertical"]
        B --> C["Cargar Filtros: EECC, Jefatura, Fase y Subproyecto (Proyecto 21)"]
        C --> D["Ajustar Capacidad de Agregación Textual de Obras"]
        D --> E["Consultar Cartera de Obras Agrupada por Etapas de Gestión"]
        E --> F["Renderizar Grilla Matricial de Indicadores (#data-table)"]
    end

    subgraph SUB_FILTRADO["Fase 2: Filtrado Multicriterio de Indicadores"]
        F --> G{"❓ ¿Operador aplica filtros de gestión?"}
        G -- Sí --> H["Seleccionar EECC, Jefatura, Fase o Subproyecto"]
        H --> I["Presionar Botón Filtrar para Actualizar Métricas"]
        I --> J["Re-ejecutar Consulta Matricial con Criterios Seleccionados"]
        J --> F
    end

    subgraph SUB_DRILLDOWN["Fase 3: Exploración Drill-Down a Obras Unitarias"]
        G -- "Explorar Detalle" --> K["Clic en Cifra Numérica Hipervinculada"]
        K --> L["Extraer Lista de Códigos de Obra Asociados"]
        L --> M["Solicitar Detalle Unitario de Obras Seleccionadas"]
        M --> N["Consultar Maestro de Obras con Datos Zonales y Contratistas"]
        N --> O["Construir Tabla de Detalle con 7 Atributos de Control"]
        O --> P["Desplegar Ventana Modal #modal_detalle con Grilla Drill-Down"]
    end

    F --> Q["🔴 Fin de Consulta de Indicadores"]
    P --> R["🔴 Fin de Auditoría Drill-Down"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gerente / Gestor Despliegue (ID: 92)
    participant UI as Consola Web (/reporteCV)
    participant Ctr as Controlador de Cuadro de Mando
    participant Extractor as Gestor de Métricas y Extracción
    participant DB as Base de Datos

    Gestor->>UI: 1. Accede a la consola de cuadro de mando
    UI->>Ctr: 2. Solicitar carga inicial del tablero
    Ctr->>Extractor: 3. Habilitar capacidad para concatenación masiva
    Extractor->>DB: 4. Configurar buffer de agregación en sesión
    Ctr->>Extractor: 5. Consultar matriz consolidada de obras de CV
    Extractor->>DB: 6. Recuperar obras de Proyecto 21 agrupadas por etapa y contratista
    DB-->>Extractor: 7. Retorna dataset consolidado con cantidades y códigos
    Extractor-->>Ctr: 8. Entrega matriz de obras agregadas
    Ctr->>Ctr: 9. Calcular totales por columna y generar tabla HTML
    Ctr-->>UI: 10. Renderiza cuadro de mando con grilla matricial

    alt Opción A: Filtrado Multicriterio
        Gestor->>UI: 11. Selecciona filtros y pulsa "Filtrar"
        UI->>Ctr: 12. Solicitar actualización de matriz con filtros
        Ctr->>Extractor: 13. Consultar matriz aplicando criterios de filtrado
        Extractor->>DB: 14. Ejecutar consulta filtrada en base de datos
        DB-->>Extractor: 15. Retorna dataset filtrado
        Ctr-->>UI: 16. Retorna matriz de indicadores actualizada
        UI-->>Gestor: 17. Refresca grilla con recálculo de métricas
    else Opción B: Drill-Down a Detalle de Obras
        Gestor->>UI: 18. Hace clic en cifra de obras (ej. "15 en En Obra")
        UI->>Ctr: 19. Solicitar desglose unitario de códigos asociados
        Ctr->>Extractor: 20. Extraer detalle de obras seleccionadas
        Extractor->>DB: 21. Recuperar datos de obras, zonales, contratas y estados
        DB-->>Extractor: 22. Retorna detalle de obras unitarias
        Ctr->>Ctr: 23. Generar grilla de detalle de 7 columnas
        Ctr-->>UI: 24. Retorna tabla detallada estructurada
        UI-->>Gestor: 25. Despliega ventana modal con la lista de obras
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Combo EECC** | `#selectEECC` | Dropdown Select2 | Catálogo `empresacolab` | Filtra por empresa colaboradora ejecutora. |
| **Combo Jefatura** | `#selectJefatura` | Dropdown Select2 | Catálogo `central.jefatura` | Filtra por cuenca territorial / jefatura zonal. |
| **Combo Fase** | `#selectFase` | Dropdown Select2 | Catálogo `fase` | Filtra por año o fase presupuestal del Itemplan. |
| **Combo Subproyecto** | `#selectSubProy` | Dropdown Select2 | Subproyectos `Parámetro de Catálogo` | Filtra por tipología de proyecto de Crecimiento Vertical. |
| **Botón Filtrar** | `button[onclick='filtrarTabla()']` | Botón Acción | `onclick="filtrarTabla()"` | Aplica los filtros de búsqueda seleccionados y actualiza la matriz de indicadores. |
| **Grilla Consolidada** | `#data-table` | Tabla Dinámica | Dataset de reporte | Matriz de EECC vs Jefatura con totales y enlaces drill-down. |
| **Enlaces Drill-Down** | `td a[data-arryip]` | Hipervínculo | `onclick="getDetalleItemPlans(this)"` | Contiene lista de Itemplans y dispara apertura de modal. |
| **Modal Detalle** | `#modal_detalle` | Ventana Modal | Bootstrap Modal | Contenedor emergente para visualización pormenorizada. |
| **Grilla de Detalle** | `#tabla_detalle` | Tabla Dinámica | Dataset de obras unitarias | Despliega 7 columnas con datos unitarios de cada obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario no detectada o expirada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Redirección obligatoria | Redirige automáticamente a pantalla de autenticación |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `Acceso restringido` | Seguridad / Autorización | Bloqueo de acceso | Redirige a inicio de sesión sin renderizar la consola |
| **Error al traer detalle drill-down** | `MSG-FIJ-056A` | `Fallo en consulta unitaria` | Validaciones / UI | Notificación warning | `"Hubo un error al traer el detalle"` |
| **Error en filtrado dinámico** | `MSG-FIJ-056B` | `Fallo en filtrado dinámico` | Backend / Base de Datos | Notificación error | `"Hubo problemas al filtrar los datos!!"` |
| **Desborde en concatenación de Itemplans** | `MSG-FIJ-056C` | `Capacidad de agregación excedida` | Base de Datos / Sesión | Prevención técnica | Ampliación preventiva del buffer de agregación en la sesión |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso al dashboard y a las operaciones de filtrado matricial y exploración drill-down requiere contar con el Permiso DB `173` (`Reporte CV`), dependiente de Crecimiento Vertical (**Nodo Padre DB: 233**).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La consola valida en cada petición la identidad de sesión activa (`usernameSession`).
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Toda la analítica de indicadores se restringe exclusivamente al proyecto **Cableado de Edificios / Crecimiento Vertical (Proyecto ID: 21)**.
* **`RN-REP-001` (Estandarización de Dashboards y Cuadros de Mando Operativos):**
  1. Los indicadores deben agruparse en las 5 etapas canónicas de ciclo de vida: *Pre Registro, Diseño, En Obra, Terminado/Liquidado y Cancelado*.
  2. Todo valor agregado numérico mayor a cero debe permitir drill-down interactivo hacia el listado nominal de expedientes.
  3. Las sumatorias de filas y columnas deben mantener paridad matemática total contra el universo de obras activas.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Tablero de Control y Monitoreo del Despliegue de Crecimiento Vertical [HU-FIJ-056]
* **Propósito Operativo:** Proveer una plataforma gerencial unificada para la supervisión cuantitativa y auditoría nominal de la cartera de obras de Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21), permitiendo la consolidación matricial en tiempo real cruzando Contratistas (EECC) y Jefaturas Zonales a lo largo de las 5 etapas del ciclo de vida constructivo (*Pdte. Acceso, Diseno, En Obra, Ejecutado y Cancelado*), con soporte para filtrado multicriterio dinámico y exploración drill-down interactiva hacia la grilla nominal de 7 atributos en ventana modal (`#modal_detalle`).
* **Criterios de Entrada:** Usuario autenticado con rol de Gerente de Operaciones / Despliegue, Jefe de Obra o Validador PQT y Permiso DB `173` (Padre `233`, Módulo `2`). Parámetros opcionales de filtrado: `#selectSubProy`, `#selectJefatura`, `#selectEECC`, `#selectFase`, o identificador de grupo de obras.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consolidación Matricial de Indicadores y Filtros Multicriterio:** Valida la sesión activa y el permiso RBAC `173`. Ajusta la capacidad de agregación de texto. Cruza relacionalmente las 5 etapas de gestión constructiva con los estados de plan de obra:
    * `Pdte. Acceso`: `Parámetro de Catálogo` (Pre Registro).
    * `Diseno`: estados operativos de obra: En Obra [3], Pre Liquidado [4], Terminado [9] o Aprobado [11] (Pre Diseño, Diseño, Diseño Ejecutado, Diseño Parcial).
    * `En Obra`: `Parámetro de Catálogo (En Obra)` (En Obra).
    * `Ejecutado`: estados operativos de obra: En Obra [3], Pre Liquidado [4], Terminado [9] o Aprobado [11] (Terminado, Pre Liquidado).
    * `Cancelado`: estados operativos de obra: En Obra [3], Pre Liquidado [4], Terminado [9] o Aprobado [11] (Cancelado, Trunco).
    Calcula totales acumulados por columna en el pie de tabla y genera los enlaces interactivos hacia el detalle.
  - **Eje 2: Exploración Drill-Down Granular a Detalle Unitario de Itemplans:** Al accionar un enlace de celda, recupera el conjunto de códigos de obra seleccionados y consulta el detalle en el maestro de obras. Construye la tabla `#tabla_detalle` con 7 columnas: `ITEMPLAN`, `PROYECTO`, `SUBPROY`, `ZONAL`, `EE.CC.`, `JEFATURA`, `ESTADO PLAN` y la inyecta en el contenedor modal `#contTablaDetItemPlan`, inicializando la vista tabular y abriendo `#modal_detalle`.
* **Resultado y Efecto de Negocio:** Visibilidad inmediata y fehaciente del avance del despliegue vertical a nivel nacional, facilitando la toma de decisiones presupuestales, la detección de cuellos de botella en diseño y la auditoría de cumplimiento contractual de las contratas.
* 📌 **Traza Legacy de Verificación:** Endpoints `GET /reporteCV`, `POST /getReportCVByFiltros` y `POST /getDetIPCVxJefa` en `controllers/cf_reportes_v/C_reporte_crecimiento_vertical.php`, vista `views/vf_reportes_v/v_reporte_crecimiento_vertical.php` y modelo `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comité Semanal de Despliegue de Red:** Provee los insumos cuantitativos oficiales para evaluar el cumplimiento de metas y penalizaciones por demoras a las contratas.
2. **Bandeja de Aprobación CV (`/bandejaAprobCV`):** Identifica cuellos de botella en la fase de diseño para agilizar autorizaciones.
3. **Gestión de Órdenes de Compra en SAP:** Permite priorizar la gestión presupuestal en las obras que se encuentran en fase de ejecución activa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Inicial de la Consola de Cuadro de Mando (Happy Path)
* **Dado que** un Gerente de Despliegue con Permiso DB `173` accede a la consola de cuadro de mando,
* **Cuando** el sistema valida la sesión activa,
* **Entonces** ajusta los parámetros de sesión, consulta la cartera de Crecimiento Vertical (Proyecto `21`) y despliega la grilla `#data-table` con las cantidades agrupadas por EECC y Jefatura junto a la fila de totales en el pie de tabla.

#### Escenario 2: Filtrado por Empresa Colaboradora y Fase
* **Dado que** el operador desea consultar únicamente las obras de la contrata `"COBRA"` para la fase `"2026"`,
* **Cuando** selecciona dichos valores en `#selectEECC` y `#selectFase` y presiona *"Filtrar"*,
* **Entonces** el sistema solicita la matriz filtrada, recupera el conjunto de datos y actualiza dinámicamente la grilla `#data-table` recalculando los totales.

#### Escenario 3: Consulta Drill-Down de Obras en Fase de Obra
* **Dado que** la celda correspondiente a la EECC `"LARI"` en Jefatura `"LIMA NORTE"` refleja `"8"` obras en la columna *En Obra*,
* **Cuando** el usuario hace clic sobre el enlace numérico,
* **Entonces** el sistema extrae los 8 códigos de obra, solicita el desglose unitario, construye la grilla `#tabla_detalle` y abre el modal `#modal_detalle` mostrando los 8 expedientes con su respectivo estado de plan `"EN OBRA"`.

#### Escenario 4: Control de Acceso por Sesión Expirada
* **Dado que** la sesión del operador ha caducado por inactividad,
* **Cuando** intenta acceder a la consola o solicitar una consulta de filtrado,
* **Entonces** el sistema captura la ausencia de sesión y redirige inmediatamente al usuario a la pantalla de autenticación.

---
