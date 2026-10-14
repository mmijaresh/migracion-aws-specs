---
id: FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD
route: getBandejaAtencionSolicitud
permission_db_id: 129
module_id: 2
name: Bandeja de Atención de Solicitudes VR
domain: fija
application: Plan Obra 2.0 / HubLean
version: 2.0.0
status: OFICIAL_REMEDIADO
controller_target: cf_liquidacion/C_bandeja_atencion_solicitud_vr
controller_file: C_bandeja_atencion_solicitud_vr.php
primary_view: vf_liquidacion/v_bandeja_atencion_solicitud_vr
  child_stories:
    - "HU-FIJ-215"
    - "HU-FIJ-216"
participants:
  - Analista Logística VR
  - Inspector de Campo / Coordinador EECC
  - HubLean Core Engine (Spring Boot 3 / API Gateway)
  - Repositorio Aurora PostgreSQL / MySQL PlanObra
---

# Flujo Oficial de Proceso: Bandeja de Atención de Solicitudes VR

> **Código de Flujo:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Ruta Canónica de Entrada:** `/getBandejaAtencionSolicitud`  
> **Controlador PHP Legacy:** `controllers/cf_liquidacion/C_bandeja_atencion_solicitud_vr.php`  
> **Vista Principal:** `views/vf_liquidacion/v_bandeja_atencion_solicitud_vr.php`  
> **Permiso DB Vinculado:** `129` (`ID_PERMISO_HIJO_BANDEJA_ATENCION_SOLICITUD_VR`, Padre: `229 - Gestion VR`)  
> **Dominio Arquitectónico:** Fija (`fija`)  
> **Certeza Empírica:** 100% verificado contra código fuente físico, traza RAG `trace_getBandejaAtencionSolicitud.md` y base de datos operacional.

---

## 1. Identificación y Control de Accesos

### 1.1 Resumen Ejecutivo y Propósito
El módulo de **Bandeja de Atención de Solicitudes VR** proporciona la consola operacional unificada para el monitoreo, auditoría, filtrado multidimensional y seguimiento del estado de atención de las solicitudes de Vales de Reserva (VR) asignadas a obras y Proyectos de Red Fija. Permite a los gestores logísticos y coordinadores validar el nivel de atención (Parcial, Pendiente, Rechazada, Total), auditar la sincronización con robots RPA de abastecimiento y destripar el desglose de materiales, cantidades solicitadas versus aprobadas y comentarios técnicos registrados por el validador en modal interactivo.

### 1.2 Actores y Matriz de Roles (RBAC)
| Actor / Rol | Ámbito de Intervención | Responsabilidades y Permisos |
|---|---|---|
| **Analista Logística VR** | Operador Principal | Aplica filtros por Jefatura SAP, EECC, Fase, Tipo de Solicitud y Estado de Atención; audita el estado de abastecimiento y despachos de materiales. |
| **Inspector de Campo / Coordinador EECC** | Supervisor de Obra | Realiza seguimiento de las órdenes de pedido asociadas a sus contratas, consultando las cantidades aprobadas y justificaciones de rechazo. |
| **HubLean Core Engine** | Orquestador Backend | Resuelve el control de acceso con Permiso DB `129`, ejecuta las agregaciones SQL sobre `solicitud_vale_reserva` y formatea las respuestas JSON para la grilla. |
| **Repositorio Transaccional** | Capa de Persistencia | Almacena y procesa las relaciones entre `solicitud_vale_reserva`, `material`, `planobra`, `jefatura_sap`, `empresacolab` y `log_solicitud_vr`. |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** Sesión activa en HubLean / Plan Obra con token JWT vigente y claims del dominio `FIJA`.
2. **Permiso de Seguridad RBAC:** Asignación obligatoria del Permiso DB `129` (`ID_PERMISO_HIJO_BANDEJA_ATENCION_SOLICITUD_VR`). Usuarios sin sesión son redirigidos a la pantalla de login.
3. **Existencia de Solicitudes:** La bandeja extrae solicitudes registradas en `solicitud_vale_reserva` vinculadas a un Itemplan válido en `planobra`.
4. **Integridad de Catálogos:** Jefaturas SAP activas en `jefatura_sap`, contratistas vigentes en `empresacolab` y fases operativas habilitadas en `fase`.

