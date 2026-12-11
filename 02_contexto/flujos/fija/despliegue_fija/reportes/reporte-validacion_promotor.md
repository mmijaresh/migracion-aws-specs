---
flow_id: "FL-FIJ-RT-REPVALIDACIONPROMOTOR"
name: "Reporte de Antigüedad y Control de Validación por Promotor"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: null
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-256"
    - "HU-FIJ-257"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/repValidacionPromotor"
  permission_db_id: 388
  controller: "cf_reportes_v/C_reporte_validacion_promotor.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repValidacionPromotor.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Reporte de Antigüedad y Control de Validación por Promotor (`/repValidacionPromotor`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPVALIDACIONPROMOTOR`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_reportes_v/C_reporte_validacion_promotor.php`  
> **Permiso ID:** `388` (Hijo) | **Permiso Padre:** `239` (Reportes) | **Módulo:** `2` (Paquetizado)  
> **Ruta Principal:** `/repValidacionPromotor` | **Endpoints Hermanos:** `/getReporteValidacionPromotor`, `/getDetalleValidacionPromotor`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-256`, `HU-FIJ-257`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Revisión por Analista Funcional)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El módulo **Reporte de Validación Promotor** centraliza el control de gestión y la auditoría de antigüedad de las obras en estado de validación técnica de despliegue (`situacion = '3. DESPLIEGUE: VALIDACION DE OBRA'`, `estado_expediente = 'CON EXPEDIENTE N1'`, `tipo_solicitud = 'CAPEX'`).
Permite a la gerencia de operaciones y líderes de despliegue supervisar la concentración de volumen físico (cantidad de obras) y la valorización financiera acumulada en Mano de Obra (S/.) estratificada en 5 intervalos temporales de días calendario:
- **0 a 3 días:** Expedientes ingresados recientemente.
- **4 a 7 días:** Obras en flujo estándar de revisión técnica.
- **8 a 15 días:** Expedientes con advertencia de retención o demora.
- **16 a 30 días:** Obras en estado crítico de validación.
- **31 a más días:** Expedientes con desfase operativo severo que requieren escalamiento inmediato.

Asimismo, provee navegación drill-down interactiva hacia el modal `#modalDetCertPromotor` para auditar a nivel de Itemplan unitario las obras que componen cada celda de la matriz.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Validación / Promotor | Líder de Despliegue Fija | Auditoría / Control de Gestión | HubLean Core (Spring Boot / CodeIgniter) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso y Validación RBAC (`/repValidacionPromotor`)** | **A / R** | C | I | **S** (Valida Permiso DB 388, Padre 239) |
| **2. Carga y Filtro de Matriz Consolidada (`#tableReporte`)** | **A / R** | I | I | **S** (Consulta consolidada de obras por promotor) |
| **3. Inspección Drill-down de Detalle (`#modalDetCertPromotor`)** | **A / R** | C | I | **S** (Consulta de detalle unitario de expedientes) |
| **4. Exportación y Auditoría Operativa** | I | **A / R** | **A** | **S** (`log_movimiento_trazabilidad`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Negocio
1. **Autenticación Activa:** Disponer de credenciales válidas en sesión (`usernameSession`, `idPersonaSession`).
2. **Autorización RBAC:** Poseer asignado el Permiso DB `388` dentro del árbol de permisos de Reportes (`idModulo = 2`, `padre = 239`).
3. **Criterios Filtro de Población Base:**
   - `situacion = '3. DESPLIEGUE: VALIDACION DE OBRA'`
   - `estado_expediente = 'CON EXPEDIENTE N1'`
   - `tipo_solicitud = 'CAPEX'`
   - Costo unitario computado exclusivamente sobre partidas de Mano de Obra aprobadas (`planobra_po.flg_tipo_area = 2 AND planobra_po.estado_po IN (1, 4, 5)`).

### 2.2 Catálogo Dinámico de Asignación de Responsables por Proyecto
El backend clasifica algorítmicamente al Gestor Responsable en base a la tipología del proyecto y la empresa colaboradora:

| ID Proyecto | Proyecto / Subproyecto | Criterio de Asignación Adicional | Gestor Responsable Oficial Asignado |
|:---:|---|---|---|
| `21, 4, 8` | Crecimiento Vertical (21), Obra Pública (4), Redes de Transporte (8) | Todo subproyecto y contrata | **ALONSO CORNELIO** |
| `7` | Despliegue Fija FTTH (7) | Todo subproyecto | **KATHERINE ARBILDO** |
| `2` | Planta Externa Troncal (2) | Todo subproyecto | **VICTOR NORIEGA** |
| `43` | Proyectos B2B / Especiales (43) | Subproyecto MEGAPROYECTOS CV [ID: 621] | **ALONSO CORNELIO** |
| `43` | Proyectos B2B / Especiales (43) | Subproyectos ACERCAMIENTO DE FTT EN FTTH CON DISEÑO [ID: 691], EMPRESAS ADIC. OPEX [ID: 655] y EMPRESAS FO [ID: 571] | **VICTOR NORIEGA** |
| `3` | Planta Interna / Mantenimiento (3) | `idEmpresaColab IN (1, 2)` (COBRA, CAMPERU) AND `jefatura = 'LIMA'` | **CARLOS FLORES** |
| `3` | Planta Interna / Mantenimiento (3) | `idEmpresaColab NOT IN (1, 2)` (Provincias u otras EECC) | **VICTOR NORIEGA** |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Tablero Matriz y Exploración Drill-Down

```mermaid
flowchart TD
    subgraph INICIO["Fase 1: Acceso y Carga Inicial"]
        A["Usuario solicita ingreso al Reporte de Validación Promotor"] --> B{"¿Sesión iniciada y Permiso DB 388?"}
        B -- "No" --> C["Redirigir a Login con MSG-GLO-002"]
        B -- "Sí" --> D["Cargar Vista v_reporte_validacion_promotor"]
        D --> E["Renderizar Estructura de Tabla #tableReporte"]
    end

    subgraph MATRIZ["Fase 2: Consolidación y Consulta de Matriz"]
        E --> F["Solicitar Datos de Validación por Promotor"]
        F --> G["Consultar Matriz de Obras en Validación de Despliegue"]
        G --> H["Calcular Días Transcurridos desde Registro de Expediente"]
        H --> I["Agrupar por Proyecto, Promotor y Responsable Asignado"]
        I --> J["Totalizar Cantidades y Montos S/. por Rangos 0-3, 4-7, 8-15, 16-30, 31+"]
        J --> K["Calcular Fila Inferior TOTAL GENERAL"]
        K --> L["Desplegar Grilla con Enlaces Hipertextuales de Detalle"]
    end

    subgraph DRILLDOWN["Fase 3: Consulta Drill-Down Unitaria"]
        L --> M["Usuario pulsa enlace de celda getDetalle(this)"]
        M --> N["Definir Filtros: proyecto, promotor, responsable, origen (1..5)"]
        N --> O["Solicitar Desglose Unitario de Obras"]
        O --> P["Consultar Obras Asociadas al Rango y Responsable"]
        P --> Q["Renderizar Tabla #tableDetalle dentro de #modalDetCertPromotor"]
        Q --> R["Exhibir Detalle: Itemplan, Subproyecto, EECC, Estado y Costo Validado"]
    end
```

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph UI_PANEL["Consola de Navegación y Filtros"]
        A["Acceso /repValidacionPromotor"] --> B["Botón Actualizar (#btnBuscar)"]
        A --> C["Botón Exportar (#btnExcel - Inoperativo en Legacy por dependencia de arrayPEPGlob no provisto)"]
    end

    subgraph TABLA_MAESTRA["Matriz de Validación (#tableReporte)"]
        B --> D["Consultar Reporte Consolidado"]
        D --> E["Procesar Registros de lista_fija + planobra + planobra_po"]
        E --> F["Columnas de Encabezado: PROYECTO, PROMOTOR, RESPONSABLE"]
        F --> G["Subcolumnas por Rango: [0-3], [4-7], [8-15], [16-30], [31+]"]
        G --> H["Subtotales y Totales: TOTAL CANT y TOTAL GENERAL (S/.)"]
    end

    subgraph MODAL_DETALLE["Modal de Inspección Unitaria (#modalDetCertPromotor)"]
        H --> I["Click en Cantidad o Monto S/."]
        I --> J["Consultar Detalle de Obras por Promotor"]
        J --> K["Grid Unitario: #, PROMOTOR, RESPONSABLE, ITEMPLAN, PROYECTO, SUBPROYECTO, EECC, ESTADO, COSTO"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant U as Gestor / Promotor
    participant UI as Consola Web (/repValidacionPromotor)
    participant Ctrl as C_reporte_validacion_promotor
    participant Mdl as m_consulta
    participant BD as MySQL (PlanObra)

    U->>UI: Ingresa a Consola de Reporte de Validación
    UI->>Ctrl: Solicitar acceso a vista de reporte
    Ctrl->>Ctrl: Validar sesión y Permiso DB 388
    Ctrl->>UI: Renderiza vista base v_reporte_validacion_promotor

    UI->>Ctrl: Solicitar matriz consolidada de obras
    Ctrl->>Mdl: getReporteValidacionPromotor()
    Mdl->>BD: SELECT agregada sobre lista_fija, planobra, planobra_po, subproyecto, proyecto
    BD-->>Mdl: Dataset agrupado con sumatorias de volumen y costos
    Mdl-->>Ctrl: Retorna array de objetos
    Ctrl->>Ctrl: makeHTLMTablaConsulta(listaReporte)
    Ctrl-->>UI: Retorna estructura HTML de matriz (#tableReporte)
    UI->>U: Despliega matriz con 15 columnas y fila TOTAL GENERAL

    U->>UI: Pulsa celda numérica de rango (ej. 8-15 días)
    UI->>Ctrl: Solicitar detalle unitario de obras (proyecto, promotor, responsable, origen)
    Ctrl->>Mdl: getDetalleValidacionPromotor(proyecto, promotor, responsable, origen)
    Mdl->>BD: SELECT unitaria filtrada por HAVING responsable y rango dias_df
    BD-->>Mdl: Registros unitarios de obras
    Mdl-->>Ctrl: Retorna array de obras
    Ctrl->>Ctrl: makeHTLMTablaDetalle(...)
    Ctrl-->>UI: Retorna estructura HTML de detalle unitario (#tableDetalle)
    UI->>U: Abre modal #modalDetCertPromotor con el detalle a nivel Itemplan
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| Botón Filtrar | Botón Acción (`#btnBuscar`) | Invocación asíncrona | Dispara `filtrarTabla()`, consulta el modelo y repuebla `#tableReporte`. |
| Botón Exportar | Botón Acción (`#btnExcel`) | Inoperativo en Legacy | Presente en la vista física (`#btnExcel`), invoca `generarExcel()` hacia `getExcelRepSapMatPO` con variable global no provista (`arrayPEPGlob`). No cuenta con método exportador propio en `C_reporte_validacion_promotor.php`. |
| Tabla Matriz de Antigüedad | Grilla HTML (`#tableReporte`) | Consulta consolidada de obras en validación | Grilla de 15 columnas con triple cabecera combinada (Proyecto, Promotor, Responsable, Rangos [Cant, S/.], Totales). |
| Enlaces de Celda Drill-down | Hipervínculo Grilla (`<a>`) | Atributos `data-origen`, `data-proyecto`, `data-promotor`, `data-responsable` | Al hacer click invoca `getDetalle(this)`, abriendo el modal con el desglose exacto de obras. |
| Modal de Detalle Unitario | Modal Bootstrap (`#modalDetCertPromotor`) | Consulta de detalle unitario de obras | Contenedor emergente que aloja `#tableDetalle` con 9 columnas informativas por Itemplan. |
| Tabla Detalle Unitario | Grilla HTML (`#tableDetalle`) | Vista unitaria | Columnas: Nro, Promotor, Responsable, Itemplan, Proyecto, Subproyecto, EECC, Estado Plan, Costo Validado. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada** | `MSG-GLO-002` | `usernameSession == null` | Seguridad / TI | Redirección a login | "La sesión ha expirado, recargue la página." |
| **Acceso No Autorizado** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Auditoría | Redirección a login | "Acceso denegado: Usuario no cuenta con permisos suficientes." |
| **Fallo en Extracción Matriz** | `MSG-FIJ-VALPROM-01` | `getReporteValidacionPromotor() error` | Operaciones Fija | Retorno `error = 1` | "Error al consultar la matriz de validación por promotor." |
| **Fallo en Extracción Detalle** | `MSG-FIJ-VALPROM-02` | `getDetalleValidacionPromotor() error` | Operaciones Fija | Retorno `error = 1` | "Error al consultar el detalle de obras del promotor." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría y Trazabilidad Transaccional):** Toda consulta y acceso a los tableros de validación presupuestal debe verificar la identidad del usuario y registrarse en las bitácoras de auditoría del sistema.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** Ningún endpoint del controlador de reportes puede procesar datos si el usuario no posee una sesión válida y el permiso explícito en `permisosArbol`.
* **RN-FIJ-001 (Cálculo de Antigüedad y Costo en Validación de Obra):** La antigüedad de la obra en validación se calcula mediante la diferencia en días calendario entre la fecha actual del sistema y la fecha de registro del expediente (`DATEDIFF(NOW(), fecha_expediente)`). Solo se computan costos de partidas de Mano de Obra en órdenes de compra en estados válidos (`estado_po IN (1, 4, 5)`).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Tablero Matriz de Antigüedad de Validación (`HU-FIJ-256`)
* **Propósito Operativo:** Presentar a los líderes de operaciones la matriz consolidada de obras en validación clasificadas por proyecto, promotor, responsable y rangos de días, totalizando cantidades y valorizaciones contables en Soles.
* **Criterios de Entrada:** Acceso a `/repValidacionPromotor` con permiso DB `388`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Filtrar obras en situación `3. DESPLIEGUE: VALIDACION DE OBRA`, expediente `CON EXPEDIENTE N1` y tipo `CAPEX`.
  - Asignar responsable operativo en base a la matriz de reglas de proyecto/contrata.
  - Distribuir en 5 rangos: 0-3, 4-7, 8-15, 16-30 y 31+ días.
  - Calcular fila de totales generales verticales y horizontales.
* **Resultado y Efecto de Negocio:** Matriz interactiva de control visible con métricas de criticidad operativa.
* 📌 *Traza Legacy de Verificación:* Método `filtrarTabla()` en `C_reporte_validacion_promotor.php` y `getReporteValidacionPromotor()` en `m_consulta.php`.

#### Capacidad 2: Drill-Down de Detalle Unitario de Itemplans (`HU-FIJ-257`)
* **Propósito Operativo:** Permitir al auditor o gestor desplegar la lista detallada de expedientes unitarios (Itemplans) asociados a una celda específica de la matriz.
* **Criterios de Entrada:** Evento `onclick="getDetalle(this)"` con parámetros `proyecto`, `promotor`, `responsable` y código de rango `origen` (1 a 5).
* **Lógica de Decisión y Reglas de Negocio:**
  - Invocar endpoint `/getDetalleValidacionPromotor`.
  - Consultar en BD aplicando filtros exactos y evaluando la cláusula `HAVING` por responsable y rango de días.
  - Generar tabla HTML `#tableDetalle` con 9 columnas descriptivas.
* **Resultado y Efecto de Negocio:** Apertura de modal `#modalDetCertPromotor` con el padrón exacto de obras para gestión de desbloqueo.
* 📌 *Traza Legacy de Verificación:* Método `getDetalleValidacionPromotor()` en `C_reporte_validacion_promotor.php` y `getDetalleValidacionPromotor()` en `m_consulta.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las obras gestionadas en este tablero impactan directamente sobre la emisión de Actas de Validación N1, habilitando la posterior certificación contable de Mano de Obra, la liquidación en SAP y el cierre financiero de proyectos de planta externa.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - Consulta Matriz):**  
  *Dado que* el usuario dispone del Permiso DB `388` y existen obras pendientes en validación,  
  *cuando* accede a `/repValidacionPromotor` y pulsa `#btnBuscar`,  
  *entonces* el sistema retorna el código `EXIT_SUCCESS`, renderiza la tabla `#tableReporte` con los 5 rangos y calcula la sumatoria de totales de obras y montos.

* **Escenario Exitoso (Happy Path - Consulta Detalle Unitario):**  
  *Dado que* se visualiza la matriz con registros numéricos en la celda del rango 8-15 días,  
  *cuando* el usuario hace click sobre el número o monto de dicha celda,  
  *entonces* se abre el modal `#modalDetCertPromotor` mostrando la tabla unitaria con los Itemplans, contratistas y costos correspondientes a esa selección.

* **Escenario de Excepción (Acceso Denegado):**  
  *Dado que* un usuario sin Permiso DB `388` intenta invocar directamente el endpoint `/repValidacionPromotor`,  
  *cuando* el controlador evalúa `hasPermiso == false`,  
  *entonces* el sistema bloquea la renderización y redirige a la pantalla de login con `MSG-GLO-001`.
