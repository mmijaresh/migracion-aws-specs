---
flow_id: "FL-FIJ-SUB-040-01-CONSULTA-GRILLA"
name: "Sub-Flujo de Consulta y Filtrado Multicriterio de Obras en Pre-Registro"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 114
permission_parent_id: 230
module_id: 2
route: "/Cotizacion/buscar"
legacy_controller: "cf_cotizacion/C_registrar_cotizacion"
legacy_view: "vf_cotizacion/v_registrar_cotizacion"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
child_stories:
  - "HU-FIJ-040-01"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-COT-01"
  - "RN-COT-02"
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
    - "HU-FIJ-040-01"
legacy_trace:
  route: "/Cotizacion/buscar"
  controller: "C_registrar_cotizacion"
  method: "index"
  permission_db_id: 114
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_registrar_cotizacion"]
---

# Sub-Flujo de Consulta y Filtrado Multicriterio de Obras en Pre-Registro (`/Cotizacion/buscar`)

> **Identificador del Flujo:** `FL-FIJ-SUB-040-01-CONSULTA-GRILLA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso ID:** `114` (`REGISTRO DE COTIZACION RED`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/Cotizacion/buscar`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-registro_cotizacion_red.md`](../cotizacion-registro_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-040-01`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-COT-01`, `RN-COT-02`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la consulta relacional, filtrado paramétrico y renderizado de la cartera de expedientes de obra de Red Fija que se encuentran en estado inicial de pre-registro (estado Pre-Registro [ID: 1]). Este subproceso permite a los gestores de obra de Telefónica y contratistas (EECC) visualizar los proyectos pendientes de costeo en una grilla interactiva DataTables de 16 columnas normativas, aplicando reglas de visibilidad por rol y badges de situación operativa (`SIN EVIDENCIA`, `CON EVIDENCIA`, `EN REVISIÓN`, `DEVUELTO`).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Configuración de Filtros de Búsqueda** | **A / R** | **A / R** | **S** (Restringe opciones según rol de contrata) |
| **2. Consulta de Expedientes (`Cotizacion/buscar`)** | **A / R** | **A / R** | **S** (Ejecuta consulta relacional y filtra por estado 1) |
| **3. Renderizado de Grilla de 16 Columnas** | I | I | **S** (Calcula situaciones, badges y permisos de acción) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida:** Sesión activa con rol autorizado y Permiso DB `114`.
2. **Estado de Plan de Obra:** Exclusivamente obras en estado estado Pre-Registro [ID: 1] (`Pre Registro`). Obras cotizadas o aprobadas se derivan a sus respectivas bandejas.
3. **Segregación RBAC:** Los usuarios de contrata visualizan exclusivamente obras asociadas a su empresa colaboradora. El gestor TDP tiene visibilidad nacional.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Ingreso y Filtros en la Consola
1. El usuario accede a la ruta `/reCoti`.
2. El sistema valida credenciales y renderiza los filtros: código de obra (`#txtItemplan`), selector de empresa colaboradora (`#eecc`), proyecto (`#proyecto`) y subproyecto (`#subProyecto`).
3. El operador establece los parámetros deseados y pulsa el botón de búsqueda `#btnBuscar`.

### 3.2 Procesamiento de la Consulta en Backend
1. Se dispara una petición asíncrona hacia `/Cotizacion/buscar` (`filtrarTabla`).
2. El backend captura los parámetros y aplica la segregación de seguridad: si el usuario pertenece a una contrata, fija forzosamente el identificador de su empresa colaboradora.
3. Se invoca al modelo de cotización (`m_registrar_cotizacion -> getBandejaCotizacion`), recuperando las obras en pre-registro con sus importes y evidencias vinculadas.

### 3.3 Construcción de la Grilla de 16 Columnas
1. El servidor estructura la tabla interactiva `#data-table` con 16 columnas:
   - `ENVIAR`: Botón de despacho formal habilitado únicamente si la situación es `CON EVIDENCIA`.
   - `ACCIÓN`: Botón modal de lápiz para captura de montos y evidencias.
   - `ITEMPLAN`, `MONTO MO`, `MONTO MAT`, `TOTAL`, `PROYECTO`, `SUB PROYECTO`.
   - `EECC`, `JEFATURA`, `REGIÓN`, `ESTADO PLAN`, `FECHA CREACIÓN`.
   - `SITUACIÓN`: Badge de estado operativo (`SIN EVIDENCIA`, `CON EVIDENCIA`, `EN REVISIÓN`, `DEVUELTO`).
   - `HISTORIAL`: Botón modal para inspección forense de la bitácora.
   - `ENVIAR EECC`: Botón de transferencia manual de custodia hacia la contrata.
