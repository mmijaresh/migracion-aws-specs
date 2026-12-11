---
id: "HU-MAS-090"
title: "Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-088"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  endpoint: "ItemplanBolsa/getDetalleLogSolBySolicitud"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Chronological Audit Table / Situation Badge)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Low"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-090`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-090` (✅ Entregado)
* **Título de la Historia:** Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal (✅ Entregado)
* **Rol de Usuario (Como):** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar en una ventana modal interactiva la bitácora inmutable de eventos y transiciones de estado de una solicitud grupal específica, visualizando cronológicamente el estado anterior y nuevo, tipo de movimiento, comentarios, timestamps exactos y usuario ejecutor (✅ Entregado)
* **Valor / Beneficio (Para):** Disponer de una auditoría transparente y completa para esclarecer el ciclo de vida de la solicitud de bolsa, facilitando la rendición de cuentas sobre suspensiones por quiebre o atenciones de compra ante contingencias (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Lectura de Auditoría y Logs:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:solicitud_oc_grupal:log:read`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
* **Comportamiento en Frontend (Angular 18+):** Modal `mdlLogMovimientoSolicitud` con línea de tiempo o tabla cronológica ordenada ascendentemente. Formateo especial para eventos de quiebre (`tipo_movimiento IN (4,5)`), agrupando celdas con la etiqueta `"Situación Quiebres"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/logs` (GET) protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:solicitud_oc_grupal:log:read')")`. Consulta `log_solicitud_oc_bolsa` y retorna la lista cronológica inmutable con metadatos de auditoría.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Toda solicitud de bolsa experimenta diversas transiciones operativas: emisión, envío a quiebre, regularización, atención masiva o anulación. Para auditoría de control interno, este modal permite a cualquier participante autorizado reconstruir la historia del expediente.
* **Paso previo en la operación:** Localización de la solicitud en la bandeja principal (`HU-MAS-088`).
* **Paso posterior en la operación:** Toma de decisiones operativas sobre el desvío (`HU-MAS-091`) o atención de la solicitud (`HU-MAS-086`).
* **Premisas de Estado:** La solicitud debe existir en `solicitud_oc_bolsa`.
* 🚫 **Fuera de Alcance:**
  * Modificación o eliminación de registros de log (los logs son de solo lectura e inmutables).
  * Auditoría de obras unitarias no pertenecientes a la bolsa grupal.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlLogMovimientoSolicitud` | Diálogo Modal (MatDialog) | **Sí** | Contenedor modal para la inspección de auditoría. | Bloquea backdrop; cierre mediante Cancelar o Escape. | ✅ Entregado |
| `lblTituloModalLog` | Etiqueta de Encabezado | **Sí** | Título contextual: "Historial de Movimientos - Solicitud {codigoSolicitud}". | Muestra el código correlativo de la solicitud auditada. | ✅ Entregado |
| `tblLogMovimientos` | Grilla de Datos (MatTable) | **Sí** | Despliega cronológicamente los eventos registrados (`#table-log-movimiento`). | Tabla con ordenamiento temporal ascendente. | ✅ Entregado |
| `lblFilaLogNumero` | Etiqueta en Fila | **Sí** | Contador ordinal del movimiento en la cadena histórica. | Número correlativo (1, 2, 3...). | ✅ Entregado |
| `lblEstadoAnteriorLog` | Badge / Etiqueta en Fila | **Sí** | Estado previo de la solicitud antes de la acción. | Muestra `INICIO` para la creación inicial. | ✅ Entregado |
| `lblEstadoNuevoLog` | Badge / Etiqueta en Fila | **Sí** | Estado alcanzado tras la mutación. | Badges con colores de estado (`PENDIENTE`, `ATENDIDO`, `EN QUIEBRE`). | ✅ Entregado |
| `lblTipoMovimientoDesc` | Etiqueta en Fila | **Sí** | Descripción textual de la operación realizada. | Ej: "CREACIÓN", "ATENCIÓN", "ENVÍO A QUIEBRE", "CANCELACIÓN". | ✅ Entregado |
| `lblComentarioAuditoria` | Etiqueta en Fila | **No** | Justificación o texto libre registrado por el usuario o sistema. | Tipografía cursiva con salto de línea automático si es extenso. | ✅ Entregado |
| `lblUsuarioEjecutorLog` | Etiqueta en Fila | **Sí** | Nombre y usuario responsable de la acción. | Nombres completos del operador ejecutor. | ✅ Entregado |
| `lblFechaRegistroLog` | Etiqueta Fecha en Fila | **Sí** | Timestamp exacto del cambio en el servidor. | Formato `dd/MM/yyyy HH:mm:ss`. | ✅ Entregado |
| `lblSituacionQuiebreBadge` | Badge Especial en Fila | **No** | Resalta movimientos correspondientes a contingencias de quiebre. | Badge especial destacado si `tipo_movimiento IN (4,5)`. | ✅ Entregado |
| `btnCerrarModalLog` | Botón de Cierre | **No** | Cierra el diálogo modal y retorna a la bandeja. Dispara `onClick`. | Botón estándar en pie y cabecera del modal. | ✅ Entregado |
| `spnCargandoLog` | Indicador de Progreso | **No** | Informa la recuperación asíncrona de los registros de log. | Spinner centrado en el cuerpo del modal. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Auditoría Inmutable | Prohibición absoluta de edición o borrado de eventos en `log_solicitud_oc_bolsa`. Los registros se conservan de forma permanente e inalterable. | Integridad de Auditoría Bloqueante |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:log:read`. | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-OCG-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-OCG-005`: `"Solicitud Grupal inválido."`
  * `MSG-MAS-OCG-011`: `"Error en la consulta de historial de movimientos."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`mdlLogMovimientoSolicitud` (Modal de Bitácora):**
  * *Función Operativa:* Se invoca al pulsar el botón "Ver Log" (`.btn-search`) de cualquier fila de la bandeja.
  * *Comportamiento:* Carga asíncronamente los logs desde el backend y despliega la grilla estructurada.
* **`tblLogMovimientos` (Tabla Cronológica):**
  * *Función Operativa:* Muestra la secuencia de estados en 7 columnas (`NRO`, `ESTADO ANTERIOR`, `ESTADO NUEVO`, `TIPO MOVIMIENTO`, `COMENTARIO`, `USUARIO`, `FECHA`).
  * *Tratamiento Especial de Quiebres:* Si el movimiento corresponde a desvío o liberación de quiebre, se muestra el badge contextual `lblSituacionQuiebreBadge`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal centrado con fondo transparente oscuro (backdrop), tabla con elevación y paginador si supera los 10 movimientos.
* **Manejo de Estado Reactivo:** Store reactivo con Signal de logs (`logs = signal<LogSolicitudBolsaDTO[]>([])`).
* **Flujo de Interacción:**
  1. En la bandeja principal (`HU-MAS-088`), el operador pulsa el botón icono "Ver Log".
  2. Se abre `mdlLogMovimientoSolicitud` mostrando el spinner de carga.
  3. El backend retorna los eventos ordenados cronológicamente.
  4. La grilla presenta las transiciones y comentarios.
  5. El operador revisa la trazabilidad y cierra el modal con el botón o la tecla Escape.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-090 @smoke @happy_path @modal_log
Escenario: Consulta exitosa del log de movimientos de una solicitud de bolsa
  Dado que el gestor visualiza la solicitud "SOL-BOL-2026-0001" en la grilla principal
  Cuando pulsa el botón "Ver Log" (.btn-search)
  Entonces el sistema abre el diálogo modal "mdlLogMovimientoSolicitud"
  Y recupera cronológicamente la bitácora de eventos desde "log_solicitud_oc_bolsa"
  Y despliega la tabla "tblLogMovimientos" mostrando el estado anterior, nuevo, tipo de movimiento, comentarios, usuario y timestamp exacto

@HU-MAS-090 @happy_path @quiebre_situation
Escenario: Identificación visual destacada de eventos de quiebre presupuestal
  Dado que la solicitud "SOL-BOL-2026-0001" registró un desvío a quiebre (tipo_movimiento = 4)
  Cuando se consulta el modal de bitácora
  Entonces la fila de dicho movimiento se resalta con el badge "lblSituacionQuiebreBadge"
  Y expone el motivo y comentario ingresado por el operador

@HU-MAS-090 @negative @missing_id
Escenario: Error ante código de solicitud no proporcionado
  Dado que se invoca la acción sin especificar el código de solicitud
  Cuando se envía la petición al backend
  Entonces el sistema rechaza la solicitud con el mensaje "MSG-MAS-OCG-005" ("Solicitud Grupal inválido.")
  Y no abre la ventana modal de bitácora
```
