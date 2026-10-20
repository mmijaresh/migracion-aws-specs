---
id: FL-FIJ-RT-SOLICITUD-VR-PO
flow_id: FLUJO-FIJ-SOLICITUD-VR
route: getSolicitudVR
permission_db_id: 125
module_id: 2
name: Solicitud, Generación y Regularización de Vales de Reserva (VR) de Materiales
domain: fija
subdomain: despliegue_fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
controller_target: cf_liquidacion/C_solicitud_Vr
controller_file: C_solicitud_Vr.php
primary_view: vf_liquidacion/v_solicitud_Vr
parent_epic: HL-133
child_stories:
  - "HU-FIJ-029"
participants:
  - Gestor Integratel / Gestor de Materiales
  - Supervisor de Almacén / Logística TDP
  - Empresa Colaboradora (EECC)
  - HubLean Core Engine (Spring Boot 3 / API Gateway)
  - GETEC / SAP ERP
---

# Flujo Oficial de Proceso: Solicitud, Generación y Regularización de Vales de Reserva (VR) de Materiales

> **Código de Flujo:** `FL-FIJ-RT-SOLICITUD-VR-PO`  
> **Identificador de Dominio:** `FLUJO-FIJ-SOLICITUD-VR`  
> **Ruta Canónica de Entrada:** `/getSolicitudVR`  
> **Controlador Backend Legacy:** `controllers/cf_liquidacion/C_solicitud_Vr.php`  
> **Vista Principal:** `views/vf_liquidacion/v_solicitud_Vr.php`  
> **Script JS Asociado:** `solicitud_Vr.js` *(Cargado en vista)*  
> **Permiso DB Vinculado:** `125` (`ID_PERMISO_HIJO_SOLICITUD_VR`, Padre: `229 - Gestion VR`)  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control de Proyectos Red Fija)  
> **Sub-Flujo Conector:** Invocado desde la Pestaña 3 (*VALE RESERVA*) del Sub-Modal *Información de la PO* en [`FLUJO-FIJ-DETALLE-OBRA`](../detalle_obra.md).  
> **Certeza Empírica:** 100% verificado contra código fuente físico, traza RAG `trace_getSolicitudVR.md` y base de datos operacional.

---

## 1. Identificación y Control de Accesos

### 1.1 Resumen Ejecutivo y Propósito
El módulo de **Solicitud, Generación y Regularización de Vales de Reserva (VR)** gobierna el ciclo operativo de aprovisionamiento, balanceo y devolución de inventarios de materiales (`MAT_*`) para obras de infraestructura de red fija. Opera tanto desde la consola independiente `/getSolicitudVR` como desde la Pestaña 3 (*VALE RESERVA*) del Modal de Información de PO en la Consola Unificada de Detalle de Obra. Permite al gestor auditar las cantidades cotizadas de materiales, verificar el saldo y cupo presupuestal disponible en el Elemento PEP de la orden, solicitar la emisión de reservas en SAP ERP, monitorear el despacho físico en almacén y formalizar la devolución de excedentes al liquidar la obra.