2. Si el subproyecto es de derivación automática (`RN-COT-02`), las columnas `ENVIAR` y `ACCIÓN` muestran fijamente el texto `EECC` para el gestor TDP.
3. Se inyecta la tabla HTML en `#contTabla` y se inicializa DataTables para interacción fluida.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Búsqueda en Registro de Cotización]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> CargarBandeja["Cargar Filtros de Búsqueda y Validar Rol"]
    CargarBandeja --> FormularioFiltros["Ingresar Criterios (Itemplan, EECC, Proyecto)"]
    FormularioFiltros --> ClicBuscar["Accionar Botón de Búsqueda (#btnBuscar)"]
    
    ClicBuscar --> EvaluarPerfil{"¿Usuario Pertenece a Contrata EECC?"}
    EvaluarPerfil -- "Sí" --> RestringirEECC["Fijar Filtro Inmutable con su Empresa Colaboradora"]
    EvaluarPerfil -- "No" --> FiltroLibre["Permitir Búsqueda Multicontratista a Nivel Nacional"]
    
    RestringirEECC --> EjecutarQuery["Consultar Obras en Pre-Registro (Estado = 1)"]
    FiltroLibre --> EjecutarQuery
    
    EjecutarQuery --> EvaluarSubproyecto{"¿Subproyecto Cuenta con Derivación Automática?"}
    EvaluarSubproyecto -- "Sí" --> MarcarEECC["Fijar Etiqueta 'EECC' en Columnas de Captura para TDP"]
    EvaluarSubproyecto -- "No" --> HabilitarControles["Habilitar Botones Modales y Transferencia Manual"]
    
    MarcarEECC --> RenderizarGrilla["Compilar y Desplegar Grilla DataTables de 16 Columnas"]
    HabilitarControles --> RenderizarGrilla
    RenderizarGrilla --> Fin([🔴 Fin: Obras Listas para Gestión Económica])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / Contrata EECC
    participant UI as Consola Web (/reCoti)
    participant Backend as Controlador C_registrar_cotizacion
    participant DB as Modelo m_registrar_cotizacion

    Operador->>UI: Ingresa criterios de búsqueda y pulsa "Buscar"
    UI->>Backend: Envía petición POST a /Cotizacion/buscar
    Backend->>Backend: Evalúa sesión y aplica segregación territorial por contrata
    Backend->>DB: Consulta obras en estado pre-registro con análisis de costos
    DB-->>Backend: Retorna universo de expedientes de obra
    Backend->>Backend: Evalúa reglas de derivación y calcula badges de situación
    Backend->>Backend: Compila tabla HTML con 16 columnas normativas
    Backend-->>UI: Retorna JSON estructurado con la grilla
    UI->>UI: Despliega tabla en #contTabla e inicializa DataTables
    UI->>Operador: Presenta expedientes listos para presupuestación
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición AJAX POST | `/Cotizacion/buscar` | Envío de filtros y recepción de grilla HTML |
| **Controlador** | PHP CodeIgniter | `C_registrar_cotizacion -> filtrarTabla` | Coordinación de seguridad RBAC y armado de tabla |
| **Modelo Relacional** | Motor MariaDB / MySQL | `m_registrar_cotizacion -> getBandejaCotizacion` | Consulta de obras, costos MO/MAT y evidencias |
| **Librería de Grillas** | JavaScript DataTables | `#data-table` | Renderizado responsivo de 16 columnas y paginación |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad o Pérdida de Sesión** | `MSG-FIJ-001` | Sesión inactiva o expirada en el sistema | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 114 | Seguridad y Accesos TI | Inhabilita controles y restringe visualización | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Búsqueda Sin Registros Coincidentes** | `MSG-FIJ-085` | No existen obras en pre-registro con los filtros | Gestión de Operaciones | Despliega grilla vacía con mensaje informativo | `"No se encontraron obras pendientes de cotización con los filtros ingresados."` |
| **Error en Consulta a Base de Datos** | `MSG-FIJ-086` | Falla de conexión con el repositorio de datos | Soporte Técnico / Base de Datos | Emite alerta descriptiva y preserva estado previo | `"Hubo un error al recuperar la información de las cotizaciones."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El acceso a la bandeja requiere sesión activa y asignación del Permiso DB `114` bajo el agrupador `230`.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Las consultas de expedientes quedan registradas en la bitácora pasiva del sistema.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** La bandeja lista exclusivamente obras en estado inicial estado Pre-Registro [ID: 1] (`Pre Registro`).
- **`RN-COT-01` (Inicialización y Valores por Defecto):** Toda obra nueva se inicializa con `MONTO MO = 0.00`, `MONTO MAT = 0.00`, `TOTAL = 0.00` y situación `SIN EVIDENCIA`.
- **`RN-COT-02` (Casuísticas de Derivación por Subproyecto):** Subproyectos con auto-derivación se asignan automáticamente a EECC mostrando `EECC` para el gestor TDP.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Obras en Pre-Registro [HU-FIJ-040-01]
* **Propósito Operativo:** Brindar una grilla consolidada de 16 columnas para monitorear las obras de Red Fija que requieren costeo económico y sustento técnico.
* **Criterios de Entrada:** Usuario con Permiso DB `114`. Criterios de búsqueda opcionales.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Segregación RBAC:** Restringe resultados según el perfil de contrata del usuario autenticado.
  - **Eje 2: Lógica de Derivación:** Detecta si el subproyecto es de asignación automática a contrata.
  - **Eje 3: Compilación DataTables:** Despliega 16 columnas normativas con cálculo exacto de totales.
* **Resultado y Efecto de Negocio:** Supervisión transparente de obras en etapa de formulación presupuestal.
* 📌 **Traza Legacy de Verificación:** Controlador `C_registrar_cotizacion.php` (`filtrarTabla()`), modelo `m_registrar_cotizacion.php` y vista `v_registrar_cotizacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Control de Gestión de Contratas:** Permite evaluar la cartera de obras asignadas pendientes de cotización.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa de Cartera de Pre-Registro
* **Dado que** un Gestor de Obra accede a `/reCoti` con Permiso DB `114`,
* **Cuando** aplica filtros de proyecto y presiona Buscar,
* **Entonces** el sistema consulta las obras en estado 1 y renderiza la grilla de 16 columnas con sus situaciones y botones de acción.

#### Escenario 2: Restricción Automática para Subproyectos Especiales
* **Dado que** una obra pertenece a un subproyecto con derivación automática a contrata,
* **Cuando** el Gestor TDP consulta la grilla,
* **Entonces** las columnas `ENVIAR` y `ACCIÓN` muestran fijamente el texto `EECC` para evitar captura directa por TDP.
