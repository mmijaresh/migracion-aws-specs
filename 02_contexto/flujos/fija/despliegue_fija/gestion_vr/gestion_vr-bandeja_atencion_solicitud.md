---
flow_id: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
name: "Flujo Oficial de Proceso: Bandeja Atención Solicitud VR (getBandejaAtencionSolicitud)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "gestion_vr"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-215"
    - "HU-FIJ-216"
  antecessor_stories:
    - "HU-FIJ-219"
    - "HU-FIJ-220"
  successor_stories: []
legacy_trace:
  route: "getBandejaAtencionSolicitud"
  permission_db_id: 129
  parent_permission_id: 229
  controller: "controllers/cf_liquidacion/C_bandeja_atencion_solicitud_vr.php"
  view: "views/vf_liquidacion/v_bandeja_atencion_solicitud_vr.php"
  comment: "Bandeja de consulta y auditoría de estado de atención de solicitudes de Vale de Reserva"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
  - "RN-FIJ-028"
  - "RN-FIJ-035"
  - "RN-FIJ-073"
---

# Flujo Oficial de Proceso: Bandeja Atención Solicitud VR (`getBandejaAtencionSolicitud`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Denominación en Pantalla:** `ATENCIÓN DE SOLICITUD VR`  
> **Propósito Operativo:** Consola unificada de consulta, trazabilidad y auditoría de solicitudes de Vale de Reserva (VR), permitiendo a la Empresa Colaboradora (EECC) y a Integratel (TDP) verificar el estado consolidado de atención (`ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA`, `ATENCIÓN TOTAL`), la sincronización del robot RPA (`VR ROBOT`) y el detalle individualizado por material en modal de consulta.  
> **Ruta Canónica de Entrada:** `getBandejaAtencionSolicitud` (Permiso DB: `129` - Bandeja Atencion Solicitud, Permiso Padre: `229` - Gestión VR)  
> **Dominio:** Fija | **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Bounded Context:** `gestion_vr`  
> **Glosarios y Catálogos Relacionados:** [Solicitud Gestión VR](gestion_vr-solicitud_gestion_vr.md) | [Bandeja de Aprobación CAPEX](gestion_vr-bandeja_aprobacion.md) | [Catálogo Maestro de Perfiles y Permisos](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md) | [Glosario Dominio Fija](../../../../../01_glosario/dominios/fija.md) | [Reglas de Negocio Fija](../../../../../01_glosario/reglas_negocio/fija.md)

---

## 1. Identificación, Gobernanza RACI y Alcance del Módulo

### 1.1 Naturaleza Exclusiva de Consulta y Auditoría (Módulo Read-Only)
La **Bandeja Atención Solicitud VR (`getBandejaAtencionSolicitud`)** es un componente de arquitectura estrictamente de **consulta, seguimiento y trazabilidad**:
* **Cero Mutación de Datos:** El módulo **no permite aprobar, rechazar, editar ni anular registros**. Ningún botón ni acción dentro de esta pantalla ejecuta escrituras sobre base de datos.
* **Propósito Auditor:** Su objetivo exclusivo es brindar visibilidad simétrica y transparente tanto a las contratas como a la empresa operadora respecto al estado de atención de las solicitudes de Vale de Reserva emitidas en el módulo de [Solicitud VR](gestion_vr-solicitud_gestion_vr.md).

---

### 1.2 Roles con Acceso (Operación Dual EECC e Integratel)
A diferencia de las bandejas operativas transaccionales, este módulo cuenta con acceso compartido para dos familias de actores:
1. **Empresa Colaboradora (EECC):** Consulta el avance y respuesta de las solicitudes de materiales que emitió para sus obras, verificando si sus requerimientos fueron validados totalmente, atendidos parcialmente o rechazados, visualizando el motivo formal de rechazo en caso aplique.
2. **Gestor de Integratel (TDP):** Monitorea el flujo integral de atención logística, audita qué usuario gestor atendió la solicitud (`USUARIO VALIDACIÓN`), verifica la fecha de atención y supervisa la correcta asignación del Vale de Reserva para el robot RPA (`VR ROBOT`).

---

