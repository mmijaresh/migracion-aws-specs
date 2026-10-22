---
flow_id: "FL-FIJ-RT-CONSULTAITEMFAULTCOTI"
name: "Bandeja de Consulta de Cotización Individual (Sisego/Red)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 265
permission_parent_id: 230
module_id: 2
route: "/consultaItemfaultCoti"
legacy_controller: "cf_cotizacion/C_consulta_cotizacion_individual"
legacy_view: "vf_cotizacion/v_consulta_cotizacion_individual"
legacy_model: "mf_ejecucion/M_cotizaciones"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-035"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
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
---

# Consulta de Cotización Individual Sisego y Red (`/consultaItemfaultCoti`)

> **Identificador del Flujo:** `FL-FIJ-RT-CONSULTAITEMFAULTCOTI`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_consulta_cotizacion_individual.php`  
> **Permiso ID:** `185` (Padre: `224`, Módulo: `2`) | **Ruta:** `/consultaItemfaultCoti`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-035`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Consulta de Cotización Individual Sisego y Red** (`/consultaItemfaultCoti`) constituye la consola central de auditoría, trazabilidad y supervisión multidimensional de cotizaciones individuales del dominio Fija. Permite a los gestores de Telefónica, jefes de obra de contratistas (EECC), validadores paquetizados y gestores VR consultar la cartera completa de cotizaciones, inspeccionar fichas técnicas detalladas de clientes comerciales Sisego, auditar el historial íntegro de movimientos en bitácora, ajustar costos valorizados bajo perfil autorizado, reasignar centrales telefónicas MDF y descargar los expedientes técnicos comprimidos (KML, perfiles y memorias).

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación activa en el portal y carga inicial de la cartera de cotizaciones con Permiso DB 185.
- **Fin del Flujo:** Visualización de fichas de detalle, exportación de auditorías en bitácora, recalculo de importes valorizados o descarga del archivo comprimido ZIP de antecedentes técnicos.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor de Obra (TDP) [ID: 92]** | **X** | **X** | | | Monitorea la cartera de cotizaciones, audita montos acumulados y autoriza reasignaciones de central MDF. |
| **Jefe de Obra EECC [ID: 91]** | **X** | | **X** | | Consulta el avance de sus cotizaciones asignadas y descarga antecedentes técnicos (KML/perfiles). |
| **Validador PQT / Gestor VR [IDs: 51, 78]** | | | **X** | **X** | Realiza la revisión técnica de costos, audita bitácoras y edita costos unitarios con autorización formal. |
| **Sistema PlanObra / Core Fija** | | | | **X** | Valida permisos RBAC (Permiso DB 185), ejecuta consultas filtradas y renderiza los modales de trazabilidad. |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 185` (`/consultaItemfaultCoti`).
- **Permiso Agrupador Padre:** `ID: 224` (Gestión de Cotizaciones).
- **Módulo Funcional:** `ID: 2` (Plan de Obra / Red Fija).

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado en el sistema corporativo con rol activo y Permiso DB 185 asignado.
2. Existencia de registros de cotización en base de datos (`planobra`, `cotizacion_analisis`, `sisego_planobra`).
3. Disponibilidad del repositorio de almacenamiento para descarga de archivos técnicos (KML y perfiles).

### 2.2 Catálogo de Centrales Telefónicas (MDF) y EECC Asociadas
- Catálogo de zonificación de centrales MDF de Red Fija para asociación geográfica de empresas colaboradoras autorizadas.

### 2.3 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `PDT COTIZACION` | Monitoreo en consola | `PDT COTIZACION` | Consulta informativa sin cambio de estado. |
| `PDT COTIZACION` | Edición de Costos | `PDT COTIZACION` | Modificación de importes valorizados; preserva estado. |
| `PDT COTIZACION` | Reasignación de Central MDF | `PDT COTIZACION` | Modificación de nodo MDF; conserva estado. |
| `COTIZADO` | Consulta de Historial | `COTIZADO` | Auditoría de movimientos sin mutación de estado. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Consulta y Filtrado Multicriterio de Cotizaciones
El usuario autorizado accede a la consola `/consultaItemfaultCoti` y ejecuta búsquedas avanzadas:
- Filtros por **Subproyecto**, **Situación / Estado**, **Empresa Colaboradora (EECC)**, **Jefatura**, **Código Sisego**, **Código Cotización** y **Rango de Fechas**.
- Visualización de grilla consolidada `#data-table` con 18 columnas que muestran costos MO, costos MAT, central MDF, bandera robot y estado operativo.
- Herramientas de paginación, ordenamiento dinámico y exportación de la cartera en formatos tabulares para control gerencial.

