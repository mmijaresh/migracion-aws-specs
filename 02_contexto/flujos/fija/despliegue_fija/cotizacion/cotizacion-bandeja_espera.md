---
flow_id: "FL-FIJ-RT-GETBANDEJAESPERA"
name: "Bandeja de Espera de Cotizaciones"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 295
permission_parent_id: 230
module_id: 2
route: "/getBandejaEspera"
legacy_controller: "cf_cotizacion/C_bandeja_espera"
legacy_view: "vf_cotizacion/v_bandeja_espera"
legacy_model: "mf_cotizacion/m_bandeja_espera"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-036"
participants:
  - "GESTOR DE OBRA Perfil Gestor de Cotizaciones / TDP [92]"
  - "JEFE DE OBRA EECC Perfil Analista de Cotizaciones [91]"
  - "VALIDADOR PQT Perfil Jefatura Regional [51]"
  - "GESTOR VR Perfil Analista Sisegos [78]"
  - "HUBLEAN CORE / ORQUESTADOR"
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
    - "HU-FIJ-036"
legacy_trace:
  route: "/getBandejaEspera"
  controller: "C_bandeja_espera"
  method: "index"
  permission_db_id: 295
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_bandeja_espera"]
---

# Bandeja de Espera de Cotizaciones (`/getBandejaEspera`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJAESPERA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_espera.php`  
> **Permiso ID:** `295` (Padre: `224`, Módulo: `2`) | **Ruta:** `/getBandejaEspera`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-036`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Bandeja de Espera de Cotizaciones** (`/getBandejaEspera`) es la consola operativa y de auditoría destinada al monitoreo, supervisión y priorización de las solicitudes de cotización de Red Fija y Sisego que se encuentran retenidas o en estado de stand-by (`estado = 0`).

Permite a los gestores de obra de Telefónica, coordinadores de contratistas (EECC) y validadores paquetizados fiscalizar la antigüedad de las solicitudes pendientes, supervisar la asignación de empresas colaboradoras y clasificar las cotizaciones según su criticidad de servicio (Principal vs Respaldo), garantizando el cumplimiento de los acuerdos de nivel de servicio (SLA) antes de su paso a la fase de evaluación presupuestal.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado al portal y evaluación de permisos de sesión (Permiso DB 295).
- **Fin del Flujo:** Monitoreo y fiscalización de solicitudes en cola, o derivación directa hacia las bandejas operativas de cotización individual (`/getBandejaCotizacionIndividual`) y detalle de obra (`/detallePI`).

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor de Obra (TDP) [ID: 92]** | **X** | **X** | | | Supervisa la cartera en espera a nivel nacional, fiscaliza atrasos y reasigna prioridades operativas. |
| **Jefe de Obra EECC [ID: 91]** | **X** | | **X** | | Monitorea las solicitudes en stand-by asignadas a su contrata para planificar recursos técnicos. |
| **Validador PQT / Gestor VR [IDs: 51, 78]** | | | **X** | **X** | Audita expedientes retenidos y verifica la consistencia de datos antes de la apertura de cotización. |
| **Sistema PlanObra / Core Fija** | | | | **X** | Valida permisos RBAC (Permiso DB 295), recupera los clusters en espera y renderiza la grilla de seguimiento. |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 295` (`/getBandejaEspera`).
- **Permiso Agrupador Padre:** `ID: 224` (Gestión de Cotizaciones).
- **Módulo Funcional:** `ID: 2` (Plan de Obra / Red Fija).

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado en la plataforma con Permiso DB 295 activo.
2. Existencia de expedientes en el repositorio de clusters con bandera de espera activa (`estado = 0`).
3. Mapeo territorial y técnico entre centrales MDF y empresas colaboradoras configurado en el sistema.

### 2.2 Entidades de Negocio y Repositorios de Información
| Entidad / Repositorio | Ámbito de Dominio | Función Operacional en el Proceso |
|---|---|---|
| `planobra_cluster` | Repositorio Maestro de Clusters | Registro de requerimientos de cotización comercial con código Sisego, estado operativo y criticidad. |
| `pqt_central` | Catálogo de Infraestructura Territorial | Centrales telefónicas (MDF) de cobertura asociadas a la zona de despliegue. |
| `empresacolab` | Catálogo de Contratistas (EECC) | Empresas colaboradoras homologadas para el estudio técnico y cotización de la red. |

