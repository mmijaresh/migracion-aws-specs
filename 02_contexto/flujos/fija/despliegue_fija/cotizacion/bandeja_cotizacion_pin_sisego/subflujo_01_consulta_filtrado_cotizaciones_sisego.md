---
flow_id: "FL-FIJ-SUB-033-01-CONSULTA-FILTRADO"
name: "Sub-Flujo de Consulta y Filtrado Multicriterio de Cotizaciones Individuales Sisego"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
permission_parent_id: 230
module_id: 2
route: "/getBandejaCotizacionIndividual"
legacy_controller: "cf_cotizacion/C_bandeja_cotizacion_individual"
legacy_view: "vf_cotizacion/v_bandeja_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
child_stories:
  - "HU-FIJ-033-01"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "GESTOR B2B Perfil Supervisor Planta Interna [83]"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-019"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion"]
  child_stories:
    - "HU-FIJ-033-01"
legacy_trace:
  route: "/getBandejaCotizacionIndividual"
  controller: "C_bandeja_cotizacion_individual"
  method: "index"
  permission_db_id: 182
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_bandeja_cotizacion_individual"]
---

# Sub-Flujo de Consulta y Filtrado Multicriterio de Cotizaciones Individuales Sisego (`/getBandejaCotizacionIndividual`)

> **Identificador del Flujo:** `FL-FIJ-SUB-033-01-CONSULTA-FILTRADO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso DB:** `182` (`Bandeja Cotización Sisegos`, Padre: `230` - `Cotización`, Módulo: `2` - Red Fija) | **Ruta:** `/getBandejaCotizacionIndividual`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`bandeja_cotizacion_pin_sisego.md`](../bandeja_cotizacion_pin_sisego.md)  
> **Historias Hijas:** `HU-FIJ-033-01`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-019`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer una consola interactiva de consulta, fiscalización y seguimiento de la cartera viva de cotizaciones individuales de obras de Red Fija originadas desde requerimientos de clientes comerciales en el sistema Sisego. El subproceso permite a los gestores de Telefónica y contratistas parametrizar búsquedas a través de 7 dimensiones de filtrado, presentando los resultados en una grilla estructurada con 18 columnas valorizadas con desglose de Mano de Obra (MO), Materiales (MAT), Costo Total, Central MDF, estado operativo, indicador Robot RPA y controles de acción contextual.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Gestor B2B Perfil Supervisor Planta Interna [83] | Empresa Colaboradora (EECC) | Sistema Orquestador / HubLean Core |
|---|:---:|:---:|:---:|:---:|
| **1. Ingreso a Consola y Carga de Catálogos** | **A / R** | **A / R** | **A / R** | **S** (Valida Permiso DB `182` y puebla filtros) |
| **2. Aplicación de Criterios de Búsqueda** | **A / R** | **A / R** | **A / R** | **S** (Captura parámetros y dispara consulta relacional) |
| **3. Extracción y Cálculo de Importes** | I | I | I | **S** (Calcula sumatorias MO/MAT y formatea grilla) |
| **4. Exportación y Paginación de Cartera** | **A / R** | **A / R** | **A / R** | **S** (Genera reporte tabular descargable) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Autenticación RBAC
1. **Autenticación y Autorización RBAC:** Sesión activa con el Permiso DB `182` (**`Bandeja Cotización Sisegos`**, Menú Padre `230` - `Cotización`, Módulo `2` - Red Fija), asignado normativamente a los perfiles **`ADMINISTRADOR` (Perfil Administrador TDP [4])**, **`DISENO` (Perfil Diseño [9])**, **`EECC DISENO` / `GESTOR EECC PEXT` (Perfiles 19, 86)**, **`GESTOR B2B` (Perfil Supervisor Planta Interna [83])**, **`IMPLANTACION_SISEGOS_GESTOR` (Perfil Ingeniero de Red Sisego [111])** y **`TERRITORIO_INGENIERIA_GESTOR` (Perfil Auditor Financiero [145])** según el Catálogo Maestro Fija.
2. **Dimensiones de Filtrado Operativo:**
   - **Subproyecto (`#selectSubProyecto`):** Subproyectos activos asociados a Sisego.
   - **Situación / Estado (`#selectSituacion`):** Estados de cotización (`PDT COTIZACION`, `COTIZADO`, `DEVUELTO`, etc.).
   - **Empresa Colaboradora (`#selectEECC`):** Contrata asignada territorialmente.
   - **Código Sisego (`#sisego`):** Identificador comercial alfanumérico del cliente corporativo.
   - **Código de Cotización (`#cotizacion`):** Identificador técnico del cluster de cotización.
   - **Rango Temporal (`#fechaDesde`, `#fechaHasta`):** Intervalo de fechas de registro.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Acceso a la Consola y Renderizado de Filtros