### 3.2 Modalidad 2: Inspección de Detalle Sisego, Trazabilidad y Descarga Documental
Al interactuar con los botones de acción de cada cotización, el operador puede:
- **Detalle Solicitud Sisego (`#modalDatosSisegos`):** Visualizar razón social del cliente, dirección, zonal, trazado de red y ejecutivo comercial.
- **Historial de Movimientos (`#modalLogCotizacion`):** Inspeccionar la línea de tiempo completa de estados, usuario, perfil actuante y causales de rechazo/aprobación.
- **Descarga de Expediente ZIP (`#modalDocumentosFom`):** Descargar paquetes comprimidos conteniendo planos de diseño, perfiles técnicos y archivos KML.

### 3.3 Modalidad 3: Ajuste de Costos Valorizados y Reasignación de Central MDF
Bajo perfiles facultados de control y administración:
- **Edición de Costos (`#modalEditarCostos`):** Modificar importes de materiales, materiales de edificación y mano de obra, recalculando el costo total y registrando auditoría en `log_edit_costos_obra`.
- **Reasignación de MDF / EECC (`#modalEditarEmpresaColab`):** Cambiar la central telefónica en `#cmbMdf`, sincronizando la contrata asignada de acuerdo con la demarcación territorial.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola de Consulta Cotización"]) --> Filtro["Filtrar por Subproyecto / Estado / EECC / Sisego"]
    Filtro --> Consulta["Consultar Cotizaciones en Base de Datos"]
    Consulta --> Grilla["Desplegar Grilla con 18 Columnas Valorizadas"]
    
    Grilla --> Evaluacion{"¿Acción Requerida por el Operador?"}
    
    Evaluacion -- "Ver Detalle Sisego" --> ModalSisego["Abrir Modal Detalle Sisego (#modalDatosSisegos)"]
    ModalSisego --> RenderFicha["Visualizar Razón Social, Dirección y Trazado de Red"]
    RenderFicha --> FinFicha(["🔴 Fin: Consulta Realizada"])
    
    Evaluacion -- "Auditar Historial" --> ModalLog["Abrir Modal Historial de Movimientos (#modalLogCotizacion)"]
    ModalLog --> RenderLog["Desplegar Línea de Tiempo de Estados y Usuarios"]
    RenderLog --> FinLog(["🔴 Fin: Auditoría Realizada"])
    
    Evaluacion -- "Editar Costos" --> ValidarPermiso{"¿Cuenta con Rol Gestor VR / Admin?"}
    ValidarPermiso -- "No" --> Bloqueo["Bloquear Edición y Emitir Alerta de Acceso"]
    ValidarPermiso -- "Sí" --> ModalCostos["Abrir Modal Edición de Costos (#modalEditarCostos)"]
    ModalCostos --> GuardarCostos["Recalcular Costo Total y Persistir en Base de Datos"]
    GuardarCostos --> FinCostos(["🔴 Fin: Costos Actualizados"])
    
    Evaluacion -- "Reasignar MDF / EECC" --> ModalMDF["Abrir Modal Edición de Central MDF (#modalEditarEmpresaColab)"]
    ModalMDF --> GuardarMDF["Actualizar Central y Contratista en Base de Datos"]
    GuardarMDF --> FinMDF(["🔴 Fin: Central Reasignada"])
    
    Evaluacion -- "Descargar Expediente ZIP" --> Comprimir["Empaquetar Archivos KML y Memorias Técnicas"]
    Comprimir --> Descargar["Descargar Archivo Comprimido ZIP"]
    Descargar --> FinDescarga(["🔴 Fin: Expediente Descargado"])