### 1.2 Actores y Matriz de Roles (RBAC)
| Actor / Rol | Ámbito de Intervención | Responsabilidades y Permisos |
|---|---|---|
| **Gestor Integratel / Gestor de Materiales** | Gestor Operativo | Inspecciona la orden de pedido, ajusta cantidades de materiales requeridas, evalúa kits autorizados y confirma la solicitud de Vale de Reserva. |
| **Supervisor de Almacén / Logística TDP** | Gestor de Inventario | Valida la disponibilidad de stock físico en centros y almacenes SAP, efectúa el despacho de materiales y registra el ingreso por devoluciones. |
| **Empresa Colaboradora (EECC)** | Cuadrilla de Terreno | Retira materiales despachados en almacén, reporta consumos en obra y tramita el reintegro de materiales sobrantes no utilizados. |
| **HubLean Core Engine** | Orquestador Backend | Autentica el Permiso DB `125`, valida bloqueos por solicitudes pendientes, verifica que la estación no se encuentre liquidada al 100%, genera códigos de seguimiento y despacha eventos Kafka. |
| **GETEC / SAP ERP** | Sistema Externo Logístico | Procesa las tramas transaccionales de reserva de material (VR) y contabiliza los movimientos de entrada y salida de inventario. |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación Válida:** Sesión activa en HubLean / Plan Obra con token JWT vigente y claims del dominio `FIJA`.
2. **Permiso de Seguridad RBAC:** Asignación obligatoria del Permiso DB `125` (`ID_PERMISO_HIJO_SOLICITUD_VR`). Usuarios sin permiso son redirigidos a la pantalla de login.
3. **Disponibilidad Presupuestal:** La orden de pedido debe contar con cobertura presupuestal suficiente en su PEP/Grafo asociado (`RN-FIJ-005`).
4. **Inexistencia de Solicitudes Pendientes:** El Itemplan no debe presentar solicitudes de VR pendientes de validación en `solicitud_vale_reserva` (`flg_estado IS NULL`).
5. **Estación No Liquidada al 100%:** Para la adición de nuevos suministros, el avance porcentual de la estación en `itemplanestacionavance` debe ser menor al 100%.

### 2.2 Catálogo Maestro de Estaciones Técnicas (SSOT Red Fija)
La solicitud y afectación de Vales de Reserva opera sobre el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija:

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

### 2.3 Catálogo de Componentes UI y Estados de Vale de Reserva
| Componente UI | Tipo de Control | Comportamiento y Funcionalidad |
|---|---|---|
| `#inputItemplan` | Input Text (maxlength 13) | Entrada para digitar el código de Itemplan y gatillar la búsqueda de órdenes. |
| `#contCmbPtr` | Dropdown Select2 | Combo poblado con las PTRs de materiales y estaciones técnicas asociadas. |
| `#contVr` | Input Text (Lectura/Edición) | Código de Vale de Reserva actual vinculado a la orden en SAP. |
| `#contEmpresaColab` | Input Text (Disabled) | Despliega la Empresa Colaboradora (EECC) asignada a la obra. |
| `#contJefatura` | Input Text (Disabled) | Despliega la Jefatura territorial responsable. |
| `#contCentro` | Input Text (Disabled) | Código de Centro logístico SAP imputado. |
| `#contAlmacen` | Input Text (Disabled) | Código de Almacén logístico de despacho en SAP. |
| `#cardKit` | Tarjeta Contenedora | Contenedor de la grilla de materiales evaluados para la obra. |
| `#data-table` | Grilla DataTable Dinámica | Tabla con códigos de materiales, cantidades de obra, tipo de solicitud y cantidad solicitada. |
| `#modalAlertaAceptacion` | Modal Diálogo Emergente | Confirmación formal previa al envío y guardado de la solicitud de reserva. |
| `#modalCodigoSolicitud` | Modal Diálogo Emergente | Despliega el código correlativo de seguimiento generado tras el guardado. |

