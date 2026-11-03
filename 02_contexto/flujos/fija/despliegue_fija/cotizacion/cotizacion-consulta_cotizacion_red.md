---
flow_id: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
name: "Consulta Cotización RED"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 432
permission_parent_id: 230
module_id: 2
route: "/bandejaCotizacionRed"
legacy_controller: "cf_cotizacion/C_bandeja_consulta_cotizacion_red"
legacy_view: "vf_cotizacion/v_bandeja_consulta_cotizacion_red"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-039"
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
    - "HU-FIJ-039"
legacy_trace:
  route: "/bandejaCotizacionRed"
  controller: "C_bandeja_consulta_cotizacion_red"
  method: "index"
  permission_db_id: 432
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_bandeja_consulta_cotizacion_red"]
---

# Consulta Cotización RED (`/bandejaCotizacionRed`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJACOTIZACIONRED`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_consulta_cotizacion_red.php`  
> **Permiso ID:** `432` (`Consulta Cotizacion RED`, Padre: `230` - `Cotización`, Módulo: `2`) | **Ruta:** `/bandejaCotizacionRed`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-039`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Consulta Cotización RED** (`/bandejaCotizacionRed`) constituye la consola centralizada de fiscalización, auditoría técnica y seguimiento del universo de cotizaciones de infraestructura de Red Fija (despliegue de fibra óptica, ampliaciones de red troncal/distribución y obras paquetizadas asociadas).

Permite a los Gestores de Obra de Telefónica, jefes de obra de empresas colaboradoras (EECC) y auditores técnicos consultar la cartera de cotizaciones registradas, evaluar los costos valorizados de mano de obra y materiales, auditar la bitácora histórica de transiciones de estado en el diálogo modal `#modalLogCotizacion` y exportar sábanas consolidadas en Excel para control presupuestal y conciliación de obra.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación en plataforma con Permiso DB 432 y consulta de la bandeja con filtros combinados.
- **Fin del Flujo:** Renderizado de la grilla de expedientes con costos discriminados, visualización del historial en modal `#modalLogCotizacion` o descarga del reporte en formato Excel.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92] | Jefe de Obra EECC Perfil Analista de Cotizaciones [91] | Validador PQT Perfil Jefatura Regional [51] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Búsqueda y Filtrado Multicriterio** | **A / R** | **A / R** | C | **S** (Aplica filtros RBAC y renderiza grilla) |
| **2. Selección en Cascada de Subproyectos** | **A / R** | **A / R** | C | **S** (Puebla selector secundario asíncronamente) |
| **3. Auditoría Forense de Historial** | **A / R** | C | **A / R** | **S** (Recupera bitácora y despliega modal) |
| **4. Descarga de Expediente PDF** | **A / R** | **A / R** | C | **S** (Sirve binario oficial de la cotización) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado en la plataforma con Permiso DB 432 habilitado.
2. Selección contextual de empresa colaboradora para perfiles de contrata (`eeccSession`).
3. Existencia de cotizaciones registradas en la tabla transaccional de cotizaciones de Red Fija.

### 2.2 Catálogo de Criterios de Filtrado y Modal de Auditoría
- **Filtros de Búsqueda:** Proyecto (`#proyecto`), Subproyecto (`#subProyecto`), Empresa Colaboradora (`#selectEECC`), Estado de Cotización (`#selectEstado`), Código de Itemplan (`#txtItemplan`), Rango de Fechas (`#txtFechaInicio`, `#txtFechaFin`).
- **Modal de Trazabilidad Histórica (`#modalLogCotizacion`):** Expone la bitácora completa de eventos (`#contTablaLogCotizacion`) que incluye fecha/hora, usuario, estado previo, estado nuevo y observaciones técnicas.