```

### 4.2 Diagrama de Secuencia de Consulta y Auditoría
```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor de Obra / Validador
    participant UI as Consola Web (/consultaItemfaultCoti)
    participant Backend as Servidor Backend HubLean
    participant DB as Repositorio Base de Datos
    participant FS as Servidor de Archivos / S3

    Usuario->>UI: Accede a la consola de consulta cotización
    UI->>Backend: Cargar catálogos maestros y verificar privilegios de usuario
    Backend->>DB: Consultar catálogos maestros y permisos activos
    DB-->>Backend: Retornar datos de catálogos
    Backend-->>UI: Desplegar consola y grilla de cotizaciones
    
    Usuario->>UI: Selecciona cotización y pulsa "Ver Historial de Movimientos"
    UI->>Backend: Solicitar bitácora (getLogCotizacionInd)
    Backend->>DB: Consultar registros en log_cotizacion_ind
    DB-->>Backend: Retornar historial cronológico
    Backend-->>UI: Renderizar tabla de movimientos en modal
    
    opt Descarga de Expediente Técnico
        Usuario->>UI: Pulsa "Descargar Documentos Adjuntos"
        UI->>Backend: Solicitar empaquetado ZIP (zipArchivosForm)
        Backend->>FS: Recuperar perfiles técnicos y archivos KML
        FS-->>Backend: Entregar flujos binarios
        Backend->>Backend: Comprimir archivos en formato ZIP
        Backend-->>UI: Retornar URL temporal de descarga
        UI-->>Usuario: Descargar expediente técnico comprimido
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Cotizaciones y Selectores de Filtrado
- `#selectSubProyecto`: Selector desplegable de subproyectos de red fija.
- `#selectSituacion`: Filtro por estado operativo del expediente.
- `#selectEECC`: Selector de empresa colaboradora asignada.
- `#cmbJefatura`: Filtro territorial por jefatura zonal.
- `#inputSisego`: Campo de búsqueda directa por identificador Sisego.
- `#data-table`: Grilla reactiva con 18 columnas valorizadas (Itemplan, Sisego, Costo MO, Costo MAT, Total, Central, Estado, Acciones).

### 5.2 Diálogos Modales y Disparadores UI
- `#modalDatosSisegos`: Modal de detalle de solicitud comercial y trazado de red.
- `#modalLogCotizacion`: Modal de auditoría con tabla cronológica `#tablaLog`.
- `#modalDocumentosFom`: Diálogo de visualización y descarga de expedientes adjuntos.
- `#modalEditarCostos`: Modal de ajuste de importes valorizados MO/MAT.
- `#modalEditarEmpresaColab`: Modal de reasignación territorial con selector `#cmbMdf`.
- `Visor Geográfico:` No Aplica (Consola transaccional/presupuestal sin visor geográfico en esta vista).

### 5.3 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_consulta_cotizacion_individual.php`
- **Vista Legacy:** `vf_cotizacion/v_consulta_cotizacion_individual.php`
- **Modelo SQL Legacy:** `mf_ejecucion/M_cotizaciones.php`
- **Operaciones:**
  - `index()`: Valida permiso DB 185 (Padre 224), inicializa filtros y carga grilla inicial.
  - `filtrarCotizacionInd()`: Ejecuta consulta SQL relacional filtrada y devuelve JSON para `#data-table`.
  - `getDataDetalleCotizacionSisego()`: Recupera la ficha técnica comercial del requerimiento Sisego.
  - `getLogCotizacionInd()`: Consulta la bitácora transaccional para poblar `#tablaLog`.
  - `actualizarCostosCotiPo()`: Persiste ajustes de costos MO/MAT registrando bitácora en `log_edit_costos_obra`.
  - `updateEmpresaColab()`: Actualiza la central MDF y reasigna la contrata responsable.
  - `zipArchivosForm()`: Comprime archivos adjuntos (KML, perfiles) y genera descarga ZIP.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Caducidad de la sesión activa del operador en portal | `MSG-FIJ-771` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones transaccionales | "Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión." |