#### Matriz de Estados de Ciclo de Vida del Vale de Reserva
| Estado VR | Denominación Estado | Significado Operacional en el Flujo |
|:---:|:---|:---|
| `RESERVADO_PENDIENTE` | Pendiente de Despacho | Solicitud de VR registrada en base de datos en espera de validación y despacho de almacén. |
| `CONTABILIZADO_SAP` | Despachado y Contabilizado | Materiales entregados físicamente a la EECC y sincronizados con la reserva de SAP ERP. |
| `LIQUIDADO_CON_DEVOLUCION` | Liquidado con Devolución | Cierre de obra con reintegro de materiales sobrantes a almacén y reversión contable en SAP. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa en Modalidad Registro y Balanceo de Materiales VR
1. **Paso 1 (Acceso a Consola o Pestaña de Modal):** El usuario ingresa a `/getSolicitudVR` o selecciona la Pestaña *VALE RESERVA* dentro del sub-modal de PO en la Consola de Detalle de Obra. El sistema valida la sesión activa y el Permiso DB `125`.
2. **Paso 2 (Búsqueda y Carga de Órdenes):** El operador introduce el código de Itemplan en `#inputItemplan`. El evento `onkeyup` dispara la consulta `getComboPtr()`, verificando que no existan solicitudes previas pendientes de validación (`m_solicitud_Vr::getCountPendienteValidVr`).
3. **Paso 3 (Selección de PTR y Poblado de Datos SAP):** Al seleccionar la PTR en `#contCmbPtr`, la función `getVr()` extrae automáticamente la Jefatura, EECC, Centro y Almacén SAP de la obra, desplegando el código VR en `#contVr`.
4. **Paso 4 (Ajuste de Metrados de Materiales):** Se renderiza la grilla `#data-table` en `#cardKit` mostrando las cantidades de obra vigentes y los campos para registrar cantidades solicitadas por material (`inputCantidad_X`), seleccionando el tipo de solicitud (1: Adicional, 2: Devolución, 4: Reasignación).
5. **Paso 5 (Confirmación y Generación de Código):** El operador pulsa el botón Aceptar. Se despliega `#modalAlertaAceptacion`. Tras la confirmación, se envía el POST hacia `/insertSolicitudKit`, el backend genera un código correlativo unívoco (`getCodigoSolicitudVr()`), persiste los registros en lote en `solicitud_vale_reserva` y despliega la modal `#modalCodigoSolicitud` con el código generado.

