---
id: FL-FIJ-RT-PREAPROB
route: preAprob
permission_db_id: 12
module_id: 2
name: Bandeja de Pre-Aprobación de Órdenes de Trabajo (PO / PTR)
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
controller_target: cf_liquidacion/C_bandeja_pre_aprob
controller_file: C_bandeja_pre_aprob.php
primary_view: vf_liquidacion/v_bandeja_pre_aprob
child_stories:
  - "HU-FIJ-217"
  - "HU-FIJ-218"
participants:
  - Validador de Liquidación / Analista Logística
  - Supervisor EECC / Coordinador de Obra
  - HubLean Core Engine (Spring Boot 3 / API Gateway)
  - Repositorio Aurora PostgreSQL / MySQL PlanObra
---

# Flujo Oficial de Proceso: Bandeja de Pre-Aprobación de Órdenes de Trabajo (PO / PTR)

> **Código de Flujo:** `FL-FIJ-RT-PREAPROB`  
> **Ruta Canónica de Entrada:** `/preAprob`  
> **Controlador PHP Legacy:** `controllers/cf_liquidacion/C_bandeja_pre_aprob.php`  
> **Vista Principal:** `views/vf_liquidacion/v_bandeja_pre_aprob.php`  
> **Permiso DB Vinculado:** `12` (`ID_PERMISO_HIJO_BANDEJA_PRE_APROB`, Padre: `229 - Gestion VR`)  
> **Dominio Arquitectónico:** Fija (`fija`)  
> **Certeza Empírica:** 100% verificado contra código fuente físico, traza RAG `trace_preAprob.md` y base de datos operacional.

---

## 1. Identificación y Control de Accesos

### 1.1 Resumen Ejecutivo y Propósito
El módulo de **Bandeja de Pre-Aprobación PO** proporciona la consola operacional para la evaluación técnica, verificación de grafo y pre-aprobación de órdenes de trabajo (PO / PTR) en redes fijas. Permite a los validadores filtrar expedientes pendientes de aprobación de materiales (MAT) y mano de obra (MO) procedentes tanto de la web unificada (`origen = 1`, tabla `web_unificada_det`) como de la web PO (`origen = 2`, tabla `planobra_po`). Al pre-aprobar una orden, el sistema actualiza el estado operativo (`estado_po = 2` o `wud.estado = 01`), dispara el cálculo y asignación de presupuesto automático mediante `loadPresupuestoMatOnePtr` y prepara la orden para su posterior liquidación definitiva en `/liqui`.

### 1.2 Actores y Matriz de Roles (RBAC)
| Actor / Rol | Ámbito de Intervención | Responsabilidades y Permisos |
|---|---|---|
| **Validador de Liquidación / Analista Logística** | Operador Principal | Aplica filtros multidimensionales, revisa montos de materiales y mano de obra, evalúa tiempos de espera y ejecuta la pre-aprobación con asignación de grafo. |
| **Supervisor EECC / Coordinador de Obra** | Supervisor Externo | Supervisa que sus órdenes de trabajo cuenten con expedientes aprobados y asignación de presupuesto previo al inicio de faenas. |
| **HubLean Core Engine** | Orquestador Backend | Resuelve el control de acceso RBAC (Permiso DB `12`), ejecuta consultas agregadas complejas con uniones polimórficas (`web_unificada_det` y `planobra_po`) y gestiona la actualización de estados. |
| **Repositorio Transaccional** | Capa de Persistencia | Almacena y procesa las mutaciones en `planobra_po`, `web_unificada_det` y la auditoría en `log_planobra_po`. |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** Sesión activa en HubLean / Plan Obra con token JWT vigente y claims del dominio `FIJA`.
2. **Permiso de Seguridad RBAC:** Asignación obligatoria del Permiso DB `12` (`ID_PERMISO_HIJO_BANDEJA_PRE_APROB`). Usuarios sin permiso son redirigidos a la pantalla de login.
3. **Estado de Obra Elegible:** La obra vinculada a la PO no debe encontrarse en estados bloqueantes (`idEstadoPlan NOT IN (6: Cancelado, 4: En Obra, 23: Terminado, 10: Diseño Parcial, 5: Trunco)`).
4. **Solicitud de OC Atendida:** Para proyectos estándar, la obra debe contar con solicitud de Orden de Compra atendida (`po.solicitud_oc IS NOT NULL AND po.estado_sol_oc = 'ATENDIDO'`).