### 2.3 Catálogo de Tipología y Zonificación
- **Clasificación de Enlace:** Tipificación obligatoria entre enlace **Principal** (`flg_principal = 0`) y enlace **Respaldo** (`flg_principal = 1`).
- **Catálogo de Empresas Colaboradoras (EECC):** Contratistas habilitadas para cotización y despliegue según zona geográfica.

### 2.4 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `PDT COTIZACION (0)` | Monitoreo en espera | `PDT COTIZACION (0)` | Consulta pasiva de auditoría; mantiene el estado. |
| `PDT COTIZACION (0)` | Asignación y envío a contrata | `EN COTIZACION (1)` | Habilitación técnica para formulación de presupuesto por EECC. |
| `PDT COTIZACION (0)` | Cancelación por inviabilidad | `CANCELADO (3)` | Desestimación comercial desde el sistema Sisego. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Consulta y Monitoreo de Solicitudes en Espera
El usuario accede a la consola `/getBandejaEspera` y visualiza la cartera retenida:
- Visualización de la grilla interactiva `#data-table` con 6 columnas clave: código de cotización, código Sisego, empresa colaboradora (EECC), clasificación de servicio (Principal / Respaldo), estado operativo y fecha de registro.
- Herramientas de ordenamiento multidimensional, filtrado en tiempo real y paginación para priorizar expedientes con mayor tiempo de espera.

### 3.2 Modalidad 2: Fiscalización de Prioridad Técnica y Antigüedad de Atención
Permite evaluar la criticidad de los requerimientos en cola:
- Clasificación visual inmediata entre enlaces principales (`flg_principal = 0`) y enlaces redundantes/respaldo (`flg_principal = 1`).
- Auditoría de tiempos de permanencia en stand-by para identificar cuellos de botella en la asignación de contratas o demoras en la entrega de insumos comerciales.

### 3.3 Modalidad 3: Derivación y Despacho a Consolas de Gestión de Cotización
Facilita la transición operativa hacia la fase de cotización activa:
- Navegación contextualizada mediante enlaces directos hacia las bandejas de cotización individual (`/getBandejaCotizacionIndividual`) y detalle de obra (`/detallePI`).
- Conservación de los parámetros de cluster e Itemplan para agilizar la toma de acción de los gestores operativos.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Bandeja de Espera"]) --> Autenticar["Verificar Autenticación y Perfil de Acceso a Bandeja de Espera"]
    Autenticar --> Consulta["Recuperar Solicitudes Retenidas en Stand-By (estado = 0)"]
    Consulta --> Formatear["Clasificar Criticidad de Enlace (Principal vs Respaldo) y Calcular Antigüedad"]
    Formatear --> Grilla["Desplegar Grilla con 6 Columnas de Seguimiento y Control"]
    
    Grilla --> Evaluacion{"¿Acción Requerida por el Gestor?"}
    
    Evaluacion -- "Monitorear Prioridad" --> Auditar["Fiscalizar Tiempos de Retención y Criticidad de Servicio"]
    Auditar --> FinMonitoreo(["🟢 Fin: Monitoreo Realizado"])
    
    Evaluacion -- "Filtrar por EECC / Sisego" --> FiltrarGrilla["Aplicar Filtros Dinámicos en Grilla Interactiva"]
    FiltrarGrilla --> GrillaFiltrada["Presentar Solicitudes Focalizadas"]
    GrillaFiltrada --> FinFiltro(["🟢 Fin: Consulta Focalizada"])
    
    Evaluacion -- "Derivar a Cotización" --> Redireccionar["Navegar a Consola de Cotización Individual"]
    Redireccionar --> FinDerivacion(["🟢 Fin: Trámite Derivado"])
