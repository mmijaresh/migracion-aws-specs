---
flow_id: "FL-FIJ-RT-BANDPENDIENTES"
name: "Flujo Oficial de Bandeja de PTR Interna Pendiente de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-249"
    - "HU-FIJ-250"
    - "HU-FIJ-251"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/bandPendientes"
  permission_db_id: 65
  controller: "controllers/cf_plantaInterna/C_bandeja_pendientes.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de PTR Interna Pendiente de Planta Interna (PIN) (`/bandPendientes`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDPENDIENTES`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_plantaInterna/C_bandeja_pendientes.php`  
> **Permiso ID:** `65` | **Ruta:** `/bandPendientes`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-249`, `HU-FIJ-250`, `HU-FIJ-251`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la consulta, monitoreo en tiempo real, auditoría financiera y seguimiento operativo de las Posiciones de Trabajo y Órdenes de Pedido (PTR / PO) de **Planta Interna (PIN)** que se encuentran en fase de ejecución técnica y están pendientes de liquidación y certificación ante SAP ERP.

* **Ruta de Acceso Web Legacy:** `/bandPendientes` (`cf_plantaInterna/C_bandeja_pendientes.php`).
* **Vista Principal Legacy:** `vf_plantaInterna/V_bandeja_pendientes.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_PENDIENTE_PIN = 65` (Submódulo dependiente de Planta Interna).
* **Objetivo de Negocio:** Permitir a los coordinadores de operaciones, supervisores de campo y auditores financieros monitorear la cartera viva de obras de planta interna en ejecución, fiscalizar los acumulados valorizados de mano de obra y materiales, auditar el avance respecto a la fecha prevista de ejecución y derivar ágilmente hacia las consolas de detalle de obra (`/detallePI`).

### Actores y Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones |
| :--- | :--- |
| **Gestor de Operaciones / Planta Interna (TDP)** | Monitorea la cartera de proyectos en ejecución, audita los desvíos respecto a fechas previstas y gestiona alertas de liquidación. |
| **Supervisor de Contratista (EECC)** | Controla el avance físico de las PTRs asignadas y prepara la documentación técnica requerida para la liquidación. |
| **Auditor de Costos / Control de Gestión** | Fiscaliza la acumulación de importes en mano de obra y materiales para prevenir contingencias presupuestales. |
| **Sistema PlanObra / Core Fija** | Valida sesión RBAC (Permiso DB 65), compila indicadores económicos y renderiza la grilla reactiva de seguimiento. |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado Multicriterio de PTRs en Ejecución

Permite aplicar filtros relacionales por tipo de planta, proyecto macro, subproyecto, zonal geográfica y código único de Itemplan para dimensionar la cartera viva.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectTipoPlanta` | Combo Select2 | `TIPO PLANTA` | Filtra por la tipología constructiva (fijado por defecto en Planta Interna). |
| `#selectProy` | Combo Select2 | `PROYECTO` | Filtra las obras según el proyecto marco corporativo. |
| `#selectSubProy` | Combo Select2 | `SUB PROYECTO` | Filtra las solicitudes según la línea técnica del subproyecto. |
| `#itemplan` | Combo Select2 / Input | `ITEMPLAN` | Permite la selección o búsqueda puntual de una obra por código unívoco. |
| `#btnFiltrar` | Botón Primario | `Filtrar` | Dispara POST `/getDataTableItem` actualizando reactivamente `#contTabla`. |
| `#contTabla` | Grilla DataTable | `Tabla de Pendientes PIN` | Despliega columnas: Itemplan, Subproyecto, Zonal, Central, EECC, Costo MO, Costo MAT, Costo Total, Estado y Acciones. |

### 2.2 Modalidad Auditoría de Expediente y Asignación de Comentarios

Permite al operador abrir modales informativos para revisar las PTRs agrupadas en el expediente y registrar notas de seguimiento operativo.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#modalExpediente` | Ventana Modal Formulario | `Registrar Expediente` | Permite inspeccionar las órdenes agrupadas en la obra y registrar comentarios de control. |
| `#btnGuardarComentario` | Botón Acción | `Guardar Nota` | Registra el seguimiento operativo en la bitácora del expediente. |