### 2.3 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | Naturaleza Operativa |
| :--- | :--- | :--- | :--- |
| `PDT COTIZACION` | Monitoreo en bandeja | `PDT COTIZACION` | Consulta pasiva de supervisión de plazos; preserva estado. |
| `COTIZADO` | Auditoría de importes y log | `COTIZADO` | Verificación de importes MO/MAT sin alteración transaccional. |
| `APROBADO` | Verificación de validación | `APROBADO` | Fiscalización de aprobación emitida por el Validador PQT. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Consulta y Filtrado Multicriterio de Cotizaciones de Red Fija
1. El operador ingresa a `/bandejaCotizacionRed`.
2. El sistema recupera los proyectos y empresas colaboradoras habilitadas según perfil.
3. El usuario aplica filtros por subproyecto, estado, Itemplan o rango de fechas y pulsa "Consultar".
4. El backend compila la consulta relacional y renderiza la grilla `#contTabla`.
5. La grilla expone: correlativo, Itemplan, EECC, jefatura, costo MO, costo MAT, costo total, estado y botón de acciones.

### 3.2 Modalidad 2: Auditoría de Historial de Estados en Modal (`#modalLogCotizacion`)
1. El usuario pulsa el icono de historial en una fila de la grilla.
2. Se activa el diálogo modal `#modalLogCotizacion`.
3. El sistema invoca el endpoint de log y popula `#contTablaLogCotizacion`.
4. El auditor examina las marcas temporales, usuarios actuantes y motivos de rechazo u observación.

### 3.3 Modalidad 3: Exportación Masiva de Cartera a Hoja de Cálculo (Excel)
1. El operador aplica los filtros deseados en cabecera.
2. Pulsa el botón "Exportar a Excel".
3. El backend procesa el dataset completo respetando los filtros activos.
4. Se descarga la planilla Excel con la discriminación de importes y metadatos de obra.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Acceso a Consulta Cotización RED]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> CargarCatalogos["Cargar Proyectos, EECC y Filtros Disponibles"]
    CargarCatalogos --> FormFiltros["Seleccionar Criterios de Búsqueda (Proyecto, EECC, Fechas, Itemplan)"]
    FormFiltros --> EjecutarConsulta["Ejecutar Consulta en Base de Datos"]
    EjecutarConsulta --> RenderGrilla["Desplegar Grilla de Cotizaciones (#contTabla)"]
    
    RenderGrilla --> OpcionUsuario{"¿Qué Acción Desea Realizar el Usuario?"}
    
    OpcionUsuario -- "Auditar Historial de Estados" --> AbrirModal["Abrir Modal Log Cotización (#modalLogCotizacion)"]
    AbrirModal --> ConsultarLog["Recuperar Trazabilidad Histórica (#contTablaLogCotizacion)"]
    ConsultarLog --> CerrarModal["Cerrar Modal y Retornar a Grilla"]
    CerrarModal --> RenderGrilla
    
    OpcionUsuario -- "Exportar a Excel" --> GenerarExcel["Solicitar Exportación con Filtros Activos"]
    GenerarExcel --> DescargarExcel["Descargar Hoja de Cálculo Consolidada"]
    DescargarExcel --> Fin([🔴 Fin: Consulta y Exportación Exitosa])
    
    OpcionUsuario -- "Modificar Filtros" --> FormFiltros