### 3.2 Operativa en Modalidad Despacho y Devolución con Regularización SAP
1. **Paso 1 (Confirmación de Despacho en Almacén):** El personal de Almacén consulta la solicitud en la bandeja logística, verifica las existencias físicas en el centro logístico y confirma la entrega de materiales a la contrata, actualizando el estado de la reserva a `CONTABILIZADO_SAP`.
2. **Paso 2 (Detección de Excedentes en Cierre de Obra):** Al concluir los trabajos de tendido o empalme, la EECC determina los insumos sobrantes no instalados.
3. **Paso 3 (Registro de Solicitud de Devolución):** El gestor accede nuevamente a la pestaña de Vale de Reserva, selecciona la orden en estado 05/052/004, selecciona tipo Devolución (tipo 2) y registra las cantidades a reintegrar.
4. **Paso 4 (Reversión Contable y Regularización):** Tras la recepción física de los materiales en almacén, el sistema orquesta la regularización contable en SAP ERP y conmuta el estado de la reserva a `LIQUIDADO_CON_DEVOLUCION` (`RN-FIJ-057`), liberando el compromiso presupuestal.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Búsqueda y Validación de Orden de Materiales"]
        A(["🟢 Inicio: Clic en Pestaña VALE RESERVA en Modal PO o /getSolicitudVR"]) --> val_rbac{"¿Cuenta con Permiso DB 125?"}
        val_rbac -- "No" --> blk_auth["🔴 Bloqueo: Redirección a Login"]
        val_rbac -- "Sí" --> input_item["🔢 Digitar Itemplan (#inputItemplan)"]
        input_item --> call_combo["📡 Petición AJAX POST /getComboPtr"]
        call_combo --> check_pend{"¿Registra Solicitudes Pendientes sin Validar?"}
        check_pend -- "Sí" --> err_pend["⚠️ Bloqueo: Solicitud Pendiente en Bandeja (MSG-FIJ-641)"]
        err_pend --> input_item
        check_pend -- "No" --> load_ptrs["📋 Cargar Selector #contCmbPtr con PTRs y Estaciones"]
        load_ptrs --> select_ptr["👉 Seleccionar PTR de Materiales"]
        select_ptr --> load_sap["🏢 Precargar Centro, Almacén, Jefatura y Código VR (#contVr)"]
    end

    subgraph sub_ajuste ["2. Ajuste de Cantidades y Generación de Vale de Reserva"]
        load_sap --> render_materials["📊 Desplegar Grilla de Materiales Autorizados (#data-table)"]
        render_materials --> set_quantities["📝 Digitar Cantidades Solicitadas y Tipos de Solicitud"]
        set_quantities --> click_submit["⚡ Pulsar Botón Aceptar Formulario"]
        click_submit --> confirm_dialog{"❓ Diálogo #modalAlertaAceptacion: ¿Confirmar Solicitud?"}
        confirm_dialog -- "Cancelar" --> render_materials
        confirm_dialog -- "Confirmar" --> check_budget{"¿Cuenta con Presupuesto Disponible en PEP? (RN-FIJ-005)"}
        check_budget -- "No" --> err_budget["🔴 Error: Presupuesto Insuficiente en Bolsa (MSG-FIJ-647)"]
        err_budget --> render_materials
        check_budget -- "Sí" --> persist_vr["💾 Inserción Batch en solicitud_vale_reserva y Generar Código"]
        persist_vr --> show_code["🪟 Desplegar Modal #modalCodigoSolicitud con Código Transaccional"]
    end

    subgraph sub_despacho ["3. Despacho en Almacén y Devolución Regularizada"]
        show_code --> notify_sap["📡 Sincronizar Trama de Reserva con SAP ERP"]
        notify_sap --> physical_dispatch["📦 Almacén Confirma Despacho Físico de Materiales (CONTABILIZADO_SAP)"]
        physical_dispatch --> check_leftover{"¿Existen Insumos Sobrantes al Concluir Obra?"}
        check_leftover -- "No (Consumo Total)" --> close_vr["✅ Cierre y Liquidación de Materiales de Obra"]
        check_leftover -- "Sí (Sobrantes)" --> return_flow["↩️ Registrar Solicitud de Devolución de Material (Tipo 2)"]
        return_flow --> revert_sap["🔄 Revertir Reserva en SAP ERP y Registrar Ingreso en Almacén (RN-FIJ-057)"]
        revert_sap --> close_vr
    end

    close_vr --> end_flow(["🔴 Fin: Ciclo de Vale de Reserva Concluido"])
    blk_auth --> end_flow
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / Materiales
    participant UI as Consola Detalle Obra / UI Solicitud VR
    participant Ctrl as Controlador Backend (C_solicitud_Vr)
    participant Model as Modelo Solicitud (m_solicitud_Vr)
    participant Utils as Modelo Utilidades (m_utils)
    participant DB as Repositorio BD (MySQL / Aurora)
    participant SAP as GETEC / SAP ERP Logística

    Gestor->>UI: 1. Selecciona Pestaña VALE RESERVA en Modal Información de PO
    UI->>Ctrl: 2. GET index() / POST getComboPtr (itemplan)
    Ctrl->>Ctrl: 3. Validar sesión activa y Permiso DB 125
    Ctrl->>Model: 4. getCountPendienteValidVr(itemplan)
    Model->>DB: 5. SELECT COUNT(1) WHERE flg_estado IS NULL
    DB-->>Model: 6. Retornar conteo pendientes (0)
    Ctrl->>Utils: 7. getPtrByItemplan / getPtrByItemplanPqt
    Utils->>DB: 8. Consultar PTRs, Estaciones y almacenes SAP
    DB-->>Utils: 9. Retornar dataset de órdenes
    Ctrl-->>UI: 10. Desplegar opciones en selector #contCmbPtr

    Gestor->>UI: 11. Selecciona PTR de materiales
    UI->>Ctrl: 12. POST /getVR (ptr, itemplan, idEstacion)
    Ctrl->>Utils: 13. getMaterialByPo(ptr, itemplan, idEstacion)
    Utils->>DB: 14. Consultar partidas de materiales y costos
    DB-->>Utils: 15. Retornar lista de materiales
    Ctrl->>Ctrl: 16. Construir tabla HTML de materiales (tablakit)
    Ctrl-->>UI: 17. Renderizar grilla de materiales con inputs de cantidades

    Gestor->>UI: 18. Ingresa cantidades solicitadas y pulsa Aceptar
    UI->>UI: 19. Desplegar modal #modalAlertaAceptacion
    Gestor->>UI: 20. Confirma envío de solicitud
    UI->>Ctrl: 21. POST /insertSolicitudKit (arrayDataKitInsert)
    Ctrl->>Model: 22. getCodigoSolicitudVr()
    Model->>DB: 23. SELECT MAX(codigo)+1
    DB-->>Model: 24. Retornar nuevo código correlativo
    Ctrl->>Model: 25. insertSolicitudKit(arrayNew, arrayPlanObraPoCantFin, codigo)
    Model->>DB: 26. Inserción Batch en solicitud_vale_reserva
    DB-->>Model: 27. Confirmación de inserción
    Ctrl->>SAP: 28. Sincronizar reserva de insumos hacia SAP ERP
    SAP-->>Ctrl: 29. Confirmación de número de reserva SAP
    Ctrl-->>UI: 30. Respuesta JSON (codigoSolicitud)
    UI->>UI: 31. Desplegar modal #modalCodigoSolicitud y notificar éxito