### 2.2 Catálogo Maestro de Estaciones Técnicas (SSOT Red Fija)
La pre-aprobación de órdenes de trabajo impacta sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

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

### 2.3 Catálogo de Componentes UI y Estados de Órdenes
| Selector / Componente UI | Tipo de Control | Comportamiento y Origen de Datos |
|---|---|---|
| `#selectSubProy` | Dropdown Select2 Múltiple | Subproyectos activos obtenidos desde `m_utils::getAllSubProyecto`. |
| `#selectEECC` | Dropdown Select2 Simple | Contratistas colaboradoras activas desde `m_utils::getAllEECC` (excluyendo IDs 5, 6, 9, 12). |
| `#selectFase` | Dropdown Select2 Simple | Fases anuales activas desde `m_utils::getAllFase` (`estado = 1`, `idFase != 1`). |
| `#selectZonal` | Dropdown Select2 Simple | Áreas zonales operativas desde `m_utils::getAllZonal`. |
| `#selectHasItemPlan` | Dropdown Select2 Simple | Filtro binario: con Itemplan asociado (`SI`) o sin asociar (`NO`). |
| `#selectEstado` | Dropdown Select2 Múltiple | Estados de orden de pedido (`001`, `002`, `003`, `004`, `005`). |
| `#selectMesEjec` | Dropdown Select2 Simple | Mes previsto de ejecución (`01` a `12`). |
| `#selectAno` | Dropdown Select2 Simple | Año calendario previsto de ejecución (2016 a 2022+). |
| `#selectArea` | Dropdown Select2 Simple | Tipo de área técnica (`MAT` para materiales, `MO` para mano de obra). |
| `#btnBuscar` | Botón Primario (`onclick`) | Ejecuta la función JavaScript `filtrarTabla()`. |
| `#data-table` | Grilla Dinámica DataTable | Grilla principal que lista las POs con montos, semáforos y acción de pre-aprobación. |

#### Matriz de Estados de PO y Origen Operativo
| Código Estado | Denominación Estado | Origen de Registro | Significado Operativo en el Flujo |
|:---:|:---|:---:|:---|
| `1` | `PENDIENTE` | Web PO (`planobra_po`) | Orden de pedido registrada en espera de validación de presupuesto. |
| `2` | `EN PROCESO` (Preaprobado) | Web PO (`planobra_po`) | PO pre-aprobada técnicamente con grafo y presupuesto asignado. |
| `001` / `01` | `ESTADO_APROB_01` | Web Unificada (`web_unificada_det`) | Registro de web unificada aprobado con grafo asignado. |
| `3` | `APROBADO` | Flujo Posterior (`/liqui`) | PO con Vale de Reserva asignado y pase formal a obra. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa en Modalidad Consulta y Filtrado Multidimensional
1. **Paso 1 (Acceso e Inicialización de la Consola):** El validador ingresa a `/preAprob`. El controlador backend `C_bandeja_pre_aprob::index()` autentica la sesión del usuario (`usernameSession`) y valida el Permiso DB `12` mediante `lib_utils::getHTMLPermisos`. En caso de denegación, redirige inmediatamente a `/login`.
2. **Paso 2 (Poblado de Catálogos de Filtro):** El sistema carga las listas maestras de EECC (`getAllEECC`), Zonales (`getAllZonal`), Subproyectos (`getAllSubProyecto`) y Fases (`getAllFase`), desplegando la cabecera de filtros.
3. **Paso 3 (Ejecución de Filtro Asíncrono):** El usuario ajusta los selectores y presiona el botón Buscar (`#btnBuscar`). La función `filtrarTabla()` desactiva el botón, activa el indicador de carga `#loadGif1` y envía una petición AJAX POST hacia `/getDataTablePre`.
4. **Paso 4 (Consulta Unificada y Renderizado):** El backend ejecuta `m_liquidacion::getPtrToLiquidacion(...)`, unificando mediante `UNION ALL` los registros de `web_unificada_det` (`origen = 1`) y `planobra_po` (`origen = 2`), calculando tiempos transcurridos (`horas`), estados de licencia municipal y tramas SAP, inyectando el HTML en `#contTabla` e inicializando `#data-table`.