```

### 4.2 Diagrama de Secuencia E2E de Consulta y Auditoría
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP / EECC
    participant UI as Consola Web (/bandejaCotizacionRed)
    participant Backend as Servidor Backend HubLean
    participant DB as Repositorio Base de Datos Transaccional

    Gestor->>UI: Accede a la consola de cotizaciones de red
    UI->>Backend: Verificar sesión activa y privilegios de consulta de cotizaciones
    Backend->>DB: Consultar proyectos y contratistas autorizadas
    DB-->>Backend: Retornar catálogos maestros
    Backend-->>UI: Renderizar vista v_bandeja_consulta_cotizacion_red
    
    Gestor->>UI: Selecciona filtros y presiona "Consultar"
    UI->>Backend: Enviar petición de filtrado (getCotizacionesRed)
    Backend->>DB: Consultar cotizaciones en planobra y tablas de red fija
    DB-->>Backend: Retornar registros coincidentes con costos valorizados
    Backend-->>UI: Renderizar grilla interactiva #contTabla
    
    opt Auditoría de Historial de Estados
        Gestor->>UI: Pulsa icono de bitácora en fila de cotización
        UI->>Backend: Solicitar log histórico (getLogCotizacion)
        Backend->>DB: Consultar eventos en log_cotizacion
        DB-->>Backend: Retornar registros de auditoría
        Backend-->>UI: Desplegar historial en modal #modalLogCotizacion
    end

    opt Exportación de Reporte Excel
        Gestor->>UI: Pulsa botón "Exportar a Excel"
        UI->>Backend: Solicitar compilación de planilla Excel
        Backend->>DB: Recuperar universo de registros filtrados
        DB-->>Backend: Retornar matriz de datos
        Backend-->>UI: Descargar archivo Excel consolidado
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Cotizaciones y Selectores de Filtrado
- `#proyecto`: Selector maestro de proyecto de Red Fija.
- `#subProyecto`: Selector en cascada de subproyecto técnico.
- `#selectEECC`: Selector de empresa colaboradora asignada.
- `#selectEstado`: Filtro por estado operativo de la cotización.
- `#txtItemplan`: Campo de texto para búsqueda puntual por código de obra.
- `#txtFechaInicio`, `#txtFechaFin`: Selectores de rango temporal de registro.
- `#contTabla`: Contenedor principal de la grilla de resultados.

### 5.2 Diálogos Modales y Componentes de Trazabilidad
- `#modalLogCotizacion`: Diálogo modal para visualización del historial de auditoría de la cotización.
- `#contTablaLogCotizacion`: Tabla interactiva interna del modal con el registro cronológico de estados y usuarios.

### 5.3 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_bandeja_consulta_cotizacion_red.php`
- **Vista Legacy:** `vf_cotizacion/v_bandeja_consulta_cotizacion_red.php`
- **Modelos SQL Legacy:** `mf_cotizacion/m_registrar_cotizacion.php`, `mf_ejecucion/M_generales.php`, `mf_utils/m_utils.php`
- **Operaciones:**
  - `index()`: Valida sesión, evalúa Permiso DB 432 y renderiza la pantalla principal con catálogos.
  - `getCotizacionesRed()`: Ejecuta la consulta relacional con filtros dinámicos.
  - `getLogCotizacion()`: Recupera la bitácora de auditoría para `#modalLogCotizacion`.
  - `exportarCotizacionesRed()`: Genera la sábana de cotizaciones en Excel.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad o Pérdida de Sesión** | `MSG-FIJ-001` | Sesión inactiva o expirada en el sistema | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 432 | Seguridad y Accesos TI | Inhabilita controles y restringe visualización | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Rango Cronológico Inválido** | `MSG-FIJ-066` | Fecha de inicio posterior a fecha de fin | Validación Funcional | Bloquea el envío y resalta controles | `"La fecha inicio no puede ser mayor a la fecha fin."` |