```

---

## 5. Trazabilidad E2E y Contratos de Integración

### 5.1 Endpoints Backend Analizados y Especificación de Contratos
| Ruta HTTP (`routes.php`) | Verbo | Método Controlador | Parámetros de Entrada | Formato de Salida | Propósito Operacional |
|---|:---:|---|---|:---:|---|
| `/getSolicitudVR` | `GET` | `index()` | Variables de sesión (`usernameSession`, `permisosArbol`) | `HTML` | Carga de la vista, validación de Permiso DB 125 y renderizado de la interfaz. |
| `/getComboPtr` | `POST` | `getComboPtr()` | `itemplan` | `JSON` | Valida no concurrencia de solicitudes y retorna PTRs con datos logísticos SAP. |
| `/getVR` | `POST` | `getVr()` | `itemplan`, `ptr`, `idEstacion` | `JSON` | Extrae el código VR de la orden y construye la grilla de materiales de la estación. |
| `/insertSolicitudKit` | `POST` | `insertSolicitudKit()` | `arrayDataKitInsert` (JSON con PTR, material, cantidades, tipo) | `JSON` | Genera código correlativo y persiste la solicitud en lote en `solicitud_vale_reserva`. |
| `/insertSap` | `POST` | `insertSap()` | `itemplan`, `ptr`, `idJefaturaSap`, `idEmpresaColab`, `valeReserva`, `FILE:file` | `JSON` | Procesa la carga masiva tabulada de suministros y devoluciones. |

### 5.2 Modelos SQL Invocados y Análisis de Persistencia
- **`m_solicitud_Vr::getCountPendienteValidVr`:** Consulta bloqueante para evitar solicitudes simultáneas sin validar sobre el mismo Itemplan.
- **`m_solicitud_Vr::getCodigoSolicitudVr`:** Asigna un correlativo numérico unívoco para auditoría transversal.
- **`m_solicitud_Vr::insertSolicitudKit`:** Inserción en batch sobre `solicitud_vale_reserva`.
- **`m_utils::getMaterialByPo`:** Obtiene las partidas de materiales, cantidades de ingreso y costos asociados a la orden.
- **Tablas de Lectura:** `estacion`, `itemplan_expediente`, `itemplanestacionavance`, `jefatura_sap`, `jefatura_sap_x_empresacolab`, `kit_material`, `material`, `pan_planobra_hijo`, `planobra`, `planobra_po`, `planobra_po_detalle`, `solicitud_vale_reserva`, `subproyecto`, `web_unificada`, `web_unificada_det`.
- **Tablas de Escritura:** `solicitud_vale_reserva` (INSERT batch), `kit_material` (UPDATE), `web_unificada_det` (UPDATE).

---

## 6. Matriz de Excepciones y Mensajes de Negocio

La siguiente matriz documenta las validaciones, códigos de excepción y mensajes formales del sistema alineados a la Fuente Única de Verdad (SSOT):

| Código Formal SSOT | Escenario de Disparo / Causa de Falla | Severidad | Comportamiento del Sistema y Mensaje al Usuario |
|---|---|:---:|---|
| `MSG-FIJ-641` | El Itemplan ingresado cuenta con solicitudes previas pendientes de validación. | Bloqueante | Alerta modal: *"TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN BANDEJA SOLICITUD VALE RESERVA"*. |
| `MSG-FIJ-642` | La estación técnica asociada a la PTR se encuentra liquidada al 100%. | Advertencia | Notificación restrictiva: *"La estación no debe estar liquidada (100%), para generar una solicitud de vr"*. |
| `MSG-FIJ-643` | Falla en generación de código correlativo de solicitud en base de datos. | Error | Mensaje técnico: *"Error código vr comunicarse con el programador"*. |
| `MSG-FIJ-644` | El archivo de carga masiva contiene tipos de solicitud no permitidos (distintos a 1, 2, 4). | Error | Alerta de formato: *"La columna tipo de solicitud no tiene el formato correcto"*. |
| `MSG-FIJ-645` | Intento de devolución de material (tipo 2) sobre PTR en estado no autorizado. | Bloqueante | Alerta de validación: *"Error al subir el documento, la devolución solo se permite por ptr en estado 05, 052 o 004"*. |
| `MSG-FIJ-646` | Registro exitoso de la solicitud de Vale de Reserva. | Informativa | Despliegue de modal `#modalCodigoSolicitud` con el código correlativo oficial generado. |
| `MSG-FIJ-647` | Bolsa presupuestal o cupo del Elemento PEP insuficiente para cubrir el Vale de Reserva. | Bloqueante | Alerta de control financiero: *"Presupuesto insuficiente en bolsa PEP para autorizar Vale de Reserva"*. |

