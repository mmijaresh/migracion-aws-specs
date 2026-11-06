---
id: "HU-FIJ-244"
title: "Auditoría y Trazabilidad de Itemplan en Modal de 3 Pestañas"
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
status: "Draft"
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
* **Título de la Historia:** Auditoría y Trazabilidad de Itemplan en Modal de 3 Pestañas (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Cotización PIN (`/bandejaCotizacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Operador de Empresa Colaboradora (EECC) y Gestor de Integratel (TDP) (Perfiles autorizados con Permiso DB ID 96: `TERRITORIO_INGENIERIA_CONTRATAS` [127], `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_JEFE` [132], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el botón con ícono de ojo ubicado en la columna ACCIÓN de la grilla principal, abrir una ventana modal interactiva titulada "ITEMPLAN: [CÓDIGO_ITEMPLAN]" estructurada en tres pestañas temáticas ("DETALLES OP", "PLAN DE OBRA" y "EVIDENCIA"), e inspeccionar las fechas clave del expediente, la bitácora histórica transaccional y los documentos técnicos adjuntos, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar integralmente los antecedentes operativos de la obra, verificar plazos contractuales y revisar observaciones técnicas emitidas en etapas previas sin abandonar la vista de la grilla. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles EECC y TDP con Permiso DB ID `96`: `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`), `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_pin:read` (Permiso DB ID `96`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (para validar que el operador EECC solo consulte la trazabilidad de sus propias obras).
* **Comportamiento en Frontend (Angular 18+):** El botón de ícono de ojo solo se renderiza si el usuario posee `*hasPermission="'fija:cotizacion_pin:read'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/obras/{itemplan}/trazabilidad` asegurado con `@PreAuthorize("hasAuthority('fija:cotizacion_pin:read')")`. Valida la pertinencia territorial y de contrata del expediente antes de retornar las colecciones de auditoría.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Durante la etapa de cotización, tanto la contrata como el gestor necesitan auditar el historial de la obra para conocer por qué fue rechazada previamente, cuándo fue creada o qué compromisos de plazos existen. Este modal consolida la trazabilidad de `log_planobra` y la gestión documental de evidencias.
* **Paso previo en la operación:** El usuario localiza la obra en la grilla principal de la Bandeja de Cotización (`HU-FIJ-243`).
* **Paso posterior en la operación:** Tras verificar el historial, el usuario cierra el modal mediante el control "x" y procede a la cotización en Detalle de Obra (`HU-FIJ-245`).
* **Premisas de Estado:** El Itemplan debe existir y pertenecer al ámbito autorizado del usuario autenticado.
* 🚫 **Fuera de Alcance:** La mutación de estados de obra, la edición de la bitácora histórica (es estrictamente inmutable bajo `RN-GLO-002`) y la carga o eliminación de documentos de evidencia (gestionados en Detalle de Obra).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `tab`, `lbl`, `tbl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAuditoriaTrazabilidad` | Botón de Ícono | Sí | Botón con ícono de ojo en columna ACCIÓN de la grilla. Dispara `onClick`. | Abre el diálogo modal `mdlAuditoriaTrazabilidad` y solicita los datos de trazabilidad. | ✅ Entregado |
| `mdlAuditoriaTrazabilidad` | Modal Emergente | Sí | Ventana modal contenedora de trazabilidad. | Backdrop bloqueante. Cabecera dinámica: "ITEMPLAN: [CÓDIGO_ITEMPLAN]". | ✅ Entregado |
| `tabGroupTrazabilidad` | Contenedor de Pestañas | Sí | Agrupador de pestañas de navegación interna. Dispara `onTabChange`. | Contiene 3 tabs: "DETALLES OP", "PLAN DE OBRA" y "EVIDENCIA". | ✅ Entregado |
| `tabDetallesOp` | Pestaña de Navegación | Sí | Tab 1: Tablero con fechas clave de la obra. | Presenta tarjetas resumen con las fechas del ciclo operativo. | ✅ Entregado |
| `lblFechaCreacion` | Etiqueta Informativa | Sí | Muestra la fecha y hora de registro inicial de la obra. | Solo lectura. Formato `YYYY-MM-DD HH:mm:ss`. | ✅ Entregado |
| `lblFechaPrevista` | Etiqueta Informativa | Sí | Muestra la fecha programada de ejecución. | Solo lectura. Formato `YYYY-MM-DD`. | ✅ Entregado |
| `lblFechaTerminado` | Etiqueta Informativa | No | Muestra la fecha efectiva de culminación física de trabajos. | Solo lectura. Muestra "PENDIENTE" si no ha culminado. | ✅ Entregado |
| `lblFechaPrevValidacion` | Etiqueta Informativa | Sí | Muestra el plazo límite para dictamen de validación por TDP. | Solo lectura. Formato `YYYY-MM-DD`. | ✅ Entregado |
| `lblFechaCancelado` | Etiqueta Informativa | No | Muestra la fecha de anulación si el expediente fue cancelado. | Solo lectura. Renderizado condicional únicamente si fue dado de baja. | ✅ Entregado |
| `tabPlanObra` | Pestaña de Navegación | Sí | Tab 2: Bitácora transaccional histórica. | Despliega grilla cronológica de intervenciones en `log_planobra`. | ✅ Entregado |
| `tblLogPlanObra` | Grilla DataTable | Sí | Tabla de eventos dentro de `tabPlanObra`. | Columnas: ACCIÓN, USUARIO, FECHA REGISTRO, OBSERVACIONES. | ✅ Entregado |
| `tabEvidencia` | Pestaña de Navegación | Sí | Tab 3: Gestión documental de evidencias. | Lista documentos técnicos y cartas de sustento vinculadas. | ✅ Entregado |
| `tblEvidencias` | Grilla DataTable | Sí | Tabla de documentos en `tabEvidencia`. | Columnas: TIPO DOCUMENTO, N° CARTA, NOMBRE ARCHIVO, ACCIÓN. | ✅ Entregado |
| `btnDescargarEvidencia` | Botón de Acción | Sí | Botón de descarga para cada archivo de evidencia. Dispara `onClick`. | Descarga el sustento técnico desde el repositorio documental. Alerta `MSG-FIJ-725` si no existe. | ✅ Entregado |
| `btnCerrarModalAuditoria` | Botón de Ícono | Sí | Botón "x" en esquina superior derecha del modal. Dispara `onClick`. | Cierra `mdlAuditoriaTrazabilidad` retornando el foco a la fila de la grilla. | ✅ Entregado |
| `spnCargaTrazabilidad` | Spinner de Progreso | No | Indicador visual mientras se descargan las bitácoras. | Se muestra activo al interior del modal durante la consulta asíncrona. | ✅ Entregado |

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
  * `MSG-FIJ-725`: `"El archivo de evidencia técnica no se encuentra disponible para descarga."` (Fallo en la resolución del archivo físico o URL firmada).
  * `MSG-FIJ-722`: `"Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."` (Perfil sin permiso DB 96).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnAuditoriaTrazabilidad` (Disparador en Grilla):**
  * *Función Operativa:* Abrir la consola de auditoría para la fila seleccionada.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de ojo.
  * *Validación y Reglas Asociadas:* Captura el `itemplanId` de la fila y solicita el paquete de trazabilidad.
  * *Feedback Visual al Usuario:* Despliega el modal emergente centrado en pantalla con backdrop bloqueante.

* **`tabGroupTrazabilidad` y Pestañas Temáticas:**
  * *Función Operativa:* Segmentar la información histórica en dimensiones operativas (fechas, bitácora y documentos).
  * *Evento / Acción Disparadora:* Evento `onTabChange` al hacer clic en cada tab.
  * *Validación y Reglas Asociadas:* Carga perezosa (lazy loading) o renderizado reactivo de colecciones.
  * *Feedback Visual al Usuario:* Transición fluida entre pestañas (`mat-tab-group`) sin parpadeo de pantalla.

* **`tblLogPlanObra` (Tabla de Bitácora Histórica):**
  * *Función Operativa:* Mostrar cronológicamente cada intervención (creación, cotización, observaciones, devoluciones).
  * *Evento / Acción Disparadora:* Carga de la pestaña "PLAN DE OBRA".
  * *Validación y Reglas Asociadas:* Muestra textos completos de observaciones técnicas y nombres de usuario.
  * *Feedback Visual al Usuario:* Grilla compacta con orden descendente por fecha (`FECHA REGISTRO`).

* **`btnDescargarEvidencia` (Descarga Documental):**
  * *Función Operativa:* Proveer acceso a especificaciones de sala, diagramas o cartas técnicas de cotización.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de descarga.
  * *Validación y Reglas Asociadas:* Genera URL de descarga segura; si el archivo no existe, captura el error y alerta con `MSG-FIJ-725`.
  * *Feedback Visual al Usuario:* Apertura de descarga en segundo plano en navegador.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal reactivo `MatDialog` con tamaño ancho (`width: 800px`), cabecera fija con botón de cierre "x", contenedor `mat-tab-group` y barra inferior informativa.
* **Manejo de Estado Reactivo:** Datos de trazabilidad administrados mediante un servicio `TrazabilidadService` que retorna un observable tipado `{ detallesOp, planObra, evidencias }`, mapeado a una Angular Signal.
* **Flujo de Interacción:**
  1. El usuario hace clic en el ícono de ojo de un Itemplan en la grilla.
  2. Se abre el modal `mdlAuditoriaTrazabilidad` mostrando inicialmente el tab "DETALLES OP".
  3. El usuario revisa las fechas programadas y cambia al tab "PLAN DE OBRA".
  4. Inspecciona la bitácora histórica y los motivos de intervenciones anteriores.
  5. Pasa al tab "EVIDENCIA" y descarga la carta técnica o sustento de cotización.
  6. Pulsa en el botón "x" (`btnCerrarModalAuditoria`) para cerrar el diálogo y regresar exactamente a su posición en la grilla.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-244 @smoke @happy_path
Escenario: Apertura de modal de trazabilidad e inspección de las 3 pestañas
  Dado que el usuario visualiza el Itemplan "24-1960413711" en la grilla principal
  Cuando hace clic sobre el ícono de ojo en la columna "ACCIÓN"
  Entonces el sistema despliega el modal "mdlAuditoriaTrazabilidad" con título "ITEMPLAN: 24-1960413711"
  Y la pestaña "DETALLES OP" muestra las fechas de Creación, Prevista, Terminado, Validación y Cancelado
  Y al alternar a "PLAN DE OBRA" lista la bitácora de intervenciones ordenadas cronológicamente
  Y al alternar a "EVIDENCIA" lista los documentos de sustento disponibles.

@HU-FIJ-244 @happy_path @download
Escenario: Descarga exitosa de documento de evidencia técnica
  Dado que el usuario se encuentra en la pestaña "EVIDENCIA" del modal
  Cuando hace clic en el botón "btnDescargarEvidencia" de la carta de cotización
  Entonces el sistema descarga el archivo técnico correspondiente sin errores.

@HU-FIJ-244 @negative @missing_file
Escenario: Alerta visual ante archivo documental no disponible
  Dado que el usuario intenta descargar una evidencia cuyo archivo físico no existe en el repositorio
  Cuando hace clic en "btnDescargarEvidencia"
  Entonces el sistema captura el error HTTP 404
  Y muestra la alerta visual "MSG-FIJ-725" sin cerrar el modal de trazabilidad.

@HU-FIJ-244 @alternative @close
Escenario: Cierre de modal mediante botón "x"
  Dado que el usuario se encuentra inspeccionando el historial en el modal
  Cuando hace clic en el botón "btnCerrarModalAuditoria" ("x")
  Entonces el modal se cierra inmediatamente
  Y el foco y los filtros de la grilla principal se mantienen inalterados.
```\n