1. El operador ingresa a la ruta `/getBandejaCotizacionIndividual`.
2. El sistema valida la sesión activa y los privilegios RBAC asociados al Permiso DB `182`.
3. El backend inicializa los catálogos maestros y renderiza los componentes de selección de la vista:
   - Combo de Subproyectos (`#selectSubProyecto`).
   - Combo de Situaciones de Cotización (`#selectSituacion`).
   - Combo de Empresas Colaboradoras (`#selectEECC`).
   - Campos de texto para búsqueda directa por código Sisego y Cotización.
   - Selectores de fecha para acotamiento temporal.
4. Si el operador no suministra filtros específicos, el sistema compila la grilla por defecto con los expedientes pendientes de atención.

### 3.2 Procesamiento de Filtrado Multicriterio (`/filtrarCotizacionInd`)
1. El usuario selecciona los parámetros de interés y acciona el botón *"Buscar"* (`filtrarTabla()`).
2. El cliente transmite la solicitud con los parámetros hacia `/filtrarCotizacionInd`:
   - `idSubProyecto`: Identificador del subproyecto seleccionado.
   - `codigo_cotizacion`: Código técnico del cluster.
   - `estado`: Estado de la cotización.
   - `idEmpresaColab`: Contrata asignada.
   - `sisego`: Código comercial del requerimiento.
   - `fechaDesde` / `fechaHasta`: Rango temporal delimitador.
3. El backend procesa la consulta relacional uniendo `cotizacion_analisis`, `planobra`, `central`, `subproyecto` y `empresacolab`.
4. Calcula los totales consolidados respetando la regla `RN-FIJ-019`:
   - Costo total de Mano de Obra (`costoTotalMo`).
   - Costo total de Materiales (`costo_materiales`).
   - Costo Total Valorizado = `costoTotalMo + costo_materiales`.
5. Retorna la grilla compilada estructurada en 18 columnas normativas:
   `Itemplan`, `Sisego`, `Costo MO`, `Costo MAT`, `Costo Total`, `Subproyecto`, `EECC`, `Central MDF`, `Estado Plan`, `Fecha Registro`, `Indicador Robot`, `Acciones` (Reasignar MDF, Rechazar, Ver Histórico, Ver Trama).