```

### 4.2 Diagrama de Secuencia de Consulta y Seguimiento
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP / EECC Perfil Gestor de Cotizaciones / TDP [92] / Perfil Analista de Cotizaciones [91]
    participant Consola as Consola Web (/getBandejaEspera)
    participant Orquestador as Orquestador de Procesos de Cotización
    participant Repositorio as Repositorio Maestro de Clusters y Obras

    Gestor->>Consola: 1. Accede a la consola de bandeja de espera
    Consola->>Orquestador: 2. Solicita apertura de bandeja y valida permisos RBAC (Permiso DB 295)
    Orquestador->>Repositorio: 3. Consulta clusters retenidos en espera (estado pendiente, enlace y EECC por central)
    Repositorio-->>Orquestador: 4. Retorna expedientes retenidos con código cluster, Sisego, central y fechas
    Orquestador->>Orquestador: 5. Clasifica criticidad operativa (Principal vs Respaldo) y calcula antigüedad
    Orquestador-->>Consola: 6. Entrega grilla formateada con badges semánticos y 6 columnas de control
    Consola-->>Gestor: 7. Despliega cartera de cotizaciones retenidas para supervisión de SLA
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#data-table` | Grilla Interactiva | Relación de clusters en espera (`planobra_cluster`) | Presenta columnas: COD COTIZACIÓN, SISEGO, EECC, TIPO, ESTADO y FECHA REGISTRO; soporta ordenamiento y búsqueda en caliente. |
| `#btnVerDetalle` | Enlace / Botón de Grilla | Código de cluster / Itemplan seleccionado | Permite la navegación contextual hacia la consola de cotización individual sin perder el identificador de obra. |
| Badge Semántico Tipo | Indicador Visual | Clasificación `flg_principal` (0 = PRINCIPAL, 1 = RESPALDO) | Destaca visualmente los requerimientos de contingencia (Respaldo) diferenciándolos de la troncal principal. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Caducidad de la sesión activa del usuario | `MSG-FIJ-781` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones transaccionales | "Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión." |
| Perfil sin permiso para consultar bandeja de espera | `MSG-FIJ-782` | `Perfil sin autorización para bandeja de espera` | Seguridad y Accesos | Deniega la carga de la vista y emite alerta de seguridad | "Acceso denegado: Se requiere Permiso DB 295 para consultar la bandeja de espera de cotizaciones." |
| Cartera al día sin solicitudes en stand-by (`estado = 0`) | `MSG-FIJ-783` | `Sin cotizaciones pendientes en cola` | Gestión de Operaciones | Despliega grilla vacía con aviso informativo conforme | "No existen expedientes de cotización retenidos o en espera de atención." |
| Error de comunicación con la base de datos | `MSG-FIJ-784` | `DB_QUERY_ERROR` | Gestión de Datos | Notifica incidente técnico y preserva la sesión | "Hubo problemas al recuperar los datos de las cotizaciones en espera." |
| Inconsistencia de clave primaria en el registro | `MSG-FIJ-785` | `VAL_INVALID_KEY` | Calidad de Datos | Bloquea la navegación contextual hacia cotización | "El código de cotización o Sisego seleccionado no contiene información vinculada." |
| Recuperación conforme de la grilla interactiva | `MSG-FIJ-786` | `QUERY_SUCCESS` | Gestión de Operaciones | Renderiza registros ordenados por tiempo de permanencia | "Consulta de cotizaciones en espera completada con éxito." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 295 bajo el permiso padre 224.
- **RN-GLO-002 (Trazabilidad y Auditoría de Consultas):** Las consultas de expedientes retenidos quedan registradas en las bitácoras pasivas de navegación.
- **RN-FIJ-001 (Invariante de Estados de Itemplan):** Las obras y clusters reflejan la máquina de estados oficial, garantizando que solo expedientes en stand-by figuren en la bandeja.
- **RN-FIJ-002 (Control de Presupuesto y Partidas):** La categorización de la cotización debe respetar las directivas de precios unitarios y baremos del dominio Fija.
- **RN-FIJ-015 (Validación de Tipología Principal vs Respaldo):** Todo requerimiento debe tipificarse explícitamente como enlace Principal (`flg_principal = 0`) o Respaldo (`flg_principal = 1`).
- **RN-FIJ-016 (Auditoría de Demoras en Stand-By):** Las solicitudes retenidas por más de 5 días hábiles deben activar alertas de escalamiento operacional.
- **RN-FIJ-017 (Carácter Informativo y No Mutacional):** La bandeja actúa primariamente como consola de monitoreo; no ejecuta transiciones directas sin pasar por la consola operativa.
- **RN-FIJ-018 (Consistencia de Asignación de EECC):** Cada solicitud retenida debe vincularse de manera unívoca a una contrata según la central telefónica MDF asignada.
- **RN-FIJ-019 (Integridad de Claves de Negocio):** Todo registro en espera debe contar con código de cluster y código de solicitud Sisego consistentes.
- **RN-FIJ-020 (Enlace Bidireccional con Cotización Activa):** La bandeja debe proveer enlaces funcionales hacia `/getBandejaCotizacionIndividual` preservando el contexto del expediente.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se descompone en 1 historia atómica:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Monitoreo, Alertas y Reasignación de Proyectos en Espera de Cotización [HU-FIJ-036]
* **Propósito Operativo:** Proveer una consola reactiva y optimizada para auditar, monitorear y priorizar solicitudes de cotización retenidas en estado de espera (`estado = 0`), clasificando la criticidad del servicio entre enlace principal y respaldo, y facilitando la derivación ágil hacia la cotización activa.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB 295. Parámetros de ordenamiento y filtrado dinámico en cliente.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Filtrado de Cartera Retenida:** Recupera las solicitudes en estado de espera vinculando la central telefónica (MDF) con la contrata colaboradora asignada.
  - **Eje 2: Tipificación de Criticidad Operativa:** Interpreta la bandera `flg_principal` para estructurar los badges visuales diferenciando requerimientos troncales (Principal) de enlaces redundantes (Respaldo).
  - **Eje 3: Compilación Dinámica de Consola:** Ensambla la grilla interactiva `#data-table` con ordenamiento por fecha de registro para visibilizar cuellos de botella y riesgos de vencimiento de SLA.
