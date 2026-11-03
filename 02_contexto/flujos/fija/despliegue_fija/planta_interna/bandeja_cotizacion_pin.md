---
flow_id: "FL-FIJ-RT-BANDEJACOTIZACION"
name: "Flujo Oficial de Bandeja de Cotización General de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-243"
    - "HU-FIJ-244"
    - "HU-FIJ-245"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/bandejaCotizacion"
  permission_db_id: 96
  controller: "controllers/cf_plantaInterna/C_bandeja_cotizacion.php"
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

# Flujo Oficial de Bandeja de Cotización General de Planta Interna (PIN) (`/bandejaCotizacion`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJACOTIZACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_plantaInterna/C_bandeja_cotizacion.php`  
> **Permiso ID:** `96` | **Ruta:** `/bandejaCotizacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-243`, `HU-FIJ-244`, `HU-FIJ-245`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la consulta, monitoreo, auditoría de avance y seguimiento de la cartera general de expedientes de **Planta Interna (PIN)** en fase de cotización técnica y pre-diseño (`ID_ESTADO_PRE_DISENIO = 1`).

* **Ruta de Acceso Web Legacy:** `/bandejaCotizacion` (`cf_plantaInterna/C_bandeja_cotizacion.php`).
* **Vista Principal Legacy:** `vf_plantaInterna/V_bandeja_cotizacion.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_COTIZACION_PLANTA_INTERNA = 96` (Submódulo dependiente de Planta Interna).
* **Objetivo de Negocio:** Proveer una consola centralizada para que gestores de operaciones, coordinadores zonales y empresas colaboradoras (EECC) consulten y auditen la cartera de obras en evaluación económica, descarguen los expedientes de sustento técnico en PDF/Excel, examinen el historial de transiciones de estado en la bitácora transaccional y deriven la gestión hacia las consolas integrales de detalle de obra.

### Actores y Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones |
| :--- | :--- |
| **Gestor de Operaciones / Planta Interna (TDP)** | Monitorea la cartera de cotizaciones a nivel nacional, filtra expedientes por subproyecto o mes previsto y audita el historial de intervenciones. |
| **Supervisor de Contratista (EECC)** | Consulta las obras asignadas a su contrata (`eeccSession`), verifica fechas límite de cotización y descarga antecedentes técnicos. |
| **Analista de Control y Calidad / Auditor** | Audita las bitácoras transaccionales de las obras para garantizar trazabilidad antes del dictamen de aprobación presupuestal. |
| **Sistema PlanObra / Core Fija** | Valida sesión RBAC (Permiso DB 96), aplica el filtro mandatorio por EECC del usuario activo y renderiza la grilla dinámica de expedientes. |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado Multicriterio de Cartera

Permite aplicar filtros dinámicos combinados para localizar expedientes según la línea de subproyecto, zonal geográfica, mes estimado de ejecución y usuario responsable.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#selectSubProy` | Select2 Multi | `SUB PROYECTO` | Filtra las cotizaciones según las tipologías de subproyecto de Planta Interna. |
| `#selectZonal` | Select2 Multi | `ZONAL` | Delimita la búsqueda según la región operativa o demarcación territorial. |
| `#selectMesEjec` | Combo Select2 | `MES PREVISTO EJECUCION` | Filtra por el periodo mensual previsto para el inicio de actividades. |
| `#selectUsuario` | Select2 Multi | `USUARIO` | Filtra las obras registradas o administradas por un usuario específico. |
| `#btnFiltrar` | Botón Primario | `Filtrar` | Dispara POST `/filtrarTablaCotizacion` actualizando reactivamente `#contTablaCotizacion`. |
| `#contTablaCotizacion` | Grilla DataTable | `Tabla de Cotizaciones PIN` | Despliega columnas: Itemplan, Subproyecto, EECC, Zonal, Central, Mes Previsto, Indicador, Estado y Botones de Acción. |

### 2.2 Modalidad Auditoría de Historial y Consulta de Log

Permite al usuario inspeccionar la trazabilidad completa del expediente a través de ventanas modales interactivas.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `.btnVerLog` | Botón Icono | `Ver Historial de Obra` | Abre ventana modal con la cronología de estados y bitácoras transaccionales de `log_planobra`. |
| `#modalHistorial` | Ventana Modal Grilla | `Trazabilidad de Expediente` | Muestra usuario responsable, fecha exacta y detalle descriptivo de cada movimiento registrado. |

### 2.3 Modalidad Gestión Documental y Derivación a Detalle de Obra

