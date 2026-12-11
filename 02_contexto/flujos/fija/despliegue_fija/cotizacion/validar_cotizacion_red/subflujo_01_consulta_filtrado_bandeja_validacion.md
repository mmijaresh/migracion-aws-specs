---
flow_id: "FL-FIJ-SUB-042-01-CONSULTA-GRILLA-VALIDACION"
name: "Sub-Flujo de Consulta y Filtrado Multicriterio de Cotizaciones por Validar"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 115
permission_parent_id: 230
module_id: 2
route: "/valCoti"
legacy_controller: "cf_cotizacion/C_validar_cotizacion"
legacy_view: "vf_cotizacion/v_validar_cotizacion"
legacy_model: "mf_cotizacion/m_validar_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
child_stories:
  - "HU-FIJ-042-01"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC - INFORMADO)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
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
    - "HU-FIJ-042-01"
legacy_trace:
  route: "/valCoti"
  controller: "C_validar_cotizacion"
  method: "index"
  permission_db_id: 115
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_validar_cotizacion"]
---

# Sub-Flujo de Consulta y Filtrado Multicriterio de Cotizaciones por Validar (`/valCoti`)

> **Identificador del Flujo:** `FL-FIJ-SUB-042-01-CONSULTA-GRILLA-VALIDACION`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso DB:** Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). | **Ruta:** `/valCoti`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-validar_cotizacion_red.md`](../cotizacion-validar_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-042-01`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la consulta relacional, filtrado paramétrico y renderizado de la cartera de expedientes de obra de Red Fija que cuentan con propuesta económica enviada por las empresas colaboradoras (`planobra_cotizacion.estado = '3'`: enviado para revisión) y requieren evaluación formal por parte de Telefónica. Este subproceso provee al Gestor de Integratel una consola interactiva estructurada en 14 columnas canónicas DataTables con paginación, filtros en cascada por macroproyecto, subproyecto y contratista, y cálculo transparente de importes totales de Mano de Obra (MO) y Materiales (MAT).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | HubLean Core / Backend |
|---|:---:|:---:|
| **1. Parametrización de Criterios de Búsqueda** | **A / R** | **S** (Popula selectores en cascada) |
| **2. Consulta de Expedientes Pendientes (`/valCoti`)** | **A / R** | **S** (Filtra por estado Pre Registro `8` y cotización enviada `3`) |
| **3. Renderizado de Grilla Canónica de 14 Columnas** | I | **S** (Compila tabla interactiva y controles de acción) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación Válida (`RN-GLO-002`):** Sesión activa con rol de Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92].
2. **Autorización RBAC (`RN-GLO-001`):** Asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92).
3. **Estado de Obra (`RN-FIJ-001`):** Obras en estado inicial `Pre Registro` (estado Pendiente de Validación [ID: 8] según catálogo maestro oficial SSOT `catalogo_maestro_fija.json`) que registran cotización activa enviada desde `/reCoti` (`planobra_cotizacion.estado = '3'`: enviado para revisión).

### 2.2 Catálogos Maestros de Filtrado
- **Macroproyectos (`proyecto`):** Catálogo general de proyectos de Red Fija (`llenarCMBProyecto`).
- **Empresas Colaboradoras (`empresacolab`):** Contratistas autorizadas en el despliegue (`llenarCMBEmpresaColab`).
- **Subproyectos (`subproyecto`):** Subproyectos asociados al proyecto seleccionado.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Acceso y Configuración de Filtros
1. El Gestor TDP ingresa a la ruta `/valCoti`.
2. El sistema valida los privilegios del operador (Permiso DB 115: "Validar Cotizacion RED", Menú Padre: 230) y renderiza los filtros de cabecera:
   - `#txtItemPlan`: Caja de texto para búsqueda directa por código de obra.
   - `#cboEmpresaColab`: Selector de Empresa Colaboradora.
   - `#cboProyecto`: Selector maestro de proyectos de Red Fija.
   - `#cboSubProyecto`: Selector en cascada de subproyecto dependiente.
3. El operador define los criterios y pulsa el botón `#btnBuscar` (o interactúa con el buscador rápido en grilla).

### 3.2 Estructura Canónica de la Grilla de Cotizaciones
El sistema ejecuta la consulta mediante el modelo `m_validar_cotizacion -> getItemplanPreRegistro` y compila una tabla HTML interactiva de 14 columnas canónicas:

| Nro. | Encabezado en Grilla | Tipo de Control UI | Significado Funcional y Lógica de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | *(Sin título en cabecera)* | Botón / Ícono Descarga | Ícono de PDF / carpeta para descargar el archivo de evidencia/sustento cargado por la contrata. Para obras del proyecto 21 (`EMERGENCIAS`), incluye botón de ojo para consultar el Costo por UIP. |
| **2** | `ITEM PLAN` | Texto | Código único alfanumérico identificador del proyecto en Red Fija (ej. `26-6610200259`). |
| **3** | `MONTO MO` | Moneda (S/.) | Importe cotizado para Mano de Obra remitido por la contrata. Alineado a la derecha. |
| **4** | `MONTO MAT` | Moneda (S/.) | Importe cotizado para Materiales remitido por la contrata. Alineado a la derecha. |
| **5** | `MONTO TOTAL` | Moneda (S/.) | Sumatoria total de la cotización (`MONTO MO + MONTO MAT`). Alineado a la derecha. |
| **6** | `PROYECTO` | Texto | Nombre descriptivo del macroproyecto al que pertenece la obra. |
| **7** | `SUB PROYECTO` | Texto | Nombre descriptivo del subproyecto específico. |
| **8** | `EECC` | Texto | Razón social o denominación de la Empresa Colaboradora que presentó la cotización. |
| **9** | `JEFATURA` | Texto | Jefatura zonal territorial responsable de la demarcación geográfica. |
| **10** | `REGIÓN` | Texto | Clasificación geográfica operativa: `LIMA` o `PROVINCIA`. |
| **11** | `ESTADO PLAN` | Badge / Texto | Estado operativo actual del Itemplan en el ciclo de vida (ej. `Pre Registro`, estado Pendiente de Validación [ID: 8]). |
| **12** | `FECHA ENVÍO.` | Timestamp | Fecha y hora en la que la EECC despachó la cotización a validación (`YYYY-MM-DD HH:MM:SS`). |
| **13** | `USUARIO ENVÍO.` | Texto | Código o identificador del usuario de la contrata que efectuó el envío desde `/reCoti`. |
| **14** | *(Sin título en cabecera)* | Grupo de Botones Action | Contiene los 3 botones operativos para emitir la decisión resolutiva: Devolver (`zmdi-mail-reply-all`), Aprobar (`zmdi-check-all`) y Rechazar (`zmdi-close-circle`). |