* **Resultado y Efecto de Negocio:** Transparencia sobre los requerimientos retenidos en pre-cotización, prevención de incumplimientos de plazos comerciales con Sisego y despacho ágil hacia la formulación presupuestal.
* 📌 **Traza Legacy de Verificación:** Métodos `index()` y `tablaConsulta()` en `controllers/cf_cotizacion/C_bandeja_espera.php`, modelo `models/mf_cotizacion/m_bandeja_espera.php` y vista `views/vf_cotizacion/v_bandeja_espera.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Cotización Individual Sisegos (`/getBandejaCotizacionIndividual`):** Recibe las solicitudes priorizadas para formulación de presupuestos y dictamen de aprobación/rechazo.
2. **Tableros de Control de SLA Comercial:** Alimenta las métricas de tiempos de atención y cuellos de botella en la fase pre-cotización.
3. **Consola de Detalle de Obra (`/detallePI`):** Punto final de seguimiento cuando los proyectos en espera derivan en apertura de Itemplan formal.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Despliegue Exitoso de Cotizaciones en Espera (Happy Path)**
  * **Dado que** el Gestor de Obra accede con Permiso DB 295 a `/getBandejaEspera`,
  * **Cuando** se carga la página principal,
  * **Entonces** el sistema consulta los clusters en stand-by y despliega en `#data-table` la lista de cotizaciones con su código Sisego, contrata asignada, tipología (Principal o Respaldo) y fecha de registro.

* **Escenario 2: Restricción de Acceso por Permisos RBAC**
  * **Dado que** un usuario no facultado intenta acceder a `/getBandejaEspera`,
  * **Cuando** el sistema evalúa los permisos de sesión,
  * **Entonces** deniega el acceso emitiendo la excepción `MSG-FIJ-782` y redirige al panel inicial corporativo.

* **Escenario 3: Identificación Inmediata de Enlaces de Respaldo**
  * **Dado que** existen expedientes de cotización con `flg_principal = 1`,
  * **Cuando** se renderiza la grilla de auditoría,
  * **Entonces** la columna "TIPO" presenta el badge distintivo "RESPALDO" permitiendo al operador priorizar el enlace sobre contingencias comerciales.