| Perfil sin permiso asignado para consultar cotizaciones | `MSG-FIJ-772` | `AUTH_PERM_DENIED_185` | Seguridad y Accesos | Deniega la carga de la vista y emite alerta de seguridad | "Acceso denegado: Se requiere Permiso DB 185 para consultar cotizaciones individuales." |
| Criterios de búsqueda sin registros en base de datos | `MSG-FIJ-773` | `DATA_NOT_FOUND` | Gestión de Operaciones | Limpia la grilla desplegando mensaje informativo | "No se encontraron cotizaciones individuales que coincidan con los filtros aplicados." |
| Invocación de detalle con parámetro nulo o erróneo | `MSG-FIJ-774` | `VAL_INVALID_CLUSTER` | Validación Funcional | Bloquea la apertura del modal y emite advertencia | "El código de cluster o cotización proporcionado no es válido." |
| Inexistencia física de expedientes en el servidor | `MSG-FIJ-775` | `FILE_ATTACHMENT_NOT_FOUND` | Gestión de Archivos | Cancela la compresión emitiendo alerta de error | "No se encontraron archivos adjuntos (KML o Perfiles) para generar el archivo comprimido." |
| Persistencia conforme de nuevos costos valorizados | `MSG-FIJ-776` | `UPDATE_COSTOS_SUCCESS` | Control Presupuestal | Recalcula total, guarda log y refresca grilla | "Los costos de la cotización fueron actualizados correctamente." |
| Actualización territorial confirmada en base de datos | `MSG-FIJ-777` | `UPDATE_MDF_SUCCESS` | Gestión de Operaciones | Reasigna central y contrata emitiendo notificación | "La central MDF y empresa colaboradora fueron reasignadas exitosamente." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 185 bajo el permiso padre 224.
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda modificación de costos, reasignación o consulta de detalle debe auditar usuario, fecha y estado previo.
- **RN-FIJ-001 (Invariante de Estados de Itemplan):** Las cotizaciones reflejan fielmente el ciclo de vida de Red Fija sin inconsistencias en sus transiciones.
- **RN-FIJ-002 (Control de Presupuesto y Partidas):** La edición manual de costos debe restringirse a roles de supervisión (Gestor VR) y validar consistencia frente a baremos.
- **RN-FIJ-015 (Validación de Evidencias Técnicas):** Todo expediente debe poseer memorias técnicas y archivos KML válidos para habilitar su descarga comprimida.
- **RN-FIJ-016 (Auditoría de Reasignaciones Territoriales):** El cambio de central telefónica MDF actualiza de forma automática y consistente la EECC responsable.
- **RN-FIJ-017 (Inmutabilidad de Expedientes Bloqueados):** Cotizaciones en estados terminales o cancelados no admiten ajustes en costos unitarios.
- **RN-FIJ-018 (Consistencia de Cálculo de Costo Total):** El costo total debe ser estrictamente igual a la suma de `costo_materiales` + `costo_mat_edif` + `costo_mo`.
- **RN-FIJ-019 (Auditoría de Bitácora de Costos):** Cualquier alteración en costos debe insertar un registro obligatorio en la tabla `log_edit_costos_obra`.
- **RN-FIJ-020 (Gobernanza de Indicador Robot):** La bandera Robot identifica si el expediente se gestiona mediante automatización RPA o intervención manual.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se descompone en 1 historia atómica:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Multicriterio, Visor de Detalles y Auditoría de Cotizaciones [HU-FIJ-035]
* **Propósito Operativo:** Proveer una consola integral y reactiva para consultar, filtrar y supervisar cotizaciones individuales de Sisego y Red Fija, permitiendo auditar la línea de tiempo de movimientos, examinar la ficha técnica del cliente, ajustar costos valorizados bajo rol autorizado, reasignar centrales MDF y descargar expedientes técnicos comprimidos en ZIP.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB 185. Criterios de búsqueda opcionales en cabecera por subproyecto, situación, EECC, jefatura, Sisego y rango de fechas.
* **Lógica de Decisión:** Consulta `planobra`, `cotizacion_analisis`, `sisego_planobra` y `central` aplicando filtros relacionales y totalizando costos MO/MAT. Permite abrir modales contextuales para consultar datos comerciales, auditar logs transaccionales, editar importes con recálculo automático y generar paquetes ZIP con planos KML.
* **Resultado y Efecto:** Despliegue consolidado de cotizaciones, visualización de trazabilidad y gobernanza integral del expediente técnico.
* 📌 *Traza Legacy:* Reemplaza `cf_cotizacion/C_consulta_cotizacion_individual/index`, `filtrarCotizacionInd`, `getDataDetalleCotizacionSisego`, `getLogCotizacionInd`, `actualizarCostosCotiPo`, `updateEmpresaColab`, `zipArchivosForm` y la vista `v_consulta_cotizacion_individual.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Detalle de Obra (`/detallePI`):** Recibe expedientes para supervisión integral del ciclo de ejecución física.
2. **Módulo de Gestión de Contratistas:** Refleja las reasignaciones de centrales y contratas ejecutadas desde la bandeja.
3. **Módulo de Finanzas y Control Presupuestal:** Consume los ajustes de costos valorizados registrados en bitácora para conciliación de inversiones.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Filtrado Multicriterio de Cotizaciones por Jefatura (Happy Path)**
  * **Dado que** el Gestor de Obra accede con Permiso DB 185 a `/consultaItemfaultCoti`,
  * **Cuando** selecciona una jefatura en `#cmbJefatura` y presiona "Filtrar",
  * **Entonces** el sistema consulta los registros coincidentes y despliega en la grilla `#data-table` las cotizaciones con sus costos valorizados, central MDF y estado actual.