### 2.2 Catálogo Maestro de Estaciones Técnicas (SSOT Red Fija)
El seguimiento de Vales de Reserva y materiales impacta sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido y empalmes) |
| 06 | `OC FO` | Solicitud / Orden de Compra Fibra Óptica |
| 07 | `ENERGIA` | Sistemas de fuerza y tableros de energía |
| 08 | `MULTIPAR` | Red de Cobre / Pares de abonado |
| 09 | `INST. TROBA` | Instalación de Trobadas HFC |
| 10 | `INTEGRACION TROBA` | Integración y comisión de Trobas |
| 11 | `PIN` | Planta Interna (Salas MDF / Core) |
| 12 | `PART. OPTICA` | Partidas de empalme y medición óptica |
| 13 | `UM` | Última Milla de cliente final |
| 14 | `AT. CLIENTE` | Atención técnica y acometida |
| 15 | `FO_ALIM` | Fibra Óptica Alimentadora |
| 16 | `FO_DIST` | Fibra Óptica Distribuidora |
| 17 | `ODF` | Distribuidor de Fibra Óptica (Optical Distribution Frame) |
| 18 | `RETIRO_CABLE` | Desmontaje y retiro de infraestructura en desuso |
| 19 | `RUTA FO` | Canalización y troncales de fibra óptica |
| 20 | `LICENCIA` | Gestiones municipales y permisos viales |
| 21 | `ADICIONALES_EXTRA` | Obras complementarias no estandarizadas |
| 22 | `MANTENIMIENTO` | Mantenimiento preventivo y correctivo |
| 23 | `RUTA COAX` | Canalización y tendido coaxial |
| 24 | `TRANSPORTE` | Enlaces de alta capacidad / Backhaul |
| 25 | `POSTE` | Izado y mantenimiento de posteado |
| 26 | `INFRAESTRUCTURA` | Obras civiles, cámaras y canalizaciones |
| 27 | `SIN TAPA` | Regularización de buzones sin tapa |
| 28 | `TAPA DAÑADA` | Sustitución de tapas de buzón deterioradas |

### 2.3 Catálogo de Componentes UI y Estados de Atención VR
| Selector / Componente UI | Tipo de Control | Comportamiento y Origen de Datos |
|---|---|---|
| `#cmbJefatura` | Dropdown Select2 | Jefaturas SAP obtenidas desde `m_utils::getJefaturaSapCmb`. |
| `#cmbEcc` | Dropdown Select2 | Contratistas EECC activas desde `m_utils::getAllEECC` (excluyendo IDs 5, 6, 9, 12). |
| `#selectFase` | Dropdown Select2 | Fases anuales activas desde `m_utils::getAllFase` (`estado = 1`, `idFase != 1`). |
| `#cmbTipoSolicitud` | Dropdown Select2 | Tipos de solicitud de Vale de Reserva desde `m_utils::getTipoSolicitud`. |
| `#cmbTipoAtencion` | Dropdown Select2 | Estado de atención de la solicitud (1: Parcial, 2: Pendiente, 3: Rechazada, 4: Total). |
| `#txtItemPlan` | Input Text (maxlength 13) | Búsqueda puntual por código único de Itemplan. |
| `#btnConsultar` | Botón Primario (`onclick`) | Ejecuta la función JavaScript `filtrarBandejaSolicitudVr()`. |
| `#data-table` | Grilla Dinámica DataTable | Tabla principal que lista las solicitudes VR agrupadas por código y PTR. |
| `#modalCheck` | Modal Diálogo Emergente | Contenedor emergente para auditoría de detalle de materiales (`#contCheck`). |
| `#consultaModal` | Grilla DataTable Interna | Tabla secundaria dentro del modal que desglosa partidas de materiales de la solicitud. |