---

## 7. Reglas de Negocio Aplicables

| Identificador RN | Título de la Regla | Dominio | Descripción Normativa de Negocio |
|---|---|:---:|---|
| `RN-GLO-001` | Control de Sesión y Autenticación Centralizada | Transversal | Toda petición hacia la gestión de Vales de Reserva requiere autenticación válida en la plataforma. |
| `RN-GLO-002` | Autorización Basada en Roles (RBAC) | Transversal | El acceso a este subflujo exige contar con el Permiso DB `125` en el perfil de sesión del usuario. |
| `RN-FIJ-005` | Control de Cupo y Disponibilidad Presupuestal de Materiales | Fija | Ninguna orden de pedido puede registrar Vales de Reserva que superen el saldo disponible en su bolsa presupuestal PEP. |
| `RN-FIJ-013` | Trazabilidad E2E de Materiales por Vale de Reserva | Fija | Todo material asignado a una obra debe conservar trazabilidad entre la cantidad cotizada, la cantidad solicitada en VR, la reserva en SAP ERP y el despacho físico en almacén. |
| `RN-FIJ-056` | Validación de Estación No Liquidada para Adición de VR | Fija | No se admiten adiciones de materiales mediante VR en estaciones que registren el 100% de liquidación en `itemplanestacionavance`. |
| `RN-FIJ-057` | Devolución Obligatoria y Regularización Contable de Excedentes | Fija | Todo insumo sobrante al concluir la obra física debe ser devuelto mediante solicitud de reintegro (tipo 2) para revertir la reserva en SAP ERP y liberar saldo presupuestal. |

---

