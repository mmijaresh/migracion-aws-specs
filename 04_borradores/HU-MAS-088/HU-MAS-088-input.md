---
id: "HU-MAS-088"
title: "Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md"
parent_epic: "HL-134"
prerequisites: []
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  endpoint: "/SolicitudOcBolsa/listar"
target_architecture:
  frontend: "Angular 18+ (Material Data Tables / Standalone Reactive Filter Form / Dynamic Action Buttons)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-088`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-088` (✅ Entregado)
* **Título de la Historia:** Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en una grilla tabular interactiva con paginación serverSide el inventario de solicitudes de órdenes de compra en modalidad de bolsa grupal activas (`flg_quiebre = 0`), aplicando filtros por código de solicitud, Itemplan contenedor y estado operativo, visualizando importes cotizados y liquidados por SAP, y accediendo a las acciones contextuales por fila (✅ Entregado)
* **Valor / Beneficio (Para):** Supervisar de forma transparente el flujo de aprobación y liquidación de bolsas presupuestarias de Planta Interna y Despliegue Móvil, identificando oportunamente cuellos de botella y habilitando la navegación hacia la atención o desvío de solicitudes (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Lectura y Monitoreo:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:bandeja:read` (equivalente a permiso DB `452` bajo módulo padre `451`).
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Grilla `tblBandejaSolicitudesGrupal` con paginación serverSide (10, 25, 50, 100 registros). Las acciones de fila "Atender Solicitud" y "Enviar a Quiebre" se muestran habilitadas exclusivamente cuando el estado de la solicitud sea estrictamente `1` (`PENDIENTE`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-grupal/listar` (POST) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:bandeja:read')")`. Filtra automáticamente registros regulares (`flg_quiebre = 0`). Responde con objeto paginado (`Page<SolicitudOcGrupalDTO>`) incluyendo metadatos de hijos y contratos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La modalidad de Bolsa de Compras permite tramitar una sola solicitud para un conjunto de obras. Esta bandeja representa la consola operativa donde los gestores de red y finanzas monitorean el estado de las solicitudes grupales desde su creación hasta su liquidación formal en SAP ERP.
* **Paso previo en la operación:** Agrupación y emisión de la solicitud de bolsa desde el módulo de creación de Itemplan Grupal.
* **Paso posterior en la operación:** Desglose de obras hijas (`HU-MAS-089`), auditoría de log (`HU-MAS-090`), desvío a quiebre (`HU-MAS-091`) o atención masiva en lote (`HU-MAS-085`..`087`).
* **Premisas de Estado:** Solicitudes registradas en `solicitud_oc_bolsa` con `flg_quiebre = 0`.
* 🚫 **Fuera de Alcance:**
  * Consulta de solicitudes retenidas en quiebre (atendido en Bandeja de Quiebres Grupales).
  * Desglose modal de partidas de obras hijas (atendido en `HU-MAS-089`).
  * Desvío a quiebre presupuestal (atendido en `HU-MAS-091`).
  * Solicitudes unitarias de obras individuales no agrupadas en bolsa.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`, `icn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlFiltrosBandejaGrupal` | Panel Contenedor | **Sí** | Agrupa los campos de búsqueda superior y botones de acción. | Tarjeta con elevación y layout responsivo horizontal. | ✅ Entregado |
| `txtCodigoSolicitudFiltro` | Cuadro de Texto | **No** | Filtra por código correlativo unívoco de la solicitud. Dispara `input`, `blur`. | Alfanumérico, hasta 14 caracteres (ej: `SOL-BOL-2026-0001`). | ✅ Entregado |
| `txtIpBolsaFiltro` | Cuadro de Texto | **No** | Filtra por el código del Itemplan Grupal contenedor. Dispara `input`, `blur`. | Alfanumérico, hasta 12 caracteres (ej: `26-0110900001`). | ✅ Entregado |
| `cboEstadoSolicitudFiltro` | Selector Dropdown | **No** | Filtra por estado operativo de la solicitud. Dispara `selectionChange`. | Opciones dinámicas: Todos, PENDIENTE (1), ATENDIDO (2), CANCELADO (3), EN QUIEBRE (4). | ✅ Entregado |
| `btnBuscarSolicitudesGrupal` | Botón de Acción Principal | **Sí** | Dispara la consulta paginada serverSide. Dispara `onClick`. | Activa spinner de carga y deshabilita controles mientras consulta. | ✅ Entregado |
| `btnLimpiarFiltrosGrupal` | Botón de Acción Secundaria | **No** | Restablece los filtros a valores por defecto. Dispara `onClick`. | Limpia campos y recarga el listado completo. | ✅ Entregado |
| `tblBandejaSolicitudesGrupal`| Grilla de Datos (MatTable) | **Sí** | Despliega las solicitudes de bolsa con paginación serverSide. Dispara `pageChange`, `sortChange`. | Grilla interactiva con ordenamiento por columnas y acciones por fila. | ✅ Entregado |
| `lblAccionColumna` | Contenedor de Acciones | **Sí** | Agrupa los botones de acción contextuales en cada fila. | Muestra iconos de acción según el estado de la solicitud. | ✅ Entregado |
| `btnAccionVerLog` | Botón Icono en Fila | **Sí** | Abre modal de trazabilidad y log histórico (`HU-MAS-090`). Dispara `onClick`. | Icono de lupa/búsqueda. Siempre visible. | ✅ Entregado |
| `btnAccionVerHijos` | Botón Icono en Fila | **Sí** | Abre modal de desglose de obras hijas (`HU-MAS-089`). Dispara `onClick`. | Icono de ojo. Siempre visible. | ✅ Entregado |
| `btnAccionAtender` | Botón Icono en Fila | **No** | Redirige hacia la consola de Atención Masiva (`atencionMasiva?tipoSol=X`). Dispara `onClick`. | **Visible exclusivamente si Estado == 1 (PENDIENTE)**. | ✅ Entregado |
| `btnAccionEnviarQuiebre` | Botón Icono en Fila | **No** | Abre modal para enviar la solicitud a quiebre (`HU-MAS-091`). Dispara `onClick`. | **Visible exclusivamente si Estado == 1 (PENDIENTE)**. | ✅ Entregado |
| `lblCodigoSolicitud` | Etiqueta en Fila | **Sí** | Código correlativo de la solicitud. | Tipografía monospace. | ✅ Entregado |
| `lblTipoTransaccion` | Etiqueta en Fila | **Sí** | Modalidad operativa (`CREACIÓN`, `EDICIÓN`, `ANULACIÓN`). | Texto descriptivo. | ✅ Entregado |
| `lblProveedorRazonSocial` | Etiqueta en Fila | **Sí** | Razón social de la Empresa Colaboradora asignada. | Tipografía destacada en negrita. | ✅ Entregado |
| `lblContratoMarco` | Etiqueta en Fila | **Sí** | Código del contrato marco contractual vigente. | Texto alfanumérico. | ✅ Entregado |
| `lblCantidadHijosFraccion` | Etiqueta en Fila | **Sí** | Proporción de obras hijas aprobadas vs. total. | Formato: `{aprobadas} de {total}` (ej: `12 de 15`). | ✅ Entregado |
| `lblCostoTotalSolicitud` | Etiqueta Numérica en Fila | **Sí** | Costo acumulado cotizado de mano de obra. | Formato moneda con 3 decimales (`es-PE`). | ✅ Entregado |
| `lblCostoSapImputado` | Etiqueta Numérica en Fila | **Sí** | Costo oficial liquidado por SAP ERP. | Muestra `--` si aún está pendiente de atención. | ✅ Entregado |
| `lblFechaCreacion` | Etiqueta Fecha en Fila | **Sí** | Timestamp de emisión de la solicitud. | Formato `dd/MM/yyyy HH:mm:ss`. | ✅ Entregado |
| `lblGestorEmisor` | Etiqueta en Fila | **Sí** | Nombre del gestor de red móvil que creó la solicitud. | Texto descriptivo. | ✅ Entregado |
| `lblValidadorGetec` | Etiqueta en Fila | **No** | Nombre del analista de GETEC que validó la solicitud. | Muestra `--` si no ha sido atendida. | ✅ Entregado |
| `lblFechaValidacion` | Etiqueta Fecha en Fila | **No** | Timestamp de atención en GETEC. | Formato fecha y hora. | ✅ Entregado |
| `lblCestaSap` | Etiqueta en Fila | **No** | Número de Cesta presupuestaria emitida por SAP. | Texto con tipografía destacada. | ✅ Entregado |
| `lblOrdenCompraSap` | Etiqueta en Fila | **No** | Número de Orden de Compra oficial de SAP. | Resaltado en color rojo y negrita si existe; `--` si está pendiente. | ✅ Entregado |
| `lblItemplanBolsaContenedor`| Etiqueta en Fila | **Sí** | Código del Itemplan Grupal contenedor macro. | Tipografía monospace destacada. | ✅ Entregado |
| `lblEstadoSolicitudBadge` | Badge en Fila | **Sí** | Estado operativo de la solicitud. | Amarillo para `PENDIENTE`, Verde para `ATENDIDO`, Gris para `CANCELADO`. | ✅ Entregado |
| `lblTipoPresupuestoBadge` | Badge en Fila | **Sí** | Régimen financiero de la bolsa. | Azul para `CAPEX`, Verde para `OPEX`. | ✅ Entregado |
| `spnCargandoBandejaGrupal` | Indicador de Progreso | **No** | Informa el estado de consulta asíncrona serverSide. | Spinner circular superpuesto sobre la grilla. | ✅ Entregado |
| `tstNotificacionBandejaGrupal`| Notificación Toast | **No** | Feedback visual informativo tras operaciones exitosas o fallidas. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La grilla refleja la condición presupuestaria inmutable de la bolsa (CAPEX con PEPs o OPEX con CECO/Líneas). | Clasificación Presupuestaria |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Cada registro desplegado representa una solicitud de bolsa asociada a un Itemplan contenedor activo. | Integridad Jerárquica |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La bolsa consolida los costos de mano de obra de sus obras hijas bajo un único techo de compra. | Gobernanza Presupuestal |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Contrato Marco | La consulta expone el estado de los contratos marco y la correspondencia entre costo cotizado y costo SAP. | Control Contractual |
| `RN-GLO-001` | Auditoría Inmutable | Las consultas respetan la trazabilidad de usuarios y fechas de creación y atención registradas. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:bandeja:read` (Permiso DB 452). | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-002`: `"Acceso denegado: no cuenta con privilegios para la Bandeja de Orden de Compra Grupal."`
  * `MSG-MAS-ERR-088`: `"No se encontraron solicitudes de bolsa que coincidan con los criterios de búsqueda ingresados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`pnlFiltrosBandejaGrupal` (Panel de Filtrado Superior):**
  * *Función Operativa:* Permite filtrar de forma combinada por código de solicitud, Itemplan contenedor y estado.
  * *Comportamiento:* Al presionar Enter o hacer clic en `btnBuscarSolicitudesGrupal`, resetea el paginador a la página 1 y dispara la petición POST con `flg_quiebre = 0`.
* **`tblBandejaSolicitudesGrupal` (Grilla Principal de Consulta):**
  * *Función Operativa:* Presenta las 17 columnas de la solicitud de bolsa con formato financiero y temporal.
  * *Reglas de Visualización de Acciones:*
    - `btnAccionVerLog` y `btnAccionVerHijos`: Siempre habilitados para cualquier estado.
    - `btnAccionAtender` y `btnAccionEnviarQuiebre`: Ocultos o deshabilitados si el estado es distinto a `PENDIENTE` (1).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Cabecera con migas de pan (`Inicio > Administrativo > Orden de Compra IP Grupal > Bandeja de Solicitudes`), tarjeta superior de filtros y tabla con paginador integrado y selector de tamaño de página.
* **Manejo de Estado Reactivo:** Store reactivo con Signals (`solicitudes = signal<SolicitudOcGrupalDTO[]>([])`, `totalRegistros = signal<number>(0)`).
* **Flujo de Interacción:**
  1. El gestor o analista navega hacia `/solicitudes-oc-grupal/bandeja`.
  2. El sistema valida el token JWT y scope RBAC (`mas_despliegue:solicitud_oc_grupal:bandeja:read`).
  3. Al cargar, se efectúa la petición inicial y se puebla la grilla con las solicitudes vigentes.
  4. El usuario puede aplicar filtros para acotar los resultados.
  5. Desde los botones de acción por fila, puede invocar los modales de detalle de hijos (`HU-MAS-089`), log de auditoría (`HU-MAS-090`), envío a quiebre (`HU-MAS-091`) o saltar a la pantalla de atención masiva.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-088 @smoke @happy_path
Escenario: Consulta general exitosa de la bandeja de solicitudes de bolsa
  Dado que el gestor de red móvil con rol "ROLE_GESTOR_MOVIL" y scope "mas_despliegue:solicitud_oc_grupal:bandeja:read" está autenticado
  Cuando accede a la ruta "/solicitudes-oc-grupal/bandeja"
  Entonces el sistema valida satisfactoriamente los privilegios RBAC
  Y despliega la grilla "tblBandejaSolicitudesGrupal" con las solicitudes activas
  Y filtra automáticamente para excluir solicitudes con quiebre presupuestal (flg_quiebre = 0)
  Y muestra las columnas SOLICITUD, TRANSACCIÓN, PROVEEDOR, # IP INDIVIDUALES, COSTO TOTAL, ESTADO y ACCIÓN

@HU-MAS-088 @happy_path @conditional_actions
Escenario: Habilitación condicional de botones de acción según el estado de la solicitud
  Dado que la grilla muestra una solicitud en estado "PENDIENTE" y otra solicitud en estado "ATENDIDO"
  Entonces en la fila de la solicitud "PENDIENTE" se muestran activos los botones "Atender" y "Enviar a Quiebre"
  Y en la fila de la solicitud "ATENDIDO" los botones "Atender" y "Enviar a Quiebre" permanecen ocultos o deshabilitados
  Y los botones "Ver Log" y "Ver Hijos" se encuentran disponibles en ambas filas

@HU-MAS-088 @happy_path @filter
Escenario: Filtrado dinámico por código de Itemplan Grupal contenedor
  Dado que la bandeja contiene múltiples registros de diferentes bolsas
  Cuando el operador ingresa "26-0110900001" en "txtIpBolsaFiltro"
  Y presiona el botón "btnBuscarSolicitudesGrupal"
  Entonces la grilla se actualiza mostrando únicamente las solicitudes vinculadas a dicho Itemplan contenedor
  Y el conteo de paginación se sincroniza con los resultados coincidentes

@HU-MAS-088 @negative @empty_results
Escenario: Búsqueda sin coincidencias en catálogo de solicitudes
  Dado que el operador ingresa un criterio inexistente "SOL-BOL-9999" en "txtCodigoSolicitudFiltro"
  Cuando presiona el botón "btnBuscarSolicitudesGrupal"
  Entonces la grilla muestra un estado vacío con el mensaje "MSG-MAS-ERR-088"
  Y el paginador indica "0 de 0 registros"

@HU-MAS-088 @negative @security @rbac
Escenario: Bloqueo de acceso por carencia del permiso DB 452
  Dado que un usuario autenticado carece del scope "mas_despliegue:solicitud_oc_grupal:bandeja:read"
  Cuando intenta navegar directamente a la URL de la bandeja grupal
  Entonces el sistema bloquea la visualización con código HTTP 403 Forbidden
  Y despliega la alerta "MSG-MAS-OCG-002"
  Y redirige la sesión hacia la página de inicio
```