#### Matriz de Estados Operativos de Atención VR
| Código Estado | Denominación Estado | Color Distintivo | Lógica de Determinación en BD |
|:---:|:---|:---:|:---|
| `1` | `Atención Parcial` | Amarillo (`#FFE033`) | Solicitud cuenta con materiales validados y materiales rechazados simultáneamente (`countValidados > 0 AND countRechazados > 0 AND countPendientes = 0`). |
| `2` | `Atención Pendiente` | Estándar (Blanco/Gris) | Solicitud cuenta con al menos un material pendiente de evaluación (`countPendientes > 0`). |
| `3` | `Atención Rechazada` | Rojo Claro (`#F6A5A5`) | Todos los materiales evaluados han sido desestimados (`countRechazados > 0 AND countValidados = 0`). |
| `4` | `Atención Total` | Verde (`#8CE857`) | Todos los materiales de la solicitud han sido aprobados satisfactoriamente (`countValidados > 0 AND countRechazados = 0`). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa en Modalidad Consulta y Filtrado Multidimensional
1. **Paso 1 (Acceso e Inicialización de la Consola):** El usuario navega hacia `/getBandejaAtencionSolicitud`. El controlador backend `C_bandeja_atencion_solicitud_vr::index()` valida la existencia de sesión activa (`usernameSession`); si es nula, redirige inmediatamente a `/login`.
2. **Paso 2 (Poblado de Selectores Maestros):** Se evalúan los permisos RBAC (`ID_PERMISO_HIJO_BANDEJA_ATENCION_SOLICITUD_VR = 129`) y se consultan los catálogos en base de datos para poblar los filtros `#cmbJefatura`, `#cmbEcc`, `#selectFase` y `#cmbTipoSolicitud`.
3. **Paso 3 (Ejecución de Filtro Asíncrono):** El usuario define criterios (o deja en blanco para listado general) y presiona el botón CONSULTAR. La función `filtrarBandejaSolicitudVr()` captura los valores seleccionados y despacha una petición AJAX POST hacia `/filtrarBandejaConsultaSolicitudVr`.
4. **Paso 4 (Cálculo Agregado y Renderizado):** El backend ejecuta `m_solicitud_Vr::getBandejaSolicitudVr(...)`, calculando mediante subconsultas SQL los conteos de materiales (`countPendientes`, `countRechazados`, `countValidados`), el tiempo de atención transcurrido (`TIMEDIFF`), la sincronización con robots RPA (`RPA 100%` vs `CHECK RPA PENDIENTE`) y actualiza el contenedor `#contTabla` reinicializando `#data-table`.