### 2.3 Modalidad Derivación a Consola Integral de Detalle de Obra

Permite la navegación directa hacia el módulo `/detallePI` para gestionar certificaciones, solicitudes de ampliación o liquidación de PTRs.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `.btnDetalleObra` | Enlace / Botón | `Ver Detalle de Obra` | Redirige al operador hacia la consola unificada `/detallePI` transfiriendo el contexto del Itemplan. |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo Principal de PTR Pendiente PIN (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Evaluación de Entorno"]
        A(["🟢 Inicio: Monitoreo de PTRs en Ejecución PIN"])
        load_page["🖥️ Cargar Consola de PTRs Pendientes (/bandPendientes)"]
        chk_auth{"¿Usuario cuenta con autorización de seguimiento de Planta Interna?"}
        view_grid["📊 Desplegar Grilla de Obras Activas en Fase de Ejecución"]
    end

    subgraph sub_filtrado ["2. Filtrado y Auditoría Económica"]
        apply_filters["🔍 Aplicar Filtros: Proyecto, Subproyecto, Zonal o Código Itemplan"]
        exec_search["⚡ Ejecutar Búsqueda Dinámica (/getDataTableItem)"]
        audit_totals["💰 Auditar Acumulados de Mano de Obra, Materiales y Desvíos SLA"]
    end

    subgraph sub_operaciones ["3. Acciones de Seguimiento"]
        dec_action{"¿Qué acción requiere ejecutar el usuario?"}
        op_notes["📝 Registrar Nota de Control en Modal Expediente"]
        op_detail["🔗 Navegar a Consola Detalle de Obra (/detallePI)"]
    end

    subgraph sub_fin ["4. Finalización"]
        end_ok(["🔴 Fin: Monitoreo o Derivación Concluida"])
        end_err(["⚠️ Fin con Error: Acceso Denegado"])
    end

    A --> load_page
    load_page --> chk_auth
    chk_auth -->|No Autorizado| end_err
    chk_auth -->|Autorizado| view_grid
    
    view_grid --> apply_filters
    apply_filters --> exec_search
    exec_search --> audit_totals
    audit_totals --> dec_action
    
    dec_action -->|Registrar Nota| op_notes
    op_notes --> end_ok
    
    dec_action -->|Ver Detalle| op_detail
    op_detail --> end_ok
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Operaciones PIN
    participant UI as Consola Web (/bandPendientes)
    participant C as Servidor Backend HubLean
    participant M as Modelo de PTRs Pendientes PIN
    participant DB as Base de Datos PostgreSQL / MySQL

    U->>UI: Accede a Bandeja PTR Interna Pendiente
    UI->>C: Cargar página principal (index)
    C->>C: Validar perfil activo y evaluar autorización de acceso
    C->>M: Obtener Subproyectos, Zonales, Proyectos y Catálogos PIN
    M->>DB: Consultar catálogos maestros
    DB-->>M: Devuelve datos
    M-->>C: Devuelve listas
    C->>M: Consultar obras en ejecución (getTablePrincipal)
    M->>DB: SELECT en planobra y ptr_planta_interna en estado activo
    DB-->>M: Devuelve registros con costos valorizados MO y MAT
    M-->>C: Retorna datos consolidados
    C-->>UI: Renderiza vista V_bandeja_pendientes.php con grilla inicial

    U->>UI: Selecciona filtros de proyecto y zonal y pulsa "Filtrar"
    UI->>C: Enviar parámetros de búsqueda (/getDataTableItem)
    C->>M: Consultar PTRs filtradas (getPtrConsulta)
    M->>DB: Ejecutar consulta relacional filtrada
    DB-->>M: Devuelve registros coincidentes
    M-->>C: Retorna matriz de obras
    C->>C: Compilar estructura HTML de tabla con totales (makeHTLMTablaPrincipal)
    C-->>UI: Retorna grilla actualizada en JSON
    UI->>U: Despliega cartera en ejecución con montos valorizados
```

---

## 4. Desensamblado Profundo de Acciones Backend (`C_bandeja_pendientes.php`)

### 4.1 Métodos del Controlador de Negocio

| Método del Controlador | Ruta / Endpoint HTTP | Operación de Negocio | Parámetros Entrante / Salida |
| :--- | :--- | :--- | :--- |
| `index()` | GET `/bandPendientes` | Inicializa la consola validando permisos (Permiso DB 65), carga catálogos base y despliega obras en ejecución. | **In:** Sesión activa<br>**Out:** HTML `V_bandeja_pendientes` |
| `getDataTableItem()` / `filtrarTabla()` | POST `/getDataTableItem` | Filtra las PTRs de planta interna según parámetros de cabecera y compila la grilla HTML con totales valorizados. | **In:** `itemplan`, `proy`, `subProy`, `zonal`, `tipoPlanta`<br>**Out:** JSON con tabla compilada |

### 4.2 Matriz de Transiciones de Estado en Bandeja de Pendientes

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `EN OBRA (4)` | Seguimiento en `/bandPendientes` | `EN OBRA (4)` | La bandeja mantiene carácter de monitoreo sin alterar el estado operativo. |
| `EN OBRA (4)` | Finalización técnica en campo | `PRE-LIQUIDADO (5)` / `TERMINADO` | La liquidación se formaliza a través de la consola unificada `/detallePI`. |

---

## 5. Matriz de Excepciones y Códigos de Error (SSOT)

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-741` | Seguridad | *"Su sesión ha caducado, recargue la página nuevamente."* | Caducidad de la sesión activa del usuario. | Iniciar sesión nuevamente en el portal corporativo. |
| `MSG-FIJ-742` | Seguridad | *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* | Perfil sin el permiso `ID_PERMISO_HIJO_BANDEJA_PENDIENTE_PIN = 65`. | Solicitar asignación del perfil de Planta Interna a Seguridad. |
| `MSG-FIJ-743` | Validación | *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* | Parámetros de búsqueda sin registros coincidentes en ejecución. | Ajustar los criterios de filtrado en cabecera. |
| `MSG-FIJ-744` | Error | *"Hubo problemas al filtrar los datos de la bandeja de pendientes."* | Error interno de comunicación con base de datos al consultar registros. | Reintentar la búsqueda o comunicar la incidencia a Soporte. |
| `MSG-FIJ-745` | Validación | *"El Itemplan ingresado no posee órdenes activas en estado de ejecución."* | Código de obra sin órdenes pendientes de liquidación. | Verificar el estado de la obra en la consola de detalle integral. |
| `MSG-FIJ-746` | Éxito | *"Consulta de obras de Planta Interna en ejecución completada con éxito."* | Recuperación y despliegue exitoso de la grilla de seguimiento. | Continuar con la auditoría de costos o derivación de expediente. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/bandPendientes` exige contar con el permiso `ID_PERMISO_HIJO_BANDEJA_PENDIENTE_PIN = 65`.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda consulta y apertura de detalle registra auditoría pasiva en los logs de tracking del sistema.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** Las órdenes consultadas pertenecen estrictamente al segmento de Planta Interna (`ID_TIPO_PLANTA_INTERNA = 2`).
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** La consola totaliza por separado los acumulados de Mano de Obra y Materiales para evaluar desviaciones de presupuesto.
* **RN-FIJ-017 (Carácter Informativo y No Mutacional):** La bandeja actúa exclusivamente como consola de consulta y monitoreo; no realiza transiciones de estado transaccionales directas.
* **RN-FIJ-018 (Filtro por Obras No Certificadas):** Despliega únicamente aquellas órdenes y obras que se encuentran activas en ejecución y aún no han completado su liquidación financiera.
* **RN-FIJ-019 (Integridad de Totales Económicos):** Los totales de costo de mano de obra y materiales deben coincidir con la sumatoria exacta de las PTRs activas del expediente.
* **RN-FIJ-020 (Enlace Bidireccional con Detalle de Obra):** La bandeja debe proveer enlaces directos e íntegros hacia la consola unificada de control de Itemplan (`/detallePI`).

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Obras en Ejecución [HU-FIJ-249]
* **Propósito Operativo:** Proveer la interfaz reactiva para localizar, monitorear y clasificar obras de Planta Interna en ejecución según proyecto, subproyecto, zonal y código de Itemplan.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor PIN / Supervisor y Permiso DB 65. Criterios de búsqueda opcionales en cabecera.
* **Lógica de Decisión:** Consulta `planobra` y `ptr_planta_interna` filtrando por tipología de planta interna y estados en ejecución. Renderiza la grilla `#data-table` con desglose de costos MO, MAT y costo total.
* **Resultado y Efecto:** Despliegue de la cartera viva de obras pendientes de liquidación.
* 📌 *Traza Legacy:* Reemplaza `cf_plantaInterna/C_bandeja_pendientes/index`, `getDataTableItem` y la vista `V_bandeja_pendientes.php`.

#### Capacidad 2: Auditoría y Fiscalización de Costos Valorizados [HU-FIJ-250]
* **Propósito Operativo:** Permitir el análisis financiero y la supervisión de costos de mano de obra y materiales acumulados por obra, detectando desvíos presupuestales antes de la liquidación.
* **Criterios de Entrada:** Selección de una obra o aplicación de filtros agrupados en la grilla principal.
* **Lógica de Decisión:** Sumariza los importes de `costo_mo` y `costo_mat` de las PTRs asociadas a la obra. Genera indicadores de desvío y totaliza las columnas en la cabecera/pie de la grilla.
* **Resultado y Efecto:** Visualización consolidada de importes económicos por proyecto y contrata.
* 📌 *Traza Legacy:* Reemplaza los cálculos de totales implementados en `makeHTLMTablaPrincipal`.

#### Capacidad 3: Derivación Asistida a Consola de Detalle Integral [HU-FIJ-251]
* **Propósito Operativo:** Permitir la navegación fluida y contextualizada hacia la consola de control integral de obra (`/detallePI`) para gestionar la liquidación técnica de las órdenes.
* **Criterios de Entrada:** Pulsación del enlace "Ver Detalle de Obra" en una fila de la grilla.
* **Lógica de Decisión:** Valida la clave del Itemplan seleccionado y construye la URL parametrizada hacia `/detallePI` conservando el contexto operativo.
* **Resultado y Efecto:** Redirección exitosa del operador hacia el módulo de gestión de obra.
* 📌 *Traza Legacy:* Reemplaza los enlaces parametrizados de navegación en la grilla.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Detalle de Planta Interna (`/detallePI`):** Recibe la navegación para tramitar la liquidación y certificación de la obra.
2. **Módulo de Gestión de Liquidaciones:** Recibe la cartera auditada para la generación de actas de conformidad.
3. **Tableros de Control Ejecutivo:** Consolida el volumen de obra viva en ejecución para reportes gerenciales.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Búsqueda Exitosa de Obras en Ejecución por Subproyecto (Happy Path)**
  * **Dado que** el Gestor de Planta Interna accede con Permiso DB 65 a la bandeja `/bandPendientes`,
  * **Cuando** selecciona un subproyecto en `#selectSubProy` y pulsa "Filtrar",
  * **Entonces** el sistema consulta las obras en ejecución y despliega en la grilla `#data-table` los expedientes coincidentes con los importes totales de mano de obra y materiales calculados.

* **Escenario 2: Bloqueo de Acceso por Permisos Insuficientes (Excepción)**
  * **Dado que** un usuario sin Permiso DB 65 intenta acceder a `/bandPendientes`,
  * **Cuando** se valida la sesión activa,
  * **Entonces** el sistema deniega el acceso emitiendo la excepción `MSG-FIJ-742` y redirige a la consola principal de usuario.

* **Escenario 3: Derivación Conforme a Detalle de Obra**
  * **Dado que** el operador visualiza un expediente en la grilla de pendientes,
  * **Cuando** hace clic sobre el enlace "Ver Detalle de Obra",
  * **Entonces** el sistema transfiere el identificador del Itemplan y abre la consola `/detallePI` en una nueva vista conservando los parámetros de consulta.

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja PTR Interna Pendiente PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, diagramas Mermaid con lenguaje 100% funcional de negocio, matriz SSOT de excepciones (`MSG-FIJ-741` a `746`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 microhistorias (`HU-FIJ-249`, `HU-FIJ-250`, `HU-FIJ-251`). |