### 3.2 Operativa en Modalidad Transaccional de Pre-Aprobación y Asignación de Grafo
1. **Paso 1 (Disparo de Pre-Aprobación):** En la grilla `#data-table`, el validador identifica la orden y pulsa el ícono de verificación `circle-check-128.png` contenido en el enlace con función `asignarGrafo(this)`.
2. **Paso 2 (Confirmación con Diálogo SweetAlert):** Se presenta un diálogo modal interactivo: *"¿Está seguro de actualizar el estado a Preaprobado? ¡Asegúrese de validar la información seleccionada!"*. Si el usuario cancela, el flujo finaliza sin mutaciones.
3. **Paso 3 (Extracción de Atributos y Petición AJAX):** Al confirmar, el script extrae los atributos `data-ptr`, `data-grafo`, `data-itemplan` y `data-origen`, compilando además los filtros actuales en pantalla y despacha una solicitud AJAX POST hacia `/updtTo01`.
4. **Paso 4 (Procesamiento Polimórfico en Backend):**
   - **Caso Origen 1 (Web Unificada):** Invoca `m_liquidacion::updatePtrTo01($ptr, $grafo)`, actualizando `web_unificada_det` y ejecutando `SELECT getGrafoOnePTR($ptr)`.
   - **Caso Origen 2 (Web PO):** Invoca `m_liquidacion::updatePOTo2($ptr, $itemplanPO, $arrayUpdate, $fechaActual)`, actualizando `planobra_po` con `estado_po = 2`, registrando auditoría en `log_planobra_po` y recalculando el grafo con `getGrafoOnePTR`.