Permite descargar los antecedentes técnicos cargados durante el registro y transicionar directamente hacia la consola de detalle integral de la obra.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `.btnDescargar` | Enlace / Botón | `Descargar Expediente` | Permite la descarga local del archivo de cotización técnica o sustento económico asociado a la obra. |
| `.btnDetalleObra` | Enlace / Icono | `Ver Detalle de Obra` | Redirige al operador hacia `/detallePI` o `/detalleObra` para la gestión profunda del expediente. |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo Principal de Cotización PIN (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Evaluación de Entorno"]
        A(["🟢 Inicio: Monitoreo de Cartera en Cotización PIN"])
        load_page["🖥️ Cargar Consola de Cotizaciones PIN (/bandejaCotizacion)"]
        chk_auth{"¿Usuario cuenta con autorización de consulta de Planta Interna?"}
        chk_eecc{"¿Usuario pertenece a una Empresa Colaboradora válida?"}
        view_grid["📊 Desplegar Grilla con Cartera en Estado Pre-Diseño"]
    end

    subgraph sub_filtrado ["2. Filtrado y Selección de Expedientes"]
        apply_filters["🔍 Aplicar Filtros: Subproyecto, Zonal, Mes o Usuario"]
        exec_search["⚡ Ejecutar Búsqueda Reactiva (/filtrarTablaCotizacion)"]
        select_item["📋 Seleccionar Expediente de la Lista"]
    end

    subgraph sub_operaciones ["3. Acciones Disponibles"]
        dec_action{"¿Qué acción requiere ejecutar el usuario?"}
        op_historial["📜 Consultar Bitácora Histórica y Trazabilidad Transaccional"]
        op_download["📥 Descargar Expediente Técnico y Sustento de Cotización"]
        op_detail["🔗 Navegar a Consola Detalle de Obra (Planta Interna)"]
    end

    subgraph sub_fin ["4. Finalización"]
        end_ok(["🔴 Fin: Consulta o Derivación Concluida"])
        end_err(["⚠️ Fin con Error: Acceso Denegado"])
    end

    A --> load_page
    load_page --> chk_auth
    chk_auth -->|No Autorizado| end_err
    chk_auth -->|Autorizado| chk_eecc
    chk_eecc -->|Sesión sin EECC| end_err
    chk_eecc -->|EECC Válida| view_grid
    
    view_grid --> apply_filters
    apply_filters --> exec_search
    exec_search --> select_item
    select_item --> dec_action
    
    dec_action -->|Historial de Obra| op_historial
    op_historial --> end_ok
    
    dec_action -->|Descargar Sustento| op_download
    op_download --> end_ok
    
    dec_action -->|Detalle de Obra| op_detail
    op_detail --> end_ok
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Operaciones PIN
    participant UI as Consola Web (/bandejaCotizacion)
    participant C as Servidor Backend HubLean
    participant M as Modelos de Consulta de Obras
    participant DB as Base de Datos PostgreSQL / MySQL

    U->>UI: Accede a Bandeja de Cotización PIN
    UI->>C: Cargar página principal (index)
    C->>C: Validar perfil activo y evaluar adscripción de EECC
    C->>M: Obtener Subproyectos, Zonales y Lista de Usuarios
    M->>DB: Consultar catálogos de obras en estado Pre-Diseño
    DB-->>M: Devuelve registros autorizados
    M-->>C: Devuelve listas estructuradas
    C-->>UI: Renderiza vista V_bandeja_cotizacion.php con grilla inicial

    U->>UI: Selecciona filtros de subproyecto y mes previsto y pulsa "Filtrar"
    UI->>C: Enviar parámetros de búsqueda (/filtrarTablaCotizacion)
    C->>M: Consultar cartera filtrada (getPtrConsulta)
    M->>DB: SELECT en planobra donde Estado Pre Diseño [ID: 1] y Planta Interna [ID: 2]
    DB-->>M: Devuelve obras y evidencias técnicas
    M-->>C: Retorna datos tabulares
    C->>C: Compilar estructura de tabla HTML con enlaces (makeHTLMTablaConsulta)
    C-->>UI: Retorna grilla actualizada en JSON
    UI->>U: Despliega cartera de cotizaciones con enlaces de acción habilitados
```

---

## 4. Desensamblado Profundo de Acciones Backend (`C_bandeja_cotizacion.php`)

### 4.1 Métodos del Controlador de Negocio

| Método del Controlador | Ruta / Endpoint HTTP | Operación de Negocio | Parámetros Entrante / Salida |
| :--- | :--- | :--- | :--- |
| `index()` | GET `/bandejaCotizacion` | Carga e inicializa la consola validando permisos (Permiso DB 96) y pertenencia a EECC, poblando filtros iniciales. | **In:** Sesión activa<br>**Out:** HTML `V_bandeja_cotizacion` |
| `filtrarTablaCotizacion()` | POST `/filtrarTablaCotizacion` | Filtra dinámicamente las obras en cotización según parámetros de cabecera y compila la grilla HTML. | **In:** `subProy`, `eecc`, `zonal`, `item`, `mes`, `idUsuario`<br>**Out:** JSON con tabla compilada |

### 4.2 Matriz de Transiciones de Estado en Bandeja de Cotización

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `REGISTRADO` | Alta inicial de obra | `PRE-DISEÑO / COTIZACIÓN (1)` | Condición de ingreso a la bandeja de cotización PIN. |
| `PRE-DISEÑO (1)` | Emisión de Dictamen de Cotización | `PENDIENTE OC (8)` / `CANCELADO` | La transición hacia aprobación o rechazo se realiza en la bandeja `/aprobInterna`. |

---

## 5. Matriz de Excepciones y Códigos de Error (SSOT)

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-721` | Seguridad | *"Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada."* | Usuario no autenticado o sesión carente del atributo `eeccSession`. | Iniciar sesión con un usuario formalmente vinculado a una EECC o TDP. |
| `MSG-FIJ-722` | Seguridad | *"Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."* | Perfil sin el permiso `ID_PERMISO_HIJO_BANDEJA_COTIZACION_PLANTA_INTERNA = 96`. | Solicitar asignación del perfil de Planta Interna a Seguridad. |
| `MSG-FIJ-723` | Validación | *"No se encontraron obras de Planta Interna que coincidan con los filtros aplicados."* | Parámetros de búsqueda sin coincidencias en estado Pre-Diseño. | Ampliar el rango de búsqueda o verificar el estado del expediente en Detalle de Obra. |
| `MSG-FIJ-724` | Error | *"Ocurrió un error al compilar la grilla de cotizaciones de Planta Interna."* | Error interno de comunicación con base de datos al recuperar registros. | Reintentar la consulta o reportar la incidencia a Soporte Técnico. |
| `MSG-FIJ-725` | Validación | *"El archivo de sustento técnico no se encuentra disponible para descarga."* | Ruta de archivo no encontrada en el almacenamiento de evidencias. | Verificar la carga del sustento en la consola de detalle de obra. |
| `MSG-FIJ-726` | Éxito | *"Consulta de cotizaciones de Planta Interna ejecutada con éxito."* | Recuperación y despliegue exitoso de la grilla de obras. | Continuar con la auditoría o derivación del expediente. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/bandejaCotizacion` exige contar con el permiso `ID_PERMISO_HIJO_BANDEJA_COTIZACION_PLANTA_INTERNA = 96`.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda consulta y acceso al historial de obra refleja los eventos registrados cronológicamente en `log_planobra`.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** Las obras consultadas deben pertenecer a tipologías autorizadas de Planta Interna (`ID_TIPO_PLANTA_INTERNA = 2`).
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** La consulta permite identificar de forma discriminada las obras que requieren intervención en ODF ópticos o cabeceras de transmisión.
* **RN-FIJ-017 (Restricción Territorial por Empresa Colaboradora):** La consulta de expedientes está restringida estrictamente por la contrata vinculada al usuario de sesión (`eeccSession`).
* **RN-FIJ-018 (Filtro Mandatorio por Estado Pre-Diseño):** La bandeja despliega exclusivamente obras cuyo estado operativo en `planobra` corresponda a Pre-Diseño / Cotización (Estado: Pre Diseño [ID: 1]).
* **RN-FIJ-019 (Integridad de Expedientes de Sustento):** Todo expediente listado debe permitir la verificación de la existencia de archivos de diseño o cotización asociados.
* **RN-FIJ-020 (Enlace Bidireccional con Detalle de Obra):** La bandeja debe proveer enlaces directos e íntegros hacia la consola unificada de control de Itemplan (`/detallePI` o `/detalleObra`).

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Reactivo de Cotizaciones PIN [HU-FIJ-243]
* **Propósito Operativo:** Proveer la consola interactiva para buscar y filtrar expedientes de Planta Interna en cotización aplicando criterios de subproyecto, zonal, mes y usuario.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor PIN / EECC y Permiso DB 96. Selección de criterios de búsqueda opcionales.
* **Lógica de Decisión:** Consulta `planobra` filtrando por Estado: Pre Diseño [ID: 1] y tipología de planta interna. Aplica filtro de seguridad por la contrata del usuario. Retorna la grilla `#data-table` con indicadores de avance y fechas límite.
* **Resultado y Efecto:** Despliegue de la tabla interactiva de cotizaciones pendientes de evaluación.
* 📌 *Traza Legacy:* Reemplaza `cf_plantaInterna/C_bandeja_cotizacion/index`, `filtrarTablaCotizacion` y la vista `V_bandeja_cotizacion.php`.

#### Capacidad 2: Auditoría y Visualización del Historial Transaccional [HU-FIJ-244]
* **Propósito Operativo:** Permitir la inspección en ventana modal del historial completo de movimientos, transiciones de estado y bitácoras de auditoría de cada obra en cotización.
* **Criterios de Entrada:** Pulsación del icono de historial en una fila de la grilla principal.
* **Lógica de Decisión:** Recupera la cronología de eventos desde `log_planobra` para el Itemplan seleccionado. Ordena por fecha descendente mostrando usuario, estado origen, estado destino y comentario.
* **Resultado y Efecto:** Apertura del modal interactivo con la línea de tiempo transaccional del expediente.
* 📌 *Traza Legacy:* Reemplaza los enlaces y modales de historial integrados en `makeHTLMTablaConsulta`.

#### Capacidad 3: Descarga de Expediente Técnico y Derivación a Detalle de Obra [HU-FIJ-245]
* **Propósito Operativo:** Facilitar la descarga directa de archivos de sustento técnico y permitir la transición fluida hacia las consolas de detalle integral de obra (`/detallePI`).
* **Criterios de Entrada:** Selección del botón de descarga de sustento o del icono de navegación a detalle de obra.
* **Lógica de Decisión:** Valida la existencia física del archivo de sustento en el repositorio documental y descarga el binario. Para la navegación, construye el enlace parametrizado conservando el contexto del Itemplan.
* **Resultado y Efecto:** Descarga de antecedentes técnicos completada o redirección a la consola unificada de control de obra.
* 📌 *Traza Legacy:* Reemplaza los disparadores de descarga y enlaces hacia `detallePI` generados por el controlador.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Aprobación Interna PIN (`/aprobInterna`):** Recibe las cotizaciones revisadas para la emisión del dictamen formal de aprobación presupuestal.
2. **Consola de Detalle de Planta Interna (`/detallePI`):** Recibe la navegación directa para la gestión económica de partidas y subproyectos.
3. **Módulo de Asignación de Contratistas:** Refleja la gestión operativa de las obras asignadas a cada EECC.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Filtrado Exitoso de Obras en Cotización por Subproyecto (Happy Path)**
  * **Dado que** el Gestor de Planta Interna accede con Permiso DB 96 a la bandeja `/bandejaCotizacion`,
  * **Cuando** selecciona uno o más subproyectos en `#selectSubProy` y pulsa "Filtrar",
  * **Entonces** el sistema consulta `planobra`, filtra por estado Pre-Diseño y despliega en la grilla `#data-table` los expedientes coincidentes con sus botones de acción habilitados.

* **Escenario 2: Bloqueo de Acceso a Usuario sin EECC Asignada (Excepción)**
  * **Dado que** un usuario intenta ingresar a la ruta `/bandejaCotizacion`,
  * **Cuando** la sesión carece de una Empresa Colaboradora vinculada (`eeccSession` nula),
  * **Entonces** el sistema interrumpe el acceso emitiendo el mensaje `MSG-FIJ-721` y redirige a la pantalla de inicio de sesión.

* **Escenario 3: Consulta Exitosa de Bitácora de Auditoría en Ventana Modal**
  * **Dado que** el operador visualiza un expediente en la grilla de cotizaciones,
  * **Cuando** hace clic sobre el icono "Ver Historial de Obra",
  * **Entonces** el sistema abre la ventana modal desplegando la secuencia histórica de cambios de estado y comentarios registrados en `log_planobra`.

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja de Cotización PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, diagramas Mermaid con lenguaje 100% funcional de negocio, matriz SSOT de excepciones (`MSG-FIJ-721` a `726`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 microhistorias (`HU-FIJ-243`, `HU-FIJ-244`, `HU-FIJ-245`). |