* **Escenario 2: Auditoría Cronológica de Movimientos de Cotización**
  * **Dado que** el usuario selecciona una cotización en la grilla,
  * **Cuando** pulsa el botón "Historial de Movimientos",
  * **Entonces** el sistema abre `#modalLogCotizacion` y despliega la grilla cronológica de transiciones con fecha, usuario, perfil, estado origen/destino y comentarios.

* **Escenario 3: Edición de Costos Valorizados con Recálculo Automático**
  * **Dado que** un usuario con perfil Gestor VR accede a `#modalEditarCostos` para una cotización en estado pendiente,
  * **Cuando** modifica los valores de mano de obra y materiales y pulsa "Guardar Cambios",
  * **Entonces** el sistema recalcula el costo total, persiste los cambios en base de datos registrando la auditoría en `log_edit_costos_obra`, emite `MSG-FIJ-776` y refresca la grilla.

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-20 | Equipo de Arquitectura CoE | Documentación preliminar del flujo de consulta de cotización individual. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica integral a 8 secciones según SKILL.md: catálogo de zonificación, desglose de modalidades 3.1, 3.2 y 3.3, diagramas Mermaid con lenguaje 100% funcional de negocio, matriz SSOT de excepciones (`MSG-FIJ-771` a `777`), reglas de negocio (`RN-GLO-001`, `002`, `RN-FIJ-001`, `002`, `015..020`), y alineación INVEST 1:1 con 5 ejes operativos para microhistoria (`HU-FIJ-035`). |