## 8. Desacoplamiento INVEST en Microhistorias Atómicas

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Solicitud, Generación y Regularización de Vales de Reserva de Materiales [HU-FIJ-029]
* **Propósito Operativo:** Permitir al Gestor Integratel y Responsable de Materiales inspeccionar las órdenes de pedido de una obra, validar disponibilidades de presupuesto, generar solicitudes de Vales de Reserva para nuevos insumos y tramitar la regularización por devolución de sobrantes.
* **Criterios de Entrada:** Código de Itemplan, selección de PTR de materiales en `#contCmbPtr`, partidas ajustadas en grilla `#data-table` o archivo masivo tabulado cargado vía Dropzone.
* **Lógica de Decisión:** Validar sesión RBAC 125. Verificar no existencia de solicitudes pendientes (`RN-FIJ-032`). Comprobar disponibilidad de presupuesto en bolsa PEP (`RN-FIJ-005`) y avance de estación menor al 100% (`RN-FIJ-056`). Al confirmar, generar código correlativo (`getCodigoSolicitudVr()`), persistir inserción en lote en `solicitud_vale_reserva` y emitir trama de reserva hacia SAP ERP (`RN-FIJ-013`, `RN-FIJ-057`).
* **Resultado y Efecto:** Solicitud de material registrada formalmente, reserva generada en SAP ERP, auditoría persistida y notificación de código transaccional al operador.
* 📌 *Traza Legacy:* Controlador `C_solicitud_Vr.php`, endpoints `/getSolicitudVR`, `/getComboPtr`, `/getVR`, `/insertSolicitudKit`, `/insertSap` y vista `v_solicitud_Vr.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Atención de Solicitudes VR (`/getBandejaAtencionSolicitud`):** Recibe las solicitudes para que los analistas de logística autoricen los despachos de materiales.
2. **GETEC / SAP ERP Logística:** Procesa las transacciones de reserva de inventario y contabilización de salidas y entradas de almacén.
3. **Consola Unificada de Detalle de Obra (`/detalleObra`):** Refresca los saldos y estados de materiales en la tarjeta de Área `MAT_*`.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Generación Exitosa de Vale de Reserva con Presupuesto Disponible (Happy Path)**
  * **Dado que** el Gestor de Materiales cuenta con Permiso DB 125 en la consola `/getSolicitudVR`,
  * **Cuando** selecciona una PTR de materiales con saldo presupuestal disponible en su Elemento PEP y confirma la solicitud de suministros,
  * **Entonces** el sistema valida que no existan solicitudes pendientes, genera el código correlativo de seguimiento, persiste las partidas en `solicitud_vale_reserva`, sincroniza la reserva con SAP ERP y despliega la ventana `#modalCodigoSolicitud` con el código generado.

* **Escenario 2: Bloqueo de Solicitud por Excedente Presupuestal (Excepción)**
  * **Dado que** el operador intenta registrar una solicitud de materiales cuyo valor total excede el cupo disponible en la bolsa presupuestal del proyecto,
  * **Cuando** el motor de validación contrasta los montos contra `loadPresupuestoMatOnePtr`,
  * **Entonces** el sistema interrumpe la operación emitiendo el mensaje `MSG-FIJ-647`: *"Presupuesto insuficiente en bolsa PEP para autorizar Vale de Reserva"*, bloqueando la confirmación de la solicitud.

* **Escenario 3: Devolución de Materiales Sobrantes al Liquidar Obra**
  * **Dado que** una obra ha finalizado y cuenta con insumos sobrantes en campo,
  * **Cuando** el gestor registra una solicitud de tipo Devolución (tipo 2) sobre una PTR en estado 05 o 052,
  * **Entonces** el sistema registra el reintegro de materiales, actualiza el estado de la reserva a `LIQUIDADO_CON_DEVOLUCION` y orquesta la reversión de la reserva en SAP ERP liberando el compromiso presupuestal.

---

## 9. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial del flujo de solicitud de vales de reserva. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: eliminación de secciones de exportación falsas, inclusión del Catálogo Maestro de 28 Estaciones Técnicas, desglose de modalidades 3.1 y 3.2, matriz SSOT de excepciones (`MSG-FIJ-641` a `647`), reglas de negocio `RN-FIJ-005`, `013`, `056` y `057`, y alineación INVEST 1:1 de capacidad `HU-FIJ-029`. |