### 1.3 Matriz Oficial de Perfiles Activos con Acceso a `getBandejaAtencionSolicitud` (Permiso DB 129 - SSOT)
Conforme a la auditoría del Catálogo Maestro SSOT [`01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md`](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso `ID: 129` (`Bandeja Atencion Solicitud` / ruta `getBandejaAtencionSolicitud`) se encuentra habilitado para los siguientes **perfiles activos en producción**:

| ID Perfil | Nombre Oficial del Perfil / Rol RBAC | Familia / Dominio Funcional | Rol RACI | Alcance Operativo en `getBandejaAtencionSolicitud` | Scopes JWT Target (Spring Boot 3) |
|:---:|:---|:---|:---:|---|---|
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Territorio e Ingeniería PEX (EECC) | **I (Consulta EECC)** | Empresa Colaboradora. Consulta el estado de atención y detalle de materiales de las solicitudes vinculadas a sus obras asignadas. | `fija:vr:status:read`, `fija:materiales:read` |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX (TDP) | **I / A (Auditor TDP)** | Gestor de Integratel (TDP). Auditoría global de solicitudes VR, verificación de usuarios validadores y trazabilidad de atención. | `fija:vr:status:read`, `fija:materiales:read`, `fija:audit:read` |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX (TDP) | **S (Soporte Técnico)** | Soporte técnico zonal. Diagnóstico de solicitudes en quiebre o discrepancias entre cantidades solicitadas y finales. | `fija:vr:status:read`, `fija:support:manage` |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija y Móvil | **S (Soporte Despliegue)** | Monitoreo transversal de abastecimiento y revisión de sincronización con robot RPA. | `fija:vr:status:read`, `fija:support:manage` |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | **S (Super-Usuario Operativo)** | Soporte TI nivel 2. Auditoría técnica de tramas y trazabilidad de registros en `solicitud_vale_reserva`. | `fija:admin:soporte`, `fija:vr:status:read` |
| `4` | **`ADMINISTRADOR`** | Administración y Seguridad | **C (Gobierno Global)** | Control de gobernanza, auditoría global y parametrización de catálogos maestros. | `fija:admin:global`, `fija:system:audit` |
| `45` | **`CAP`** | Control y Auditoría Presupuestal | **C (Auditor Financiero)** | Consulta y conciliación de metrados aprobados para auditoría presupuestal y de liquidación. | `fija:presupuesto:read`, `fija:vr:status:read` |

---

### 1.4 Segregación de Funciones (SoD) y Control de Visibilidad por Tenencia
* **Filtro de Tenencia para EECC:** Los usuarios con perfil contratista (`TERRITORIO_INGENIERIA_CONTRATAS`) únicamente tienen visibilidad sobre solicitudes asociadas a su propia Empresa Colaboradora (`idEmpresaColabSession`).
* **Visibilidad Nacional para TDP:** Los perfiles de Integratel (TDP) pueden consultar la totalidad de solicitudes a nivel nacional o acotar su búsqueda aplicando los filtros de Jefatura y EECC.

---

## 2. Objetivo y Criterios de Determinación de Estados de Atención

### 2.1 Objetivo Funcional
Proveer una vista consolidada de seguimiento y auditoría para consultar el estado general de cada solicitud de Vale de Reserva y examinar el detalle granular de validación o rechazo de cada uno de sus materiales integrantes.

### 2.2 Matriz y Lógica de Estados Consolidados de Atención (`RN-FIJ-026`)
El estado global desplegado en la grilla principal sintetiza la evaluación individual de todos los ítems de materiales que componen la solicitud:

| Estado Consolidado | Condición Lógica de Determinación en Base de Datos | Significado Funcional |
|:---|:---|:---|
| **`ATENCIÓN PENDIENTE`** | $	ext{countPendientes} > 0$ | La solicitud cuenta con al menos un ítem de material que aún no ha sido evaluado por el analista logístico / validador. |
| **`ATENCIÓN PARCIAL`** | $	ext{countValidados} > 0 \land 	ext{countRechazados} > 0 \land 	ext{countPendientes} = 0$ | Todos los ítems fueron evaluados: una parte de los materiales fue aprobada y otra parte fue rechazada formalmente. |
| **`ATENCIÓN RECHAZADA`** | $	ext{countRechazados} > 0 \land 	ext{countValidados} = 0 \land 	ext{countPendientes} = 0$ | La totalidad de los materiales solicitados fue desestimada o rechazada en la evaluación técnica. |
| **`ATENCIÓN TOTAL`** | $	ext{countValidados} > 0 \land 	ext{countRechazados} = 0 \land 	ext{countPendientes} = 0$ | La totalidad de los materiales solicitados fue aprobada conforme y validada formalmente para despacho. |

---

### 2.3 Trazabilidad y Sincronización con Robot RPA (`VR ROBOT`)
El módulo incorpora visibilidad sobre la sincronización con el robot RPA:
* **`VR`:** Refleja el código de Vale de Reserva original de 7 dígitos numéricos asociado a la orden (`RN-FIJ-023`).
* **`VR ROBOT`:** Muestra el código correlativo de Vale de Reserva asignado o actualizado específicamente para la ejecución desatendida del robot RPA en SAP, certificando la trazabilidad entre el sistema comercial y el motor automatizado de compras.

---

## 3. Filtros Superiores de Búsqueda

El panel superior de control permite a los operadores delimitar la consulta mediante **6 criterios de búsqueda combinables** y un botón de ejecución:

| N° | Control de Filtro | Tipo de Control UI | Fuente de Datos / Opciones | Comportamiento y Regla de Negocio |
|:---:|:---|:---|:---|:---|
| **1** | **`Seleccionar Jefatura`** | Menú desplegable con buscador (`Select2`) | Catálogo maestro de Jefaturas territoriales SAP | Permite filtrar las solicitudes según la demarcación zonal responsable de la obra. |
| **2** | **`Seleccionar EECC`** | Menú desplegable con buscador (`Select2`) | Catálogo de Empresas Colaboradoras homologadas | Permite filtrar por la razón social de la contrata asignada (para EECC se fija automáticamente a su empresa). |
| **3** | **`Seleccionar FASE`** | Menú desplegable (`Select2`) | Catálogo de fases anuales operativas | Presenta por defecto el año operativo en curso (ej. `2026`). Permite seleccionar años históricos. |
| **4** | **`Seleccionar Tipo de Solicitud`** | Menú desplegable (`Select2`) | Opciones fijas de catálogo | Valores disponibles: `Adicionar`, `Devolucion`, `Modificar`. Permite acotar por la naturaleza del movimiento de materiales. |
| **5** | **`Seleccionar Estado Atencion`** | Menú desplegable (`Select2`) | Opciones consolidadas de atención | Valores disponibles: `Atencion Parcial`, `Atencion Pendiente`, `Atencion Rechazada`, `Atencion Total`. |
| **6** | **`ItemPlan`** | Campo de texto editable (`Input Text`) | 13 caracteres alfanuméricos | Permite buscar de forma puntual e inmediata las solicitudes vinculadas a una obra específica. |
| **7** | **Botón `"CONSULTAR"`** | Botón de Acción Principal | Disparador HTTP / AJAX | Ejecuta la consulta combinada y renderiza la grilla interactiva con los resultados coincidentes. **Regla Mandatoria de Filtrado Previo (`RN-FIJ-073`):** Exige obligatoriamente al menos un (1) filtro activo (`Jefatura`, `EECC`, `FASE`, `Tipo de Solicitud`, `Estado Atención` o `ItemPlan`). Si se presiona CONSULTAR sin filtros, el sistema no trae datos (`No data available in table` corroborado en `Filtros.png`) para proteger el motor de base de datos dada la alta volumetría de la tabla `solicitud_vale_reserva`. |

---

## 4. Estructura de la Grilla Principal (`getBandejaAtencionSolicitud`)

### 4.1 Controles de Cabecera y Tabla
La tabla principal integra herramientas operativas estándar:
* **Buscador Rápido Interno (`Buscar registros...`):** Caja de texto para filtrado reactivo instantáneo en tiempo real sobre todas las columnas de la tabla.
* **Selector de Paginación Configurable:** Menú desplegable con valor por defecto de **`15 Filas`** (ampliable a `30`, `45` o `Todo`).
* **Botones Utilitarios de Cabecera:**
  - **Imprimir:** Genera la vista para impresión física o PDF de la grilla.
  - **Pantalla Completa (Full Screen):** Maximiza el área de visualización.
  - **Exportar Excel (`.xlsx`):** Descarga la tabla en hoja de cálculo Excel.
  - **Exportar CSV (`.csv`):** Descarga los datos en formato de valores separados por coma.

---

### 4.2 Especificación Integral de Columnas de la Tabla Principal (12 Columnas)

| N° | Columna de la Grilla | Tipo de Dato | Valor / Ejemplo | Justificación y Regla de Negocio |
|:---:|:---|:---|:---|:---|
| **1** | **`ACCIÓN`** | Botón Interactivo | Ícono de inspección (lupa / documento) | **Disparador de Consulta:** Abre la ventana modal **`"CONSULTA"`** con el desglose granular de los materiales de la solicitud seleccionada. |
| **2** | **`ITEMPLAN`** | Alfanumérico | `26-9425212545` | Código identificador de la obra en PlanObra. |
| **3** | **`CODIGO`** | Alfanumérico | `201935988` | Código único correlativo de la solicitud de Vale de Reserva generado al registrarse. |
| **4** | **`VR`** | Numérico (7 dígitos) | `6023036` | Código original de Vale de Reserva de 7 dígitos asociado a la PTR (`RN-FIJ-023`). |
| **5** | **`VR ROBOT`** | Alfanumérico / Numérico | `6023036-R` (o código correlativo) | Código de Vale de Reserva asignado/actualizado para el procesamiento por el robot RPA. |
| **6** | **`JEFATURA`** | Alfanumérico | `LIMA`, `AREQUIPA`, `TRUJILLO` | Demarcación territorial zonal de la orden. |
| **7** | **`EECC`** | Alfanumérico | `DOMINION`, `COBRA`, `LARI` | Razón social de la Empresa Colaboradora asignada. |
| **8** | **`FASE`** | Alfanumérico | `2026` | Año operativo presupuestal de la obra. |
| **9** | **`TIPO`** | Texto | `ADICIONAR`, `DEVOLUCION`, `MODIFICAR` | Tipos de movimientos contenidos. Si la solicitud agrupó más de una operación, se listan **concatenados por coma** (ej. `ADICIONAR,MODIFICAR`). |
| **10** | **`FECHA ATENCIÓN`** | Fecha y Hora | `15/11/2026 14:32:10` | Marca temporal oficial en que el analista/validador ejecutó la atención de la solicitud. |
| **11** | **`USUARIO VALIDACIÓN`** | Alfanumérico | `JPEREZ`, `MLOPEZ` | Identificador o nombre del usuario gestor de Integratel (TDP) que evaluó y atendió la solicitud (`RN-FIJ-027`). |
| **12** | **`ESTADO`** | Texto | `ATENCIÓN TOTAL` | Estado consolidado de atención de la solicitud (`ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA`, `ATENCIÓN TOTAL`). |

---

## 5. Modal de Detalle "CONSULTA" (Auditoría Granular de Materiales)

### 5.1 Disparo y Estructura del Encabezado
1. **Disparador:** El operador (EECC o Integratel) presiona el botón interactivo de la columna **`ACCIÓN`** en la fila de la solicitud que desea auditar.
2. **Encabezado del Modal:** Se despliega una ventana modal interactiva con la siguiente cabecera visual y jerárquica:
   * **Título Principal:** **`"CONSULTA"`**
   * **Subtítulo Dinámico:** **`"Itemplan: [CÓDIGO_ITEMPLAN]"`** (ej. `Itemplan: 26-9425212545`), identificando de forma unívoca el expediente auditado.

---

### 5.2 Controles Internos del Modal
El modal dispone de un conjunto completo de herramientas de productividad idéntico al de la grilla principal:
* **Buscador Rápido:** Caja interactiva `"Buscar registros..."` para filtrar dinámicamente entre las partidas de materiales.
* **Selector de Filas:** Selector desplegable (`15 Filas` por defecto, `30`, `45`, `Todo`).
* **Botones Utilitarios:** Botón de **Imprimir**, botón de **Pantalla Completa (Full Screen)** y botones de exportación en **Excel (`.xlsx`)** y **CSV (`.csv`)**.
* **Botón Inferior `"Cerrar"`:** Cierra la ventana modal y retorna a la grilla principal sin modificar ningún estado.

---

### 5.3 Columnas de la Tabla Interna de Detalle (8 Columnas)

La grilla interna desglosa ítem por ítem los materiales que conformaron la solicitud, reflejando el veredicto individual de cada partida:

| N° | Columna del Modal | Tipo de Dato | Valor / Ejemplo | Descripción Funcional y Regla de Negocio |
|:---:|:---|:---|:---|:---|
| **1** | **`PTR`** | Alfanumérico | `2020-011301193` | Código identificador de la Petición de Trabajo / PO de materiales asociada. |
| **2** | **`CÓDIGO MATERIAL`** | Alfanumérico (SAP) | `10400000000` | Código de catálogo maestro SAP del material. |
| **3** | **`MATERIAL`** | Texto descriptivo | `CABLE FO ADSS 48 HILOS` | Descripción técnica normalizada del material. |
| **4** | **`CANTIDAD SOLICITADA`** | Numérico Decimal | `200.00` | Cantidad inicial o volumen original registrado para el material. |
| **5** | **`CANTIDAD FINAL`** | Numérico Decimal | `250.00` | Cantidad resultante tras la operación de adición, devolución o modificación solicitada. |
| **6** | **`TIPO SOLICITUD`** | Texto | `ADICIONAR`, `DEVOLUCION`, `MODIFICAR` | Movimiento específico correspondiente al ítem individual. |
| **7** | **`DESCRIPCIÓN`** | Texto (Solo lectura) | Motivo de rechazo o notas | Campo informativo que muestra el **sustento, motivo técnico o justificación ingresada por el validador en caso de que el ítem haya sido rechazado**. En ítems validados permanece vacío o muestra comentarios de conformidad (`RN-FIJ-027`). |
| **8** | **`VALIDADO`** | Texto (Estado individual) | `VALIDADO`, `PENDIENTE`, `RECHAZADO` | **Veredicto individual del material:** `VALIDADO` (movimiento formalmente aprobado), `PENDIENTE` (en espera de evaluación), `RECHAZADO` (movimiento denegado, complementado obligatoriamente por la columna `DESCRIPCIÓN`). |

---

## 6. Diagramas del Proceso (Mermaid Nativo)

### 6.1 Diagrama de Navegación y Flujo Operativo (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph G1 ["1. Acceso y Filtrado en Bandeja de Atención"]
        A(["🟢 Inicio: Acceso a /getBandejaAtencionSolicitud"]) --> rbac{"¿Cuenta con Permiso DB 129?"}
        rbac -- "No" --> blk_auth["🔴 Bloqueo RBAC: Redirección a Login"]
        rbac -- "Sí" --> chk_actor{"¿Tipo de Actor?"}
        chk_actor -- "EECC" --> filter_eecc["🔒 Aplicar filtro estricto por EECC asignada"]
        chk_actor -- "Integratel TDP" --> filter_tdp["🌐 Acceso a filtros de Jefatura y EECC nacional"]
        filter_eecc --> set_filters["🔍 Ajustar Filtros: Jefatura, EECC, Fase, Tipo, Estado, Itemplan"]
        filter_tdp --> set_filters
        set_filters --> click_consult["⚡ Clic en Botón CONSULTAR"]
        click_consult --> exec_query["📡 Consultar dataset en solicitud_vale_reserva"]
        exec_query --> render_grid["📊 Renderizar Grilla Principal (12 columnas con VR ROBOT)"]
    end

    subgraph G2 ["2. Apertura y Navegación en Modal de Consulta"]
        render_grid --> click_action["🔍 Clic en Botón de Columna ACCIÓN"]
        click_action --> open_modal["🪟 Desplegar Modal CONSULTA con subtítulo Itemplan"]
        open_modal --> fetch_detail["📦 Cargar partidas individuales de materiales en tabla interna"]
        fetch_detail --> render_items["📋 Renderizar Tabla Interna de Materiales (9 columnas)"]
        render_items --> inspect_items{"¿Evaluar Veredicto de Partida?"}
        inspect_items -- "VALIDADO" --> view_ok["✅ Movimiento Aprobado (Cant. Final confirmada)"]
        inspect_items -- "PENDIENTE" --> view_wait["⏳ Movimiento en espera de validación logística"]
        inspect_items -- "RECHAZADO" --> view_rej["❌ Movimiento Denegado + Leer justificación en DESCRIPCIÓN"]
    end

    subgraph G3 ["3. Controles Utilitarios y Cierre"]
        view_ok --> tools_modal["🖨️ Imprimir / Full Screen / Exportar Excel y CSV"]
        view_wait --> tools_modal
        view_rej --> tools_modal
        tools_modal --> click_close["❌ Clic en Botón Cerrar del Modal"]
        click_close --> render_grid
        render_grid --> end_flow(["🔴 Fin de la Consulta"])
        blk_auth --> end_flow
    end
```

---

### 6.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as EECC / Gestor TDP
    participant UI as Consola Web (/getBandejaAtencionSolicitud - Angular 18)
    participant GW as API Gateway / Auth (Spring Boot 3)
    participant Svc as Servicio Consulta VR
    participant DB as Repositorio BD (Aurora PostgreSQL)

    Operador->>UI: 1. Ingresa a /getBandejaAtencionSolicitud
    UI->>GW: 2. GET /api/v1/fija/gestion-vr/atencion-solicitudes/filtros
    GW->>GW: 3. Validar Permiso DB 129 y Scopes JWT (fija:vr:status:read)
    GW->>Svc: 4. Cargar catálogos maestros de filtros
    Svc->>DB: 5. Consultar Jefaturas, EECC, Fases y Tipos
    DB-->>Svc: 6. Retorna listas maestras
    Svc-->>UI: 7. Renderizar cabecera de filtros (Fase por defecto 2026)

    Operador->>UI: 8. Ajusta criterios de búsqueda y presiona CONSULTAR
    UI->>GW: 9. POST /api/v1/fija/gestion-vr/atencion-solicitudes/consultar (payload filtros)
    GW->>Svc: 10. Procesar consulta agregada de solicitudes
    Svc->>DB: 11. SELECT con sumas condicionales y cálculo de estado global
    DB-->>Svc: 12. Retorna dataset de solicitudes consolidadas
    Svc-->>UI: 13. Renderiza grilla principal de 12 columnas (VR, VR ROBOT, ESTADO, etc.)

    Operador->>UI: 14. Clic en botón interactivo de columna ACCIÓN
    UI->>GW: 15. GET /api/v1/fija/gestion-vr/atencion-solicitudes/{codigo_solicitud}/materiales
    GW->>Svc: 16. Consultar detalle de partidas y auditoría
    Svc->>DB: 17. SELECT partidas de materiales, cantidades, tipo y log_solicitud_vr
    DB-->>Svc: 18. Retorna detalle de ítems y motivos de rechazo
    Svc-->>UI: 19. HTTP 200 OK (dataset partidas)
    UI->>UI: 20. Despliega Modal "CONSULTA" (Itemplan: [CÓDIGO]) con grilla de 9 columnas
    Note over Operador,UI: El operador audita cantidades, veredicto (VALIDADO/RECHAZADO) y columna DESCRIPCIÓN
    Operador->>UI: 21. Clic en botón "Cerrar" del modal
    UI->>UI: 22. Cierra ventana modal y retorna a la grilla principal
```

---

### 6.3 Desglose de Capacidades y Mapeo a Historias de Usuario (Jira Child Stories)

A partir de la descomposición nuclear del flujo `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD` conforme a los estándares IEEE 29148 e INVEST, se formalizan las siguientes **2 Historias de Usuario atómicas**, gestionadas en `04_borradores/` y catalogadas en `matriz_fija.csv`:

| ID Historia | Capacidad Operativa Atómica | Alcance y Responsabilidad Funcional | Tipo de Flujo | Estado |
|:---:|---|---|---|:---:|
| **`HU-FIJ-215`** | **Consulta y Filtrado Multicriterio en Bandeja Atención Solicitud VR** | Acceso dual regulado (EECC e Integratel TDP bajo Permiso DB 129 / `fija:vr:status:read`), panel de 6 filtros superiores con fase actual `2026` por defecto, grilla interactiva de 12 columnas (VR de 7 dígitos, VR ROBOT, tipos concatenados por coma, estados consolidados de atención y traza de usuario validador) con buscador rápido, paginación configurable y utilitarios de exportación e impresión. | Frontend / Operativo | `Draft` |
| **`HU-FIJ-216`** | **Modal de Consulta y Auditoría Granular de Materiales por Solicitud VR** | Acción de fila (`btnConsultarDetalle`): despliegue de modal `mdlConsultaDetalle` con subtítulo dinámico del ItemPlan, tabla interna de 9 columnas de partidas de materiales (incluyendo `CÓDIGO` de solicitud), veredictos individuales (`VALIDADO`, `PENDIENTE`, `RECHAZADO`), exposición obligatoria del sustento técnico en columna `DESCRIPCIÓN` ante ítems rechazados, utilitarios de exportación independientes y cierre limpio sin mutación de datos. | Frontend / Operativo | `Draft` |

---

## 7. Reglas de Negocio Vinculadas y Catálogo Oficial de Mensajes (SSOT)

### 7.1 Reglas de Negocio Aplicables
* **`RN-GLO-001` (Inmutabilidad de Identificadores):** Los códigos de ItemPlan, PTR/PO, Código de Solicitud y Vale de Reserva son inmutables durante la consulta.
* **`RN-GLO-002` (Autorización RBAC y Segregación SoD):** Acceso regulado bajo Permiso DB `129`. La EECC accede con alcance acotado a sus órdenes; Integratel accede con alcance global de auditoría. Módulo 100% de lectura sin permisos de mutación.
* **`RN-FIJ-023` (Formato Oficial de Vale de Reserva):** El código VR desplegado cumple obligatoriamente con la máscara numérica de exactamente 7 dígitos.
* **`RN-FIJ-026` (Determinación Dinámica del Estado de Atención):** El estado global de la solicitud se calcula en base a la completitud de evaluación de sus partidas: `ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA` o `ATENCIÓN TOTAL`.
* **`RN-FIJ-027` (Trazabilidad y Sustento de Rechazo):** Toda partida evaluada como `RECHAZADO` debe conservar obligatoriamente en `DESCRIPCIÓN` el motivo registrado por el validador, así como la identificación en grilla principal de `USUARIO VALIDACIÓN` y `FECHA ATENCIÓN`.
* **`RN-FIJ-028` (Trazabilidad de Robot RPA):** El sistema mantiene la trazabilidad del código asignado al componente automatizado mediante la columna `VR ROBOT`.
* **`RN-FIJ-035` (Concatenación de Tipos de Movimiento Múltiples):** Cuando una solicitud agrupa más de un tipo de operación sobre materiales, la columna `TIPO` presenta los valores concatenados por coma (ej. `ADICIONAR,MODIFICAR`).
* **`RN-FIJ-073` (Obligatoriedad de Criterio de Filtrado en Consulta):** Para ejecutar la consulta sobre la bandeja de atención de solicitudes VR es mandatorio aplicar al menos un (1) filtro de búsqueda (Jefatura, EECC, Fase, Tipo de Solicitud, Estado de Atención o ItemPlan). Si se presiona CONSULTAR sin filtros, el sistema no trae datos. Esta medida es mandatoria debido a la alta volumetría de la tabla `solicitud_vale_reserva` y la complejidad de sus queries de unión, previniendo sobrecargas de base de datos y consultas masivas no acotadas.

---

### 7.2 Catálogo Oficial de Mensajes de Interfaz (SSOT)

| Código Mensaje | Tipo | Texto Literal en Interfaz | Condición de Disparo |
|:---:|:---:|:---|:---|
| **`MSG-FIJ-621`** | Bloqueo | `"Su sesión ha caducado, actualizar la página"` | Expiración del token JWT de sesión. |
| **`MSG-FIJ-622`** | Seguridad | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Atención de Solicitudes VR."` | Intento de acceso sin Permiso DB `129`. |
| **`MSG-FIJ-623`** | Informativo | `"No se encontraron registros para los criterios de búsqueda seleccionados."` | Búsqueda filtrada sin coincidencias en base de datos. |
| **`MSG-FIJ-624`** | Informativo | `"CHECK RPA PENDIENTE"` | Alerta técnica cuando las partidas de la solicitud aún están pendientes de procesar por el robot RPA. |
| **`MSG-FIJ-625`** | Informativo | `"RPA 100%"` | Notificación de conformidad técnica cuando todas las partidas han sido transmitidas al robot RPA. |
| **`MSG-FIJ-626`** | Error | `"Error al cargar el detalle de materiales de la solicitud."` | Falla técnica al consultar las partidas para el modal de consulta. |

---

## 8. Criterios de Aceptación para Historias de Usuario (INVEST - Formato Gherkin)

### Escenario 1: Consulta Multidimensional Filtrada por Jefatura, EECC, Fase y Estado
```gherkin
@consulta @filtros @grilla_principal
Escenario: Búsqueda de solicitudes de VR aplicando filtros combinados
  Dado que un usuario autorizado (EECC o Integratel) accede a "/getBandejaAtencionSolicitud" con Permiso DB 129
  Cuando selecciona criterios en "Seleccionar Jefatura", "Seleccionar EECC", "Seleccionar FASE" (2026), "Seleccionar Tipo de Solicitud" y "Seleccionar Estado Atencion"
  Y presiona el botón "CONSULTAR"
  Entonces el sistema ejecuta la consulta y despliega la grilla principal de 12 columnas
  Y presenta el estado consolidado ("ATENCIÓN PENDIENTE", "ATENCIÓN PARCIAL", "ATENCIÓN RECHAZADA", "ATENCIÓN TOTAL")
  Y muestra el código de 7 dígitos en "VR" y el código asignado en "VR ROBOT"
  Y si una solicitud tiene múltiples movimientos, la columna "TIPO" los muestra concatenados por coma.
```

### Escenario 2: Búsqueda Puntual por Código de ItemPlan
```gherkin
@consulta @busqueda_itemplan
Escenario: Localización inmediata de solicitudes por código de obra
  Dado que el operador se encuentra en la bandeja de atención de solicitudes
  Cuando ingresa un código de ItemPlan válido en el campo "ItemPlan" y presiona "CONSULTAR"
  Entonces el sistema acota el resultado y despliega exclusivamente las solicitudes asociadas a dicha obra
  Y detalla la fecha y hora de atención junto con el usuario validador correspondiente.
```

### Escenario 3: Apertura de Modal "CONSULTA" y Desglose de Materiales por Solicitud
```gherkin
@modal @detalle_consulta @materiales
Escenario: Inspección granular de partidas de materiales en ventana emergente
  Dado que se listan solicitudes en la grilla principal
  Cuando el usuario hace clic en el botón de la columna "ACCIÓN" de una solicitud específica
  Entonces se despliega la ventana modal con el título "CONSULTA" y el subtítulo "Itemplan: [CÓDIGO_ITEMPLAN]"
  Y muestra la tabla interna de detalle compuesta exactamente por las 9 columnas oficiales:
    | Columna | Descripción |
    | PTR | Código de la PO asociada |
    | CÓDIGO | Código correlativo de la solicitud de VR |
    | CÓDIGO MATERIAL | Código SAP del material |
    | MATERIAL | Descripción técnica |
    | CANTIDAD SOLICITADA | Cantidad inicial registrada |
    | CANTIDAD FINAL | Cantidad resultante de la solicitud |
    | TIPO SOLICITUD | Movimiento específico (ADICIONAR, DEVOLUCION, MODIFICAR) |
    | DESCRIPCIÓN | Motivo de rechazo o notas de auditoría |
    | VALIDADO | Veredicto individual (VALIDADO, PENDIENTE, RECHAZADO) |
```

### Escenario 4: Auditoría de Ítems Rechazados y Justificación en DESCRIPCIÓN
```gherkin
@auditoria @items_rechazados @motivo_rechazo
Escenario: Visualización del motivo técnico de rechazo en materiales denegados
  Dado que el usuario visualiza el modal "CONSULTA" de una solicitud con atención parcial o rechazada
  Cuando identifica un material con valor "RECHAZADO" en la columna "VALIDADO"
  Entonces la columna "DESCRIPCIÓN" refleja de forma visible y en solo lectura el sustento o justificación ingresada por el validador
  Y el usuario puede cerrar el modal pulsando el botón inferior "Cerrar" retornando a la grilla sin cambios.
```

### Escenario 5: Exportación de Datos en Formatos Excel y CSV
```gherkin
@exportacion @reportes @excel_csv
Escenario: Descarga de información en hoja de cálculo y archivo delimitado
  Dado que el usuario se encuentra en la grilla principal o dentro del modal "CONSULTA"
  Cuando hace clic en los botones utilitarios de exportación "Excel (.xlsx)" o "CSV (.csv)"
  Entonces el sistema genera y descarga automáticamente el archivo con la totalidad de registros visibles para conciliación y auditoría externa.
```

---

## 9. Historial de Control de Cambios y Versionado

| Versión | Fecha | Autor / Equipo | Naturaleza del Cambio y Justificación |
|:---:|:---:|:---:|---|
| **1.0.0** | 2026-11-05 | Equipo de Arquitectura | Borrador inicial del flujo heredado sobre ruta `/getBandejaAtencionSolicitud`. |
| **2.0.0** | 2026-11-18 | Equipo de Arquitectura & Antigravity | Reestructuración integral y normalización a estándar oficial TO BE: (1) Formalización de acceso dual (EECC e Integratel TDP) y naturaleza estrictamente read-only (consulta y auditoría sin mutación de datos); (2) Definición formal de la lógica de determinación de estados consolidados de atención (Pendiente, Parcial, Rechazada, Total); (3) Especificación completa de los 6 filtros superiores con fase actual 2026 por defecto; (4) Grilla principal de 12 columnas incluyendo VR de 7 dígitos, VR ROBOT y concatenación de tipos múltiples; (5) Especificación exhaustiva del modal CONSULTA con subtítulo Itemplan, tabla interna de 9 columnas (incorporando CÓDIGO de solicitud), estados individuales (VALIDADO, PENDIENTE, RECHAZADO) y justificación en DESCRIPCIÓN; (6) Incorporación de diagramas nativos Mermaid (Flowchart y Sequence) y matriz RBAC DB 129. |
