---
id: "HU-FIJ-244"
title: "Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-243"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
legacy_reference:
  route: "/bandejaCotizacion"
  permission_db_id: 96
  endpoint: "controllers/cf_plantaInterna/C_bandeja_cotizacion.php::getHistorialItemplan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-244`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-244` (✅ Entregado)
* **Título de la Historia:** Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Cotización PIN (`/bandejaCotizacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Operador de Empresa Colaboradora (EECC) y Gestor de Integratel (TDP) (Perfiles autorizados con Permiso DB ID 96: `TERRITORIO_INGENIERIA_CONTRATAS` [127], `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_JEFE` [132], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón con **ícono de lupa** ubicado en la columna **VER LOG** de la grilla principal, abrir una ventana modal interactiva titulada "ITEMPLAN: [CÓDIGO_ITEMPLAN]" estructurada estrictamente en **dos pestañas temáticas ("DETALLE IP" y "PLAN DE OBRA")**, e inspeccionar las fechas operativas clave del expediente de Planta Interna y la bitácora histórica transaccional, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar integralmente los antecedentes operativos de la obra, verificar plazos normativos contractuales y revisar observaciones técnicas emitidas en intervenciones previas sin abandonar la vista de la grilla. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles EECC y TDP con Permiso DB ID `96`: `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`), `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_pin:read` (Permiso DB ID `96`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (para validar que el operador EECC solo consulte la trazabilidad de sus propias obras).
* **Comportamiento en Frontend (Angular 18+):** El botón con ícono de lupa en la columna **VER LOG** se renderiza condicionado a la directiva `*hasPermission="'fija:cotizacion_pin:read'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/obras/{itemplan}/trazabilidad` asegurado con `@PreAuthorize("hasAuthority('fija:cotizacion_pin:read')")`. Valida la pertinencia territorial y de contrata del expediente antes de retornar las colecciones de fechas y bitácora.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Durante la etapa de cotización, tanto la contrata como el gestor necesitan auditar el historial de la obra para conocer por qué fue rechazada previamente, cuándo fue creada o qué compromisos de plazos existen. Este modal consolida la trazabilidad de fechas de Planta Interna y los movimientos de `log_planobra`.
* **Paso previo en la operación:** El usuario localiza la obra en la grilla principal de la Bandeja de Cotización (`HU-FIJ-243`).
* **Paso posterior en la operación:** Tras verificar el historial, el usuario cierra el modal mediante el control "x" y procede a la cotización en Detalle de Obra (`HU-FIJ-245`).
* **Premisas de Estado:** El Itemplan debe existir y pertenecer al ámbito autorizado del usuario autenticado.
* 🚫 **Fuera de Alcance:**  
  * La pestaña "EVIDENCIA" no existe en este modal; la evidencia documental preliminar se consulta directamente desde la primera columna de la grilla principal (`HU-FIJ-243`).  
  * La edición de la bitácora histórica (es estrictamente inmutable bajo `RN-GLO-002`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `tab`, `lbl`, `tbl`, `spn`).

### 3.1 Disposición Visual del Modal de Trazabilidad (Wireframe Conceptual Markdown)

```text
+------------------------------------------------------------------------------------------------------------------------+
| [VENTANA MODAL: ITEMPLAN: 26-9913427334] (#mdlAuditoriaTrazabilidad)                                               [X] |
+------------------------------------------------------------------------------------------------------------------------+
| PESTAÑAS DE NAVEGACIÓN:                                                                                                |
| [  DETALLE IP  ] (#tabDetalleIp)             [  PLAN DE OBRA  ] (#tabPlanObra)                                         |
+------------------------------------------------------------------------------------------------------------------------+
| VISTA ACTIVA: PESTAÑA 1 - DETALLE IP                                                                                   |
|                                                                                                                        |
| TABLERO RESUMEN DE FECHAS CRÍTICAS OPERATIVAS (Detalle IP.png):                                                        |
| • FECHA DE CREACION:         2024-04-25 (#lblFechaCreacion)                                                            |
| • FECHA DE INICIO:           2024-04-26 (#lblFechaInicio)                                                              |
| • FECHA PREV. EJEC.:         2024-05-26 (#lblFechaPrevEjec)                                                            |
| • FECHA TERMINO:             - (#lblFechaTermino)                                                                      |
| • FECHA PRE LIQUIDACION:     - (#lblFechaPreLiquidacion)                                                               |
+------------------------------------------------------------------------------------------------------------------------+
| VISTA ACTIVA: PESTAÑA 2 - PLAN DE OBRA                                                                                 |
|                                                                                                                        |
| BITÁCORA TRANSACCIONAL DE MOVIMIENTOS (tblLogPlanObra):                                                                |
| +---------------------+-----------------------+---------------------+------------------------------------------------+ |
| | ACCIÓN              | USUARIO               | FECHA REGISTRO      | OBSERVACIONES                                  | |
| +---------------------+-----------------------+---------------------+------------------------------------------------+ |
| | CREACION            | TDP_GESTOR_01         | 2026-08-17 10:25:00 | Alta formal en Registro Obra PIN               | |
| | RECHAZO_COTIZACION  | TDP_SUPERVISOR_02     | 2026-08-25 16:10:12 | Partidas de materiales exceden metrado de sala | |
| +---------------------+-----------------------+---------------------+------------------------------------------------+ |
|                                                                                                                        |
| [Cerrar / x] (#btnCerrarModalAuditoria)                                                                                |
+------------------------------------------------------------------------------------------------------------------------+
```

### 3.2 Matriz de Campos y Catálogo de Componentes UI

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `btnVerLog` | Botón de Ícono | Sí | Botón con **ícono de lupa** en columna **VER LOG** de la grilla. Dispara `onClick`. | Abre el diálogo modal `mdlAuditoriaTrazabilidad` y solicita los datos de fechas y bitácora. |
| `mdlAuditoriaTrazabilidad` | Modal Emergente | Sí | Ventana modal contenedora de trazabilidad. | Backdrop bloqueante. Cabecera dinámica: "ITEMPLAN: [CÓDIGO_ITEMPLAN]". |
| `tabGroupTrazabilidad` | Contenedor de Pestañas | Sí | Agrupador de pestañas de navegación interna. Dispara `onTabChange`. | Contiene **estrictamente 2 tabs**: "DETALLE IP" y "PLAN DE OBRA". |
| `tabDetalleIp` | Pestaña de Navegación | Sí | Tab 1: Tablero con fechas clave de Planta Interna. | Presenta tarjetas resumen con las fechas del ciclo operativo del expediente. |
| `lblFechaCreacion` | Etiqueta Informativa | Sí | FECHA DE CREACION: Muestra la fecha de registro inicial de la obra. | Solo lectura. Formato `YYYY-MM-DD` (ej. `2024-04-25`). |
| `lblFechaInicio` | Etiqueta Informativa | Sí | FECHA DE INICIO: Muestra la fecha programada de arranque de obra. | Solo lectura. Formato `YYYY-MM-DD` (ej. `2024-04-26`). |
| `lblFechaPrevEjec` | Etiqueta Informativa | Sí | FECHA PREV. EJEC.: Muestra la fecha prevista de culminación. | Solo lectura. Formato `YYYY-MM-DD` (ej. `2024-05-26`). |
| `lblFechaTermino` | Etiqueta Informativa | No | FECHA TERMINO: Fecha efectiva de término físico de obra. | Solo lectura. Muestra `-` si la obra está pendiente. |
| `lblFechaPreLiquidacion` | Etiqueta Informativa | No | FECHA PRE LIQUIDACION: Fecha de envío a preliquidación. | Solo lectura. Muestra `-` si aún no preliquida. |
| `tabPlanObra` | Pestaña de Navegación | Sí | Tab 2: Bitácora transaccional histórica. | Despliega grilla cronológica de intervenciones en `log_planobra`. |
| `tblLogPlanObra` | Grilla DataTable | Sí | Tabla de eventos dentro de `tabPlanObra`. | Columnas: ACCIÓN, USUARIO, FECHA REGISTRO, OBSERVACIONES. |
| `btnCerrarModalAuditoria` | Botón de Ícono | Sí | Botón "x" en esquina superior derecha del modal. Dispara `onClick`. | Cierra `mdlAuditoriaTrazabilidad` retornando el foco a la fila de la grilla. |
| `spnCargaTrazabilidad` | Spinner de Progreso | No | Indicador visual mientras se descargan las bitácoras. | Se muestra activo al interior del modal durante la consulta asíncrona. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Acceso condicionado al Permiso DB ID 96 para roles EECC y TDP autorizados. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | La información de `tabPlanObra` debe ser inmutable e idéntica a los registros de `log_planobra`. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe ser un registro válido en el sistema. | Integridad de Datos |
| `RN-FIJ-017` | Aislamiento Territorial y Seguridad por Contrata | Los usuarios de EECC solo pueden consultar trazabilidad de Itemplans de su propia empresa. | Filtro de Seguridad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Advertencia y Error:**
  * `MSG-FIJ-722`: `"Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."` (Perfil sin permiso DB 96).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnVerLog` (Disparador en Columna "VER LOG"):**
  * *Función Operativa:* Abrir la consola de auditoría para la fila seleccionada.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el **ícono de lupa**.
  * *Validación y Reglas Asociadas:* Captura el `itemplanId` de la fila y solicita el paquete de trazabilidad.
  * *Feedback Visual al Usuario:* Despliega el modal emergente centrado en pantalla con backdrop bloqueante.

* **`tabGroupTrazabilidad` y Pestañas Oficiales:**
  * *Función Operativa:* Segmentar la información histórica en dos dimensiones: fechas de Planta Interna (**DETALLE IP**) y bitácora transaccional (**PLAN DE OBRA**).
  * *Evento / Acción Disparadora:* Evento `onTabChange` al hacer clic en cada pestaña.
  * *Feedback Visual al Usuario:* Transición fluida entre pestañas (`mat-tab-group`) sin recarga de página.

* **`tblLogPlanObra` (Tabla de Bitácora Histórica):**
  * *Función Operativa:* Presentar el historial de auditoría inmutable de intervenciones sobre la obra.
  * *Feedback Visual al Usuario:* Tabla paginada y ordenada cronológicamente de forma descendente.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-244 @smoke @happy_path
Escenario: Apertura de modal de auditoría desde el ícono de lupa en la columna "VER LOG"
  Dado que el operador visualiza el Itemplan "26-9913427334" en la grilla principal
  Cuando hace clic en el botón con ícono de lupa en la columna "VER LOG"
  Entonces el sistema despliega el modal interactivo "mdlAuditoriaTrazabilidad" titulado "ITEMPLAN: 26-9913427334"
  Y presenta exactamente dos pestañas de navegación: "DETALLE IP" y "PLAN DE OBRA"
  Y no muestra ninguna pestaña de evidencias en el modal.

@HU-FIJ-244 @happy_path @tabs
Escenario: Navegación entre las pestañas "DETALLE IP" y "PLAN DE OBRA"
  Dado que el modal de auditoría está abierto para el Itemplan "26-9913427334"
  Cuando el usuario se ubica en la pestaña "DETALLE IP"
  Entonces visualiza las fechas de Creación ("2026-08-17 10:25:00"), Prevista ("2026-11-15"), Terminado ("PENDIENTE") y Prev Validación ("2026-11-30")
  Cuando hace clic en la pestaña "PLAN DE OBRA"
  Entonces visualiza la tabla "tblLogPlanObra" con las acciones registradas, usuarios responsables, fechas exactas y observaciones.

@HU-FIJ-244 @happy_path @close
Escenario: Cierre del modal y preservación del estado de la grilla
  Dado que el usuario auditó la trazabilidad del Itemplan en el modal
  Cuando pulsa el botón "x" de la esquina superior derecha
  Entonces el modal se cierra inmediatamente
  Y la pantalla retorna a la grilla principal conservando los filtros activos y la página actual.
```