### 3.3 Visualización Reactiva y Paginación
1. El cliente inyecta la grilla generada en el contenedor `#contTabla`.
2. Inicializa el componente DataTables (`#data-table`), habilitando ordenamiento por columnas, paginación reactiva y filtrado en memoria sobre los registros recuperados.
3. El operador visualiza el universo de cotizaciones listo para ejecutar decisiones operativas.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Consulta de Cotizaciones Sisego]) --> VerificarAcceso["Verificar Autenticación y Permiso DB 182"]
    VerificarAcceso --> CargarCatalogos["Cargar Catálogos de Filtro: Subproyectos, EECC y Situaciones"]
    CargarCatalogos --> DesplegarConsola["Desplegar Consola con Formulario Multicriterio"]
    
    DesplegarConsola --> SeleccionarFiltros["Operador Selecciona Filtros de Búsqueda y Rango de Fechas"]
    SeleccionarFiltros --> EjecutarBusqueda["Accionar Control de Búsqueda de Expedientes"]
    
    EjecutarBusqueda --> ConsultarBaseDatos["Ejecutar Consulta Relacional de Cotizaciones en Repositorio"]
    ConsultarBaseDatos --> ConsolidarCostos["Calcular Costos Totales Valorizados: Mano de Obra y Materiales"]
    
    ConsolidarCostos --> EvaluarResultados{"¿Existen Registros Coincidentes?"}
    
    EvaluarResultados -- "No" --> AlertaSinRegistros["Desplegar Grilla Vacía con Notificación Informativa"]
    AlertaSinRegistros --> FinInformativo([🔴 Fin: Búsqueda Sin Resultados])
    
    EvaluarResultados -- "Sí" --> EstructurarGrilla["Compilar Grilla Reactiva con 18 Columnas Valorizadas"]
    EstructurarGrilla --> RenderizarDataTables["Inicializar DataTables con Paginación y Exportación"]
    RenderizarDataTables --> OperadorExamina["Operador Monitorea Cartera y Habilita Acciones Contextuales"]
    OperadorExamina --> FinExito([🔴 Fin: Cartera Disponible para Dictamen])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / Contrata EECC
    participant UI as Consola Web (/getBandejaCotizacionIndividual)
    participant Backend as Controlador de Cotizaciones
    participant Repositorio as Repositorio Base de Datos

    Operador->>UI: Accede a la ruta /getBandejaCotizacionIndividual
    UI->>Backend: Solicita inicialización de catálogos
    Backend->>Repositorio: Consulta subproyectos, EECC y estados
    Repositorio-->>Backend: Retorna listas maestras
    Backend-->>UI: Renderiza vista con controles de filtrado
    
    Operador->>UI: Selecciona criterios y pulsa botón Buscar
    UI->>Backend: Transmite solicitud con parámetros de búsqueda
    Backend->>Repositorio: Ejecuta consulta relacional de cartera Sisego
    Repositorio-->>Backend: Retorna expedientes con desglose presupuestal
    Backend->>Backend: Consolida sumatorias MO/MAT y estructura grilla HTML
    Backend-->>UI: Retorna grilla con 18 columnas valorizadas
    UI->>UI: Inyecta HTML en #contTabla e inicializa DataTables
    UI-->>Operador: Despliega cartera interactiva con acciones habilitadas
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Interfaz Web HTTP GET | `/getBandejaCotizacionIndividual` | Inicialización de vista principal y catálogos de filtro |
| **Consola Web** | Petición Asíncrona POST | `/filtrarCotizacionInd` | Transmisión de parámetros multicriterio y retorno de grilla |
| **Controlador Orquestador** | PHP CodeIgniter | `C_bandeja_cotizacion_individual -> filtrarCotizacionInd` | Validación de parámetros, cálculo de costos y compilación |
| **Modelo de Datos** | Consulta Relacional | `m_bandeja_cotizacion_individual -> getBandejaCotizacionIndividual` | Extracción de expedientes uniendo cotización, obra y central |
| **Componente UI** | Grilla Reactiva DataTables | `#data-table` | Despliegue interactivo con 18 columnas y paginación |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión** | `MSG-FIJ-001` | Sesión inactiva al ejecutar consulta | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de login del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 182 | Seguridad y Accesos TI | Deniega acceso y restringe visualización | `"Acceso denegado: Se requiere Permiso DB 182 para gestionar cotizaciones individuales de Sisegos."` |
| **Búsqueda Sin Coincidencias** | `MSG-FIJ-763` | No se hallaron expedientes con los filtros aplicados | Gestión de Operaciones | Limpia grilla y exhibe mensaje descriptivo | `"No se encontraron cotizaciones individuales que coincidan con los filtros ingresados."` |
| **Fallo en Base de Datos** | `MSG-FIJ-097` | Error de conexión al consultar expedientes | Soporte Técnico / Base de Datos | Emite notificación de error | `"Error Interno"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El acceso a la cartera exige Permiso DB `182` activo.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo acceso y consulta queda trazado bajo la sesión activa.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** Las obras consultadas deben pertenecer a estados operativos válidos de pre-registro o cotización.
- **`RN-FIJ-002` (Control de Presupuesto y Baremos de Red):** Los costos exhibidos reflejan las partidas aprobadas.
- **`RN-FIJ-019` (Integridad de Costos Totales):** El costo total de la cotización debe ser estrictamente la suma de `costoTotalMo` más `costo_materiales`.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Cotizaciones Individuales [HU-FIJ-033-01]
* **Propósito Operativo:** Proveer una consola interactiva para consultar, filtrar y monitorear la cartera de cotizaciones individuales derivadas de requerimientos Sisego, visualizando costos MO/MAT, central MDF y estado operativo.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `182`. Criterios de búsqueda opcionales por subproyecto, EECC, situación, Sisego, cluster y rango de fechas.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Acceso:** Verifica Permiso DB `182` en módulo de Red Fija.
  - **Eje 2: Filtrado Dinámico:** Aplica condiciones relacionales sobre 7 dimensiones.
  - **Eje 3: Cálculo Presupuestal:** Suma importes de MO y MAT consolidando el Costo Total.
  - **Eje 4: Formateo de Salida:** Genera grilla reactiva `#data-table` con 18 columnas normativas.
* **Resultado y Efecto de Negocio:** Monitoreo transparente y ágil de la cartera de cotizaciones vivas de clientes Sisego.
* 📌 **Traza Legacy de Verificación:** Controlador `C_bandeja_cotizacion_individual.php` (`index()`, `filtrarCotizacionInd()`) y vista `v_bandeja_cotizacion_individual.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Subflujo de Reasignación de Central:** Consume la fila seleccionada para transferir el expediente entre centrales telefónicas.
2. **Subflujo de Dictamen de Rechazo:** Consume la fila para devolver expedientes inviables a Sisego.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Filtrado Exitoso de Cotizaciones por Subproyecto
* **Dado que** el operador autenticado accede a la consola `/getBandejaCotizacionIndividual`,
* **Cuando** selecciona un subproyecto en `#selectSubProyecto` y pulsa *"Buscar"*,
* **Entonces** el sistema consulta los registros coincidentes y despliega en la grilla `#data-table` las cotizaciones con sus costos valorizados MO/MAT, central MDF y estado actual.

#### Escenario 2: Búsqueda Específica por Código Sisego
* **Dado que** el operador requiere ubicar un requerimiento comercial específico,
* **Cuando** digita el código de cliente en `#sisego` y pulsa *"Buscar"*,
* **Entonces** el sistema recupera de manera unívoca el expediente correspondiente y habilita su menú contextual de acciones.

#### Escenario 3: Notificación de Búsqueda Sin Coincidencias
* **Dado que** se ingresan filtros que no registran cotizaciones activas,
* **Cuando** se ejecuta la consulta,
* **Entonces** el sistema limpia la grilla y despliega la notificación informativa `MSG-FIJ-763` (`"No se encontraron cotizaciones individuales que coincidan con los filtros ingresados."`).