| **Fechas Futuras Prohibidas** | `MSG-FIJ-065` | Fecha ingresada posterior al día en curso | Validación Funcional | Ajusta la fecha al día de hoy y emite advertencia | `"No se permiten fechas futuras."` |
| **Fallo al Cargar Subproyectos** | `MSG-FIJ-070` | Inconsistencia al consultar cascada | Soporte de Datos e Integración | Muestra notificación y deja selector en blanco | `"No se pudo obtener los subproyectos"` |
| **Fallo al Recuperar Historial** | `MSG-FIJ-076` | Error de conexión al consultar bitácora modal | Soporte de Datos e Integración | Muestra notificación de advertencia | `"No se pudo obtener el historial"` |
| **Consulta Completada con Éxito** | `MSG-FIJ-068` | Registros filtrados y renderizados en grilla | Gestión de Operaciones | Despliega los expedientes coincidentes | `"Consulta de cotizaciones de Red Fija completada con éxito."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 432 bajo el agrupador 230.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Las consultas y descargas quedan registradas en las bitácoras pasivas de auditoría.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** Las cotizaciones reflejan fielmente el ciclo de vida de Red Fija.
- **`RN-FIJ-002` (Control de Presupuesto y Baremos de Red):** La visualización de costos contrasta los importes declarados contra precios normativos vigentes.
- **`RN-FIJ-015` (Validación de Tipología de Proyecto):** La consola segrega las cotizaciones pertenecientes al despliegue de Red Fija frente a obras de mantenimiento.
- **`RN-FIJ-016` (Auditoría de Demoras en Aprobación):** La bitácora en modal permite detectar dilaciones injustificadas en la aprobación.
- **`RN-FIJ-017` (Carácter Informativo y No Mutacional):** La bandeja actúa exclusivamente como consola de consulta, auditoría y exportación sin mutar estados directamente.
- **`RN-FIJ-018` (Consistencia de Asignación por EECC):** Los usuarios de contrata visualizan únicamente las cotizaciones adjudicadas a su empresa colaboradora.
- **`RN-FIJ-019` (Integridad de Totales Presupuestales):** El costo total de la cotización debe equivaler exactamente a la suma del costo de materiales más el costo de mano de obra.
- **`RN-FIJ-020` (Enlace Bidireccional con Detalle de Obra):** La consola y los expedientes PDF proveen enlaces hacia la gestión integral de obra preservando el código del Itemplan.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta, Auditoría de Log y Exportación de Cotizaciones RED [HU-FIJ-039]
* **Propósito Operativo:** Proveer una consola centralizada para consultar y filtrar la cartera de cotizaciones de Red Fija, auditar el desglose de costos MO/MAT, consultar el historial cronológico de transiciones en diálogo modal y descargar la sábana consolidada en Excel.
* **Criterios de Entrada:** Usuario con Permiso DB `432`. Criterios de filtrado válidos.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación y Normalización de Filtros:** Comprueba coherencia de fechas y aplica restricciones de EECC por sesión.
  - **Eje 2: Renderizado Interactivo:** Puebla `#contTabla` con 15 columnas normativas y botones de acción.
  - **Eje 3: Inspección Histórica:** Abre modal `#modalLogCotizacion` para auditar el ciclo de vida del Itemplan.
* **Resultado y Efecto de Negocio:** Supervisión transparente de la cartera de cotizaciones para gestores de Telefónica y contratistas.
* 📌 **Traza Legacy de Verificación:** Controlador `C_bandeja_consulta_cotizacion_red.php`, vista `v_bandeja_consulta_cotizacion_red.php` y modelo `m_registrar_cotizacion.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Control Presupuestal y Facturación:** Proporciona los totales consolidados de mano de obra y materiales para conciliación con finanzas.
2. **Supervisión de Cumplimiento de Contratistas:** Permite medir la oportunidad y tiempos de respuesta de las empresas colaboradoras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa con Filtros Combinados
* **Dado que** el operador accede con Permiso DB `432` a `/bandejaCotizacionRed`,
* **Cuando** selecciona un subproyecto y rango de fechas válido y presiona Consultar,
* **Entonces** el sistema compila la grilla de cotizaciones y presenta los totales presupuestales discriminados.

#### Escenario 2: Restricción por Inconsistencia de Fechas
* **Dado que** se ingresa una fecha de inicio mayor a la fecha de fin,
* **Cuando** se solicita la consulta,
* **Entonces** el sistema bloquea el envío y muestra la advertencia: `"La fecha inicio no puede ser mayor a la fecha fin."`.