5. **Paso 5 (Asignación Automática de Presupuesto):** El backend ejecuta `m_utils::execGetGrafosOnePtr($ptr)`, disparando el procedimiento `loadPresupuestoMatOnePtr($ptr)` para reservar el presupuesto de materiales.
6. **Paso 6 (Refresco Dinámico y Notificación):** El controlador reconstruye la grilla con los filtros activos y retorna JSON (`error = 0`, `tablaAsigGrafo`). El cliente emite notificación SweetAlert de éxito y actualiza `#contTabla`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_filtro ["1. Acceso y Filtrado Multidimensional"]
        A(["🟢 Inicio: Acceso a /preAprob"]) --> val_rbac{"¿Cuenta con Permiso DB 12?"}
        val_rbac -- "No" --> blk_auth["🔴 Bloqueo: Redirección a Login"]
        val_rbac -- "Sí" --> load_console["📋 Cargar Consola y Listas Maestras (EECC, Zonal, Subproyecto, Fase)"]
        load_console --> set_filters["🔍 Configurar Filtros (#selectSubProy, #selectEECC, #selectZonal, #selectFase, #selectArea)"]
        set_filters --> click_search["⚡ Clic en Botón Buscar (#btnBuscar)"]
        click_search --> exec_ajax_filter["📡 Petición AJAX POST /getDataTablePre"]
        exec_ajax_filter --> query_union["⚙️ Ejecutar Consulta Polimórfica UNION ALL (m_liquidacion::getPtrToLiquidacion)"]
        query_union --> render_grid["📊 Renderizar Grilla de Órdenes Pendientes (#data-table)"]
    end

    subgraph sub_preaprob ["2. Transacción de Pre-Aprobación y Asignación de Grafo"]
        render_grid --> click_check["✏️ Clic en Ícono de Check en Fila de Orden (circle-check-128.png)"]
        click_check --> confirm_swal{"❓ Diálogo SweetAlert: ¿Confirmar Cambio a Preaprobado?"}
        confirm_swal -- "Cancelar" --> render_grid
        confirm_swal -- "Confirmar" --> exec_ajax_upd["📡 Petición AJAX POST /updtTo01 (ptr, grafo, itemplan, origen)"]
        exec_ajax_upd --> eval_origin{"¿Cuál es el Origen del Registro?"}
        eval_origin -- "Origen 1 (Web Unificada)" --> upd_wud["💾 Actualizar web_unificada_det y getGrafoOnePTR"]
        eval_origin -- "Origen 2 (Web PO)" --> upd_ppo["💾 Actualizar planobra_po: estado_po = 2 e Insertar log_planobra_po"]
        upd_wud --> exec_budget["⚙️ Ejecutar Asignación de Presupuesto: loadPresupuestoMatOnePtr(ptr)"]
        upd_ppo --> exec_budget
        exec_budget --> reload_grid["🔄 Reconsultar y Construir HTML Actualizado de la Grilla"]
        reload_grid --> notify_ok["✅ Notificación Toast de Operación Exitosa y Renderizado"]
    end

    notify_ok --> end_flow(["🔴 Fin: Pre-Aprobación de Orden Concluida"])
    blk_auth --> end_flow
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Validador as Validador de Liquidación
    participant UI as Consola Web (/preAprob)
    participant Ctrl as Controlador Backend (C_bandeja_pre_aprob)
    participant Model as Modelo Liquidación (m_liquidacion)
    participant Utils as Modelo Utilidades (m_utils)
    participant DB as Repositorio BD (MySQL / Aurora)

    Validador->>UI: 1. Navega hacia /preAprob
    UI->>Ctrl: 2. GET index()
    Ctrl->>Ctrl: 3. Validar sesión activa (usernameSession) y Permiso DB 12
    Ctrl->>Utils: 4. Cargar catálogos (getAllEECC, getAllZonal, getAllSubProyecto, getAllFase)
    Utils->>DB: 5. Consultas SELECT en tablas maestras
    DB-->>Utils: 6. Retornar listas maestras
    Ctrl-->>UI: 7. Renderizar vista v_bandeja_pre_aprob con controles select2

    Validador->>UI: 8. Configura filtros y presiona Buscar (#btnBuscar)
    UI->>Ctrl: 9. POST /getDataTablePre (subProy, eecc, zonal, item, mes, area, estado, ano, idFase)
    Ctrl->>Model: 10. getPtrToLiquidacion(...)
    Model->>DB: 11. SELECT con UNION ALL (web_unificada_det y planobra_po)
    DB-->>Model: 12. Retornar dataset de órdenes de trabajo
    Ctrl->>Ctrl: 13. Formatear grilla HTML con tiempos de espera y badges
    Ctrl-->>UI: 14. Respuesta JSON con tablaAsigGrafo
    UI->>UI: 15. Inyectar en #contTabla e inicializar #data-table

    Validador->>UI: 16. Clic en ícono circle-check-128.png de una orden
    UI->>UI: 17. Desplegar diálogo SweetAlert de confirmación
    Validador->>UI: 18. Confirma operación
    UI->>Ctrl: 19. POST /updtTo01 (id_ptr, grafo, ipPO, origen, filtros...)
    
    alt Origen 1: Web Unificada
        Ctrl->>Model: 20a. updatePtrTo01(ptr, grafo)
        Model->>DB: 21a. UPDATE web_unificada_det y SELECT getGrafoOnePTR
    else Origen 2: Web PO
        Ctrl->>Model: 20b. updatePOTo2(ptr, itemplanPO, arrayUpdate, fechaActual)
        Model->>DB: 21b. UPDATE planobra_po (estado_po=2), INSERT log_planobra_po y getGrafoOnePTR
    end

    Ctrl->>Utils: 22. execGetGrafosOnePtr(ptr)
    Utils->>DB: 23. SELECT loadPresupuestoMatOnePtr(ptr)
    Ctrl->>Model: 24. getPtrToLiquidacion(...) para refresco dinámico
    Model->>DB: 25. SELECT registros actualizados
    DB-->>Model: 26. Retornar dataset refrescado
    Ctrl->>Ctrl: 27. Reconstruir tabla HTML de órdenes
    Ctrl-->>UI: 28. Respuesta JSON (error=0, msj='Operacion Exitosa', tablaAsigGrafo)
    UI->>UI: 29. Mostrar notificación SweetAlert de éxito y actualizar grilla
```

---

## 5. Trazabilidad E2E y Contratos de Integración

### 5.1 Endpoints Backend Analizados y Especificación de Contratos
| Ruta HTTP (`routes.php`) | Verbo | Método Controlador | Parámetros de Entrada | Formato de Salida | Propósito Operacional |
|---|:---:|---|---|:---:|---|
| `/preAprob` | `GET` | `index()` | Variables de sesión (`usernameSession`, `permisosArbol`) | `HTML` | Carga inicial de la consola, validación de Permiso DB 12 y renderizado de vista con catálogos. |
| `/getDataTablePre` | `POST` | `filtrarTabla()` | `subProy`, `eecc`, `zonal`, `item`, `mes`, `area`, `estado`, `ano`, `idFase` | `JSON` | Consulta asíncrona de órdenes de trabajo con filtrado dinámico y cálculo de horas de espera. |
| `/updtTo01` | `POST` | `updateTo01()` | `id_ptr`, `grafo`, `ipPO`, `origen`, `subProy`, `eecc`, `zonal`, `item`, `mes`, `area`, `ano` | `JSON` | Transacción de pre-aprobación polimórfica, asignación de presupuesto y refresco de grilla. |

### 5.2 Modelos SQL Invocados y Análisis de Persistencia
- **`m_liquidacion::getPtrToLiquidacion`:** Consulta masiva polimórfica que ejecuta un `UNION ALL` entre `web_unificada_det` y `planobra_po`. Cruza con `central`, `empresacolab`, `fase`, `estacion`, `estadoplan` y `subproyecto`, calculando la diferencia horaria con `SEC_TO_TIME(TIMESTAMPDIFF(SECOND, ..., NOW()))` y verificando bloqueos por paralización o falta de OC.
- **`m_liquidacion::updatePtrTo01`:** Actualiza el estado en `web_unificada_det` para órdenes de origen legado y ejecuta la función SQL `getGrafoOnePTR`.
- **`m_liquidacion::updatePOTo2`:** Actualiza `planobra_po` con `estado_po = 2`, registra la traza en `log_planobra_po` con el usuario y fecha actual, y recalcula el grafo con `getGrafoOnePTR`.
- **`m_utils::execGetGrafosOnePtr`:** Invoca la función almacenada `loadPresupuestoMatOnePtr($ptr)` para reservar el presupuesto de materiales en SAP/PlanObra.
- **Tablas de Lectura:** `area`, `central`, `detalleplan`, `diseno_planobra_cluster`, `empresacolab`, `estacion`, `estacionarea`, `estadoplan`, `fase`, `itemplan_estacion_licencia_det`, `itemplan_expediente`, `log_tramas_rpa_sap`, `planobra`, `planobra_po`, `planobra_po_detalle_partida`, `po_estado`, `pqt_central`, `subproyecto`, `subproyectoestacion`, `web_unificada_det`, `zonal`.
- **Tablas de Escritura:** `log_planobra_po`, `planobra_po`, `web_unificada_det`.

---

## 6. Matriz de Excepciones y Mensajes de Negocio

La siguiente matriz documenta las validaciones, códigos de excepción y mensajes formales del sistema alineados a la Fuente Única de Verdad (SSOT):

| Código Formal SSOT | Escenario de Disparo / Causa de Falla | Severidad | Comportamiento del Sistema y Mensaje al Usuario |
|---|---|:---:|---|
| `MSG-FIJ-631` | Usuario sin sesión activa o con credenciales inválidas. | Bloqueante | Redirección inmediata a pantalla de login (`redirect('login','refresh')`). |
| `MSG-FIJ-632` | Usuario autenticado carece del Permiso DB `12` (`ID_PERMISO_HIJO_BANDEJA_PRE_APROB`). | Bloqueante | Bloqueo de acceso a la vista y redirección a login. |
| `MSG-FIJ-633` | Consulta filtrada no retorna órdenes de trabajo coincidentes. | Informativa | La grilla `#data-table` se inicializa vacía desplegando la leyenda estándar de DataTable sin registros. |
| `MSG-FIJ-634` | Falla en base de datos al ejecutar la pre-aprobación o asignación de grafo. | Error | El controlador captura la excepción y retorna `error = 1` desplegando notificación: *"Error al asociar Grafo"*. |
| `MSG-FIJ-635` | Error en la llamada AJAX o timeout de comunicación con el backend. | Error | Disparo del callback `.fail()` con alerta SweetAlert: *"Error al insertar: [errorThrown]. Estado: [textStatus]"*. |
| `MSG-FIJ-636` | Actualización exitosa del estado a Preaprobado y presupuesto asignado. | Informativa | Notificación Toast SweetAlert: *"Operación Exitosa"* y actualización dinámica del contenido de la tabla. |

---

## 7. Reglas de Negocio Aplicables

| Identificador RN | Título de la Regla | Dominio | Descripción Normativa de Negocio |
|---|---|:---:|---|
| `RN-GLO-001` | Control de Sesión y Autenticación Centralizada | Transversal | Toda invocación hacia la bandeja de pre-aprobación exige sesión activa de usuario validada en el backend. |
| `RN-GLO-002` | Autorización Basada en Roles (RBAC) | Transversal | El acceso y ejecución de acciones en la bandeja requiere estrictamente el Permiso DB `12` en el perfil del usuario. |
| `RN-FIJ-029` | Pre-Aprobación Condicionada por Estado de Orden de Compra | Fija | Para ser elegible en la bandeja de pre-aprobación, la obra vinculada debe contar con Orden de Compra atendida en SAP (`po.estado_sol_oc = 'ATENDIDO'`) y no registrar paralizaciones bloqueantes. |
| `RN-FIJ-030` | Transición Polimórfica a Estado Preaprobado (Estado 2) | Fija | La confirmación de pre-aprobación transiciona las órdenes de Web PO al estado `2` (`EN PROCESO`) e inserta la bitácora en `log_planobra_po`, mientras que para órdenes de Web Unificada actualiza el registro con estado `01`. |
| `RN-FIJ-031` | Asignación y Reserva Automática de Presupuesto | Fija | Inmediatamente después de confirmarse la pre-aprobación, el sistema debe disparar la función `loadPresupuestoMatOnePtr` para garantizar la cobertura presupuestal de la orden antes de su liquidación. |

---

## 8. Desacoplamiento INVEST en Microhistorias Atómicas

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multidimensional de Órdenes para Pre-Aprobación [HU-FIJ-217]
* **Propósito Operativo:** Brindar al Validador de Liquidación una consola interactiva para explorar, filtrar y consultar órdenes de trabajo (PO / PTR) pendientes de validación técnica y asignación de presupuesto.
* **Criterios de Entrada:** Parámetros de búsqueda `subProy`, `eecc`, `zonal`, `item`, `mes`, `area`, `estado`, `ano` e `idFase` capturados desde los selectores `#selectSubProy`, `#selectEECC`, `#selectZonal`, `#selectFase`, `#selectHasItemPlan`, `#selectEstado`, `#selectMesEjec`, `#selectAno` y `#selectArea`.
* **Lógica de Decisión:** Validar sesión activa y Permiso RBAC 12. Invocar `m_liquidacion::getPtrToLiquidacion` para unificar registros de `web_unificada_det` y `planobra_po`, validando que no se encuentren en estados bloqueantes (`4`, `5`, `6`, `10`, `23`), evaluando órdenes de compra atendidas y calculando tiempos transcurridos (`horas`) y alertas de licencias (`RN-FIJ-029`).
* **Resultado y Efecto:** Actualización asíncrona del contenedor `#contTabla` y renderizado de la grilla `#data-table` con los registros y badges de tiempo.
* 📌 *Traza Legacy:* Endpoints GET `/preAprob` (`index()`) y POST `/getDataTablePre` (`filtrarTabla()`) en `C_bandeja_pre_aprob.php`.

#### Capacidad 2: Pre-Aprobación Transaccional y Asignación de Presupuesto [HU-FIJ-218]
* **Propósito Operativo:** Confirmar la pre-aprobación técnica de una orden seleccionada, transicionar su estado operativo a preaprobado (`estado_po = 2` o `01`), registrar la auditoría y ejecutar la reserva automática de presupuesto.
* **Criterios de Entrada:** Parámetros de orden `id_ptr`, `grafo`, `ipPO`, `origen` y filtros activos de pantalla para refresco inmediato.
* **Lógica de Decisión:** Capturar confirmación explícita mediante SweetAlert. Evaluar el atributo `origen`: si es `1`, actualizar `web_unificada_det` con `updatePtrTo01`; si es `2`, actualizar `planobra_po` a `estado_po = 2` con `updatePOTo2` e insertar bitácora en `log_planobra_po`. Posteriormente, ejecutar `loadPresupuestoMatOnePtr` para reservar presupuesto (`RN-FIJ-030`, `RN-FIJ-031`).
* **Resultado y Efecto:** Orden pre-aprobada, auditoría registrada, presupuesto comprometido en SAP/PlanObra, notificación de éxito y refresco automático de la grilla.
* 📌 *Traza Legacy:* Endpoint POST `/updtTo01` (`updateTo01()`) y funciones auxiliares `updatePOTo2`, `updatePtrTo01` y `execGetGrafosOnePtr` en `C_bandeja_pre_aprob.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Aprobación PO y Vale de Reserva (`/liqui`):** Recibe las órdenes en estado `2` (Preaprobado) para proceder con la asignación definitiva del Vale de Reserva de 7 dígitos y transición a `EN OBRA`.
2. **Módulo de Gestión de Grafos PEP SAP:** Utiliza el presupuesto reservado para certificar la imputación contable de los materiales y mano de obra.
3. **Control de Expedientes y Licencias:** Permite que las cuadrillas de la EECC inicien la preparación física sabiendo que la orden cuenta con pre-aprobación presupuestal.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta y Filtrado Exitoso de Órdenes Pendientes (Happy Path)**
  * **Dado que** el Validador de Liquidación cuenta con Permiso DB 12 en la consola `/preAprob`,
  * **Cuando** selecciona criterios de búsqueda por Subproyecto y EECC y presiona el botón Buscar (`#btnBuscar`),
  * **Entonces** el sistema despacha la petición POST a `/getDataTablePre`, consulta las órdenes pendientes con OC atendida y despliega la grilla `#data-table` con montos de materiales, mano de obra y horas de espera.

* **Escenario 2: Pre-Aprobación Exitosa de Orden Web PO (Transición a Estado 2)**
  * **Dado que** se visualiza una orden de origen Web PO (`origen = 2`) en la grilla principal,
  * **Cuando** el validador hace clic en el ícono de verificación `circle-check-128.png` y confirma el diálogo SweetAlert,
  * **Entonces** el sistema envía la petición POST a `/updtTo01`, actualiza `planobra_po` a `estado_po = 2`, registra el evento en `log_planobra_po`, ejecuta `loadPresupuestoMatOnePtr`, emite la alerta SweetAlert de operación exitosa y recarga la grilla actualizada.

* **Escenario 3: Manejo de Error en Asignación de Grafo**
  * **Dado que** el usuario intenta pre-aprobar una orden cuyo grafo o conexión a base de datos presenta inconsistencias,
  * **Cuando** el backend captura una excepción durante `updateTo01`,
  * **Entonces** el sistema retorna `error = 1` y despliega la notificación Toast con el código `MSG-FIJ-634` indicando: *"Error al asociar Grafo"*, manteniendo la orden en su estado original sin comprometer la consistencia de datos.

---

## 9. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del borrador del flujo de pre-aprobación de órdenes. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: inclusión de las 28 Estaciones Técnicas, desglose de modalidades 3.1 y 3.2, estandarización de códigos de excepción SSOT (`MSG-FIJ-631` a `636`), reglas de negocio `RN-FIJ-029` a `031`, y desacoplamiento INVEST en microhistorias `HU-FIJ-217` y `HU-FIJ-218`. |