### 3.2 Operativa en Modalidad Auditoría de Detalle de Materiales (Modal `#modalCheck`)
1. **Paso 1 (Selección de Fila y Disparo de Modal):** En la grilla principal, el operador identifica la orden y hace clic sobre el enlace con ícono de llave (`zmdi-wrench`).
2. **Paso 2 (Captura de Atributos HTML):** La función JS `getMaterialModal(btn)` extrae los atributos `data-itemplan`, `data-ptr`, `data-codigo` y `data-vr` del elemento presionado.
3. **Paso 3 (Petición Asíncrona de Detalle):** Se transmite una solicitud AJAX POST hacia `/getMaterialModal` enviando los 4 parámetros clave.
4. **Paso 4 (Construcción Dinámica de Partidas):** El método `getTablaMaterial()` invoca a `m_solicitud_Vr::getDetalleMaterialesVR(...)`, obteniendo el listado de materiales, cantidades (`cantidadInicio`, `cantidadFin`), descripciones técnicas, estado de validación individual (`VALIDADO` o `RECHAZADO`) y comentarios de auditoría registrados en `log_solicitud_vr`.
5. **Paso 5 (Despliegue y Consulta en Modal):** La respuesta JSON inyecta el HTML en `#contCheck`, actualiza el encabezado `#titulo` con el Itemplan en color rojo, abre la ventana `#modalCheck` e inicializa la tabla interna `#consultaModal`. El usuario inspecciona la justificación y cierra el modal mediante el botón Cerrar (`data-dismiss="modal"`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_filtro ["1. Acceso y Filtrado Multidimensional"]
        A(["🟢 Inicio: Acceso a /getBandejaAtencionSolicitud"]) --> val_rbac{"¿Cuenta con Permiso DB 129?"}
        val_rbac -- "No" --> blk_auth["🔴 Bloqueo: Redirección a Login"]
        val_rbac -- "Sí" --> load_console["📋 Cargar Consola y Listas Maestras (Jefatura, EECC, Fase, Tipo)"]
        load_console --> set_filters["🔍 Ajustar Criterios de Filtro (#cmbJefatura, #cmbEcc, #selectFase, #cmbTipoAtencion, #txtItemPlan)"]
        set_filters --> click_consult["⚡ Clic en Botón CONSULTAR"]
        click_consult --> exec_ajax_filter["📡 Petición AJAX POST /filtrarBandejaConsultaSolicitudVr"]
        exec_ajax_filter --> calc_aggregations["⚙️ Ejecutar Consulta Agregada en solicitud_vale_reserva"]
        calc_aggregations --> render_grid["📊 Renderizar Grilla Principal de Solicitudes VR (#data-table)"]
    end

    subgraph sub_detalle ["2. Auditoría de Detalle de Materiales"]
        render_grid --> click_inspect["🔧 Clic en Ícono de Llave (zmdi-wrench en fila)"]
        click_inspect --> extract_data["📦 Extraer data-itemplan, data-ptr, data-codigo y data-vr"]
        extract_data --> exec_ajax_modal["📡 Petición AJAX POST /getMaterialModal"]
        exec_ajax_modal --> query_materials["⚙️ Consultar Detalle de Materiales en m_solicitud_Vr::getDetalleMaterialesVR"]
        query_materials --> render_modal_table["📋 Generar Grilla de Materiales (#consultaModal)"]
        render_modal_table --> open_modal["🪟 Desplegar Ventana Modal de Consulta (#modalCheck)"]
        open_modal --> review_audit["👀 Revisión de Cantidades, Comentarios y Estados por Partida"]
        review_audit --> close_modal["❌ Clic en Botón Cerrar (data-dismiss='modal')"]
        close_modal --> render_grid
    end

    render_grid --> end_flow(["🔴 Fin: Monitoreo y Auditoría Concluidos"])
    blk_auth --> end_flow
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista Logística VR
    participant UI as Consola Web (/getBandejaAtencionSolicitud)
    participant Ctrl as Controlador Backend (C_bandeja_atencion_solicitud_vr)
    participant Model as Modelo Solicitud (m_solicitud_Vr)
    participant Utils as Modelo Utilidades (m_utils)
    participant DB as Repositorio BD (MySQL / Aurora)

    Operador->>UI: 1. Ingresa a /getBandejaAtencionSolicitud
    UI->>Ctrl: 2. GET index()
    Ctrl->>Ctrl: 3. Validar sesión activa (usernameSession) y Permiso DB 129
    Ctrl->>Utils: 4. Consultar Jefaturas, EECC, Fases y Tipos (getJefaturaSapCmb, getAllEECC, etc.)
    Utils->>DB: 5. SELECT en jefatura_sap, empresacolab, fase, tipo_solicitud
    DB-->>Utils: 6. Retornar listas maestras
    Ctrl-->>UI: 7. Renderizar vista v_bandeja_atencion_solicitud_vr con tabla vacía/inicial

    Operador->>UI: 8. Selecciona filtros y pulsa botón CONSULTAR
    UI->>Ctrl: 9. POST /filtrarBandejaConsultaSolicitudVr (idJefatura, idEmpresaColab, idFase, tipoAtencion, itemplan)
    Ctrl->>Model: 10. getBandejaSolicitudVr(itemplan, idJefatura, idEmpresaColab, idTipoSolicitud, idFase, tipoAtencion)
    Model->>DB: 11. SELECT con sumas condicionales y HAVING flgEstadoItemplan
    DB-->>Model: 12. Retornar dataset de solicitudes agrupadas
    Ctrl->>Ctrl: 13. Formatear tabla HTML con colores de atención y badges de robot RPA
    Ctrl-->>UI: 14. Respuesta JSON con tablaBandejaSolicitud
    UI->>UI: 15. Inyectar en #contTabla e inicializar #data-table

    Operador->>UI: 16. Clic en ícono de herramienta sobre una fila de Vale de Reserva
    UI->>Ctrl: 17. POST /getMaterialModal (itemplan, ptr, codigo, vr)
    Ctrl->>Model: 18. getDetalleMaterialesVR(itemplan, ptr, codigo, vr)
    Model->>DB: 19. SELECT en solicitud_vale_reserva JOIN tipo_solicitud LEFT JOIN material
    DB-->>Model: 20. Retornar partidas de materiales y estados
    Ctrl->>Ctrl: 21. Construir tabla HTML #consultaModal con comentarios de auditoría
    Ctrl-->>UI: 22. Retornar JSON con tablaCheck
    UI->>UI: 23. Inyectar HTML en #contCheck, actualizar #titulo y abrir #modalCheck
    Operador->>UI: 24. Clic en botón Cerrar y retorno a la consola
```

---

## 5. Trazabilidad E2E y Contratos de Integración

### 5.1 Endpoints Backend Analizados y Especificación de Contratos
| Ruta HTTP (`routes.php`) | Verbo | Método Controlador | Parámetros de Entrada | Formato de Salida | Propósito Operacional |
|---|:---:|---|---|:---:|---|
| `/getBandejaAtencionSolicitud` | `GET` | `index()` | Variables de sesión (`usernameSession`, `eeccSession`, `permisosArbol`) | `HTML` | Carga inicial de la consola, validación RBAC y renderizado de vista con catálogos. |
| `/filtrarBandejaConsultaSolicitudVr` | `POST` | `filtrarBandejaConsultaSolicitudVr()` | `idJefatura`, `idEmpresaColab`, `idTipoSolicitud`, `idFase`, `tipoAtencion`, `itemplan` | `JSON` | Consulta asíncrona filtrada con recálculo de estados de atención y tiempos. |
| `/getMaterialModal` | `POST` | `getMaterialModal()` | `itemplan`, `ptr`, `codigo`, `vr` | `JSON` | Obtiene la tabla HTML formateada de materiales y comentarios para el modal. |

### 5.2 Modelos SQL Invocados y Análisis de Persistencia
- **`m_solicitud_Vr::getBandejaSolicitudVr`:** Realiza un agrupamiento por `svr.codigo` y `svr.ptr` con múltiples `SUM(CASE ...)` para computar `countPendientes`, `countRechazados` y `countValidados`. Aplica cláusula `HAVING flgEstadoItemplan = COALESCE(?, flgEstadoItemplan)` para filtrar por el estado global de la solicitud.
- **`m_solicitud_Vr::getDetalleMaterialesVR`:** Obtiene el detalle granular por material (`material.id_material`), seleccionando la descripción breve (`textoBreveDesc`), cantidades y clasificando el estado individual (`VALIDADO`, `RECHAZADO` o `PENDIENTE`).
- **Tablas de Solo Lectura:** `empresacolab`, `fase`, `jefatura_sap`, `log_solicitud_vr`, `material`, `planobra`, `proyecto`, `solicitud_vale_reserva`, `subproyecto`, `tipo_solicitud`, `usuario`.
- **Tablas de Escritura:** Ninguna (módulo 100% de consulta y auditoría de gestión).

---

## 6. Matriz de Excepciones y Mensajes de Negocio

La siguiente matriz documenta las validaciones, códigos de excepción y mensajes formales del sistema alineados a la Fuente Única de Verdad (SSOT):

| Código Formal SSOT | Escenario de Disparo / Causa de Falla | Severidad | Comportamiento del Sistema y Mensaje al Usuario |
|---|---|:---:|---|
| `MSG-FIJ-621` | Usuario sin sesión válida al intentar acceder a la consola. | Bloqueante | Redirección inmediata a pantalla de login (`redirect('login','refresh')`). |
| `MSG-FIJ-622` | Usuario autenticado pero sin asignación del Permiso DB `129`. | Bloqueante | Ocultamiento de opciones en el árbol de navegación lateral (`lib_utils::getHTMLPermisos`). |
| `MSG-FIJ-623` | Búsqueda filtrada no arroja resultados coincidentes en base de datos. | Informativa | La grilla `#data-table` se inicializa vacía desplegando la leyenda estándar de DataTable sin registros disponibles. |
| `MSG-FIJ-624` | Solicitud VR presenta discrepancia en envío a robots RPA (`countMaterial != countSendRpa`). | Advertencia | Despliegue de etiqueta informativa `CHECK RPA PENDIENTE` en columna de robot para auditoría técnica. |
| `MSG-FIJ-625` | Todos los materiales de la solicitud han sido transmitidos a los robots RPA (`countMaterial == countSendRpa`). | Informativa | Despliegue de etiqueta de conformidad `RPA 100%` en la grilla principal. |
| `MSG-FIJ-626` | Intento de apertura de modal con parámetros vacíos o nulos de Itemplan/PTR. | Error | El modal `#modalCheck` no despliega partidas de materiales en `#contCheck`. |

---

## 7. Reglas de Negocio Aplicables

| Identificador RN | Título de la Regla | Dominio | Descripción Normativa de Negocio |
|---|---|:---:|---|
| `RN-GLO-001` | Control de Sesión y Autenticación Centralizada | Transversal | Toda petición hacia la consola web requiere validación de identidad y sesión activa del usuario operador. |
| `RN-GLO-002` | Autorización Basada en Roles (RBAC) | Transversal | El acceso a la bandeja de atención de solicitudes VR exige contar con el permiso DB ID `129` en el árbol de permisos de sesión. |
| `RN-FIJ-026` | Determinación Dinámica del Estado de Atención VR | Fija | El estado global de atención del Vale de Reserva se determina por la combinación de sus partidas: si todos están validados es Atención Total (4); si todos están rechazados es Atención Rechazada (3); si existen validados y rechazados sin pendientes es Atención Parcial (1); y si resta al menos uno por evaluar es Atención Pendiente (2). |
| `RN-FIJ-027` | Auditoría de Trazabilidad y Comentarios de Validación | Fija | Toda solicitud evaluada debe conservar en `log_solicitud_vr` el identificador del usuario validador, la fecha de atención y el comentario de justificación para consulta en el modal de detalle. |
| `RN-FIJ-028` | Verificación de Despacho Automatizado por Robot RPA | Fija | La bandeja debe certificar visualmente si el total de materiales del VR ha sido transmitido a los robots RPA de aprovisionamiento (`send_rpa = 1`), permitiendo priorizar contingencias manuales. |

---

## 8. Desacoplamiento INVEST en Microhistorias Atómicas

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multidimensional de Solicitudes VR [HU-FIJ-215]
* **Propósito Operativo:** Proveer al Analista Logística e Inspector de Campo una consola interactiva para explorar, filtrar y consultar el estado consolidado de las solicitudes de Vales de Reserva de materiales.
* **Criterios de Entrada:** Parámetros de búsqueda `idJefatura`, `idEmpresaColab`, `idTipoSolicitud`, `idFase`, `tipoAtencion` e `itemplan` capturados desde los selectores `#cmbJefatura`, `#cmbEcc`, `#selectFase`, `#cmbTipoSolicitud`, `#cmbTipoAtencion` y `#txtItemPlan`.
* **Lógica de Decisión:** Validar sesión activa y Permiso RBAC 129. Ejecutar consulta sobre `solicitud_vale_reserva` con agrupamiento por código y PTR, evaluando sumas condicionales (`countValidados`, `countRechazados`, `countPendientes`) para clasificar el estado de atención en Parcial, Pendiente, Rechazado o Total, y computando la bandera de robot RPA (`RN-FIJ-026`, `RN-FIJ-028`).
* **Resultado y Efecto:** Actualización asíncrona del contenedor `#contTabla` y renderizado de la grilla `#data-table` con los registros y semáforos de color correspondientes.
* 📌 *Traza Legacy:* Endpoints GET `/getBandejaAtencionSolicitud` (`index()`) y POST `/filtrarBandejaConsultaSolicitudVr` (`filtrarBandejaConsultaSolicitudVr()`) en `C_bandeja_atencion_solicitud_vr.php`.

#### Capacidad 2: Auditoría y Desglose de Detalle de Materiales por Solicitud VR [HU-FIJ-216]
* **Propósito Operativo:** Permitir la inspección granular de los materiales, cantidades solicitadas versus aprobadas, estados individuales de aprobación y comentarios de auditoría registrados para una solicitud de Vale de Reserva.
* **Criterios de Entrada:** Parámetros obligatorios `itemplan`, `ptr`, `codigo` y `vr` extraídos de los atributos `data-*` de la fila seleccionada.
* **Lógica de Decisión:** Invocar `m_solicitud_Vr::getDetalleMaterialesVR` para extraer las partidas de `solicitud_vale_reserva` asociadas al material, evaluando descripciones en catálogo y recuperando justificaciones desde `log_solicitud_vr` (`RN-FIJ-027`).
* **Resultado y Efecto:** Despliegue interactivo de la ventana modal emergente `#modalCheck` con la tabla `#consultaModal` inicializada para revisión del operador.
* 📌 *Traza Legacy:* Endpoint POST `/getMaterialModal` (`getMaterialModal()`) y método auxiliar `getTablaMaterial()` en `C_bandeja_atencion_solicitud_vr.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Gestión y Aprobación VR (`/liqui`):** Recibe las solicitudes validadas para formalizar la asignación del Vale de Reserva y habilitar la transición de la obra a estado `EN OBRA`.
2. **Robots RPA de Abastecimiento:** Procesan las solicitudes marcadas para aprovisionamiento automatizado en los sistemas de compras corporativos.
3. **Control de Liquidación de Materiales:** Consolida las cantidades finales efectivamente atendidas para el cálculo de costos y cierre contable de la obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta Exitosa con Filtro por Estado de Atención (Happy Path)**
  * **Dado que** el Analista Logística cuenta con sesión activa y Permiso DB 129 en la consola `/getBandejaAtencionSolicitud`,
  * **Cuando** selecciona el estado "Atención Total" en `#cmbTipoAtencion` y presiona el botón CONSULTAR,
  * **Entonces** el sistema envía la petición POST a `/filtrarBandejaConsultaSolicitudVr`, calcula las solicitudes con `countValidados > 0 AND countRechazados = 0` y despliega la grilla `#data-table` con filas resaltadas en color verde (`#8CE857`) y el indicador de RPA correspondiente.

* **Escenario 2: Inspección de Detalle de Materiales en Modal (Auditoría Granular)**
  * **Dado que** se listan solicitudes de Vale de Reserva en la grilla principal,
  * **Cuando** el usuario hace clic en el ícono de llave (`zmdi-wrench`) de una fila específica,
  * **Entonces** el sistema captura los atributos `data-itemplan`, `data-ptr`, `data-codigo` y `data-vr`, consulta el detalle en backend y despliega la modal `#modalCheck` mostrando la tabla `#consultaModal` con el detalle de materiales, cantidades y comentarios de auditoría.

---

## 9. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de borrador del flujo de atención de solicitudes VR. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: inclusión de las 28 Estaciones Técnicas, desglose de modalidades 3.1 y 3.2, estandarización de códigos de excepción SSOT (`MSG-FIJ-621` a `626`), reglas de negocio `RN-FIJ-026` a `028`, y desacoplamiento INVEST en microhistorias `HU-FIJ-215` y `HU-FIJ-216`. |