4. El frontend inyecta la tabla en `#contTabla` e inicializa DataTables para visualización interactiva.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Bandeja de Validación"]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> CargarFiltros["Cargar Selectores Maestros (Proyecto, EECC, Subproyecto)"]
    CargarFiltros --> FormFiltros["Ingresar Criterios de Filtrado Paramétrico"]
    FormFiltros --> ClicBuscar["Accionar Botón de Búsqueda (#btnBuscar)"]
    
    ClicBuscar --> EjecutarQuery["Consultar Obras Cotizadas Pendientes de Validación"]
    EjecutarQuery --> RenderGrilla["Compilar y Desplegar Grilla DataTables de 14 Columnas"]
    RenderGrilla --> Fin(["🔴 Fin: Cartera Desplegada para Dictamen Resolutivo"])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92]
    participant UI as Consola Web (/valCoti)
    participant Backend as Controlador C_validar_cotizacion
    participant DB as Modelo m_validar_cotizacion

    Gestor->>UI: Accede a /valCoti y define criterios de búsqueda
    UI->>Backend: Dispara petición asíncrona de consulta (filtrarTabla)
    Backend->>Backend: Verifica autenticación y Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92)
    Backend->>DB: Consulta obras en Pre Registro (estado Pendiente de Validación [ID: 8]) con planobra_cotizacion en estado '3'
    DB-->>Backend: Retorna expedientes con importes MO/MAT, fechas y EECC
    Backend->>Backend: Compila estructura de 14 columnas canónicas
    Backend-->>UI: Entrega tabla formateada
    UI->>UI: Inicializa DataTables y expone controles de acción
    UI-->>Gestor: Presenta grilla interactiva para auditoría y resolución
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Enlace Directo GET | `/valCoti` | Carga de interfaz base de validación y selectores |
| **Controlador** | PHP CodeIgniter | `C_validar_cotizacion -> index` | Orquestación inicial y carga de componentes |
| **Filtro Asíncrono** | Petición AJAX POST | `C_validar_cotizacion -> filtrarTabla` | Búsqueda dinámica y compilación de grilla DataTables |
| **Modelo Relacional** | Capa de Acceso a Datos | `m_validar_cotizacion -> getItemplanPreRegistro` | Consulta relacional de obras en pre-registro cotizadas |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Permisos Insuficientes** | `MSG-FIJ-842` | Operador sin rol o Permiso DB 115 asignado | Seguridad y Accesos TI | Inhabilita la consola y bloquea consultas | `"Acceso denegado: Se requiere Permiso DB 115: \"Validar Cotizacion RED\" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92) para validar cotización RED."` |
| **Caducidad de Sesión** | `MSG-FIJ-841` | Sesión inactiva al ejecutar búsqueda | Seguridad y Accesos TI | Redirecciona a pantalla de autenticación | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Sin Coincidencias** | `MSG-FIJ-001` | No se hallaron obras cotizadas con los filtros dados | Operaciones Red Fija | Renderiza grilla vacía con mensaje estándar | `"No se encontraron registros coincidentes."` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El acceso a la bandeja de validación exige sesión corporativa activa y Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92).
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Las consultas y aperturas de bandeja quedan registradas en las bitácoras pasivas de trazabilidad.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** Solo se despliegan obras en estado inicial `Pre Registro` (estado Pendiente de Validación [ID: 8] según catálogo maestro oficial SSOT `catalogo_maestro_fija.json`) que registran cotización remitida (`planobra_cotizacion.estado = '3'`).
- **`RN-FIJ-002` (Aprobación Obligatoria por Integratel):** Ninguna obra puede tramitar Solicitud de Orden de Compra en SAP sin validación previa por parte del Gestor TDP.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Cotizaciones por Validar [HU-FIJ-042-01]
* **Propósito Operativo:** Proveer al Gestor de Obra de Telefónica una consola consolidada y filtrable para supervisar las obras de Red Fija que cuentan con propuesta económica y demandan evaluación resolutiva.
* **Criterios de Entrada:** Operador autenticado con Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). Criterios de filtrado opcionales (Itemplan, EECC, Proyecto, Subproyecto).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Verificación de Privilegios y Gobernanza RBAC:** Valida que el usuario cuente con el rol `Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92]` y disponga formalmente del `Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización)`.
  - **Eje 2: Recuperación Focalizada:** Consulta exclusivamente obras en `Pre Registro` (estado Pendiente de Validación [ID: 8]) con cotización remitida por contratista (`planobra_cotizacion.estado = '3'`).
  - **Eje 3: Estructuración Canónica DataTables:** Ensambla la tabla interactiva de 14 columnas normativas con sumatoria exacta de importes (`MO + MAT = TOTAL`).
* **Resultado y Efecto de Negocio:** Visibilidad inmediata de la cartera pendiente de dictamen para priorización y cumplimiento de acuerdos de servicio.
* 📌 **Traza Legacy de Verificación:** Controlador `C_validar_cotizacion.php` (`index()`, `filtrarTabla()`), modelo `m_validar_cotizacion.php` y vista `v_validar_cotizacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Auditoría Documental de Evidencias:** Punto de entrada hacia la inspección de archivos técnicos de sustento cargados por la contrata.
2. **Consola Resolutiva:** Habilita los disparadores de dictamen resolutivo (Devolución, Aprobación con SAP OC y Rechazo definitivo).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga y Consulta Conforme de la Bandeja de Validación
* **Dado que** el Gestor de Obra accede a `/valCoti` con Permiso DB 115: "Validar Cotizacion RED" activo,
* **Cuando** aplica filtros de proyecto y contratista y presiona Buscar,
* **Entonces** el sistema consulta los expedientes pendientes en `Pre Registro` (estado Pendiente de Validación [ID: 8]) y despliega la grilla DataTables de 14 columnas con los importes de Mano de Obra, Materiales y botones de acción.

#### Escenario 2: Restricción por Privilegios Insuficientes
* **Dado que** un usuario carece del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92) en su perfil,
* **Cuando** intenta acceder a la ruta `/valCoti`,
* **Entonces** el sistema interrumpe el acceso emitiendo el mensaje `MSG-FIJ-842` y redirige a la página de autenticación.
