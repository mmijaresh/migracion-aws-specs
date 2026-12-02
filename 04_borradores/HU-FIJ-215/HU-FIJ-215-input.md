---
id: "HU-FIJ-215"
title: "Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR (getBandejaAtencionSolicitud)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-219"
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-023"
  - "RN-FIJ-026"
  - "RN-FIJ-028"
  - "RN-FIJ-035"
  - "RN-FIJ-073"
legacy_reference:
  route: "/getBandejaAtencionSolicitud"
  permission_db_id: 129
  endpoint: "controllers/cf_liquidacion/C_bandeja_atencion_solicitud_vr.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-215`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-215` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio en Bandeja de Atención de Solicitudes VR (`getBandejaAtencionSolicitud`) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja Atención Solicitud VR (`/getBandejaAtencionSolicitud`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`, `CAP`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de atención de solicitudes VR, seleccionar obligatoriamente al menos un criterio de filtrado (Jefatura, EECC, Fase, Tipo de Solicitud, Estado de Atención o código de ItemPlan), accionar el botón "CONSULTAR" (teniendo en cuenta que si no se aplica ningún filtro no se traen datos debido a la alta volumetría de la tabla y la complejidad de las queries) y visualizar la grilla interactiva de 12 columnas con información de Vale de Reserva de 7 dígitos, Vale de Reserva del robot RPA (`VR ROBOT`), tipos concatenados y trazabilidad del gestor validador, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar de manera simétrica y transparente el avance de atención de las solicitudes de cambio de materiales generadas para las obras, permitiendo a la contrata conocer la resolución de sus solicitudes y a Integratel supervisar la gestión operativa y la sincronización con el robot RPA, protegiendo a su vez el rendimiento del motor de base de datos al evitar consultas masivas no indexadas (full table scans). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles activos con Permiso DB ID 129 (`Bandeja Atencion Solicitud`):
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID: 127 - Consulta EECC acotada)
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145 - Auditor Principal TDP)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126 - Soporte Técnico Zonal TDP)
  * `DESPLIEGUE_SOPORTE` (ID: 106 - Soporte Despliegue)
  * `TI_SOPORTE` (ID: 149 - Soporte TI Central)
  * `ADMINISTRADOR` (ID: 4 - Gobierno Global)
  * `CAP` (ID: 45 - Auditor Financiero / Control Presupuestal)
* **Segregación de Funciones y Control de Tenencia (SoD / Multi-tenant):**
  * **Empresa Colaboradora (EECC):** Restricción obligatoria a nivel de API y consulta; solo puede ver solicitudes pertenecientes a su propia empresa (`idEmpresaColabSession`). El selector de EECC se pre-selecciona y bloquea.
  * **Integratel (TDP):** Acceso irrestricto a nivel nacional con capacidad de seleccionar cualquier contrata o consultar la totalidad.
* **Módulo Estrictamente Read-Only:** Cero permisos de mutación (POST de actualización, PUT, DELETE). Todas las operaciones de esta pantalla corresponden a consultas de lectura.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:status:read`, `fija:materiales:read`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:empresa_colab` (para usuarios contratistas).
* **Comportamiento en Frontend (Angular 18+):** Enrutamiento validado por `PermissionGuard` con directiva `*hasPermission="'fija:vr:status:read'"`. Si no cuenta con el permiso, redirige a vista de acceso denegado emitiendo `MSG-FIJ-622`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PreAuthorize("hasAuthority('SCOPE_fija:vr:status:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando una Empresa Colaboradora registra solicitudes de adición, devolución o modificación de materiales sobre una obra en ejecución, requiere supervisar en qué estado de evaluación se encuentra su pedido. De igual forma, Integratel necesita un tablero consolidado de auditoría logística para verificar qué analista atendió cada solicitud y constatar la asignación del Vale de Reserva automatizado por el robot RPA.
* **Paso previo en la operación:** La contrata emitió una solicitud de cambio de materiales desde la Bandeja de Solicitud VR (`HU-FIJ-219`, `HU-FIJ-220`).
* **Paso posterior en la operación:** El operador examina el desglose granular de materiales en el modal de consulta (`HU-FIJ-216`) y procede con la programación logística o revisión de rechazos.
* **Premisas de Estado y Gobernanza de Consultas:**
  * Las solicitudes registradas residen en `solicitud_vale_reserva` con sus ítems en `solicitud_vale_reserva_detalle`.
  * Los estados consolidados corresponden a `ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, `ATENCIÓN RECHAZADA` o `ATENCIÓN TOTAL` (`RN-FIJ-026`).
  * **Regla Mandatoria de Filtrado Previo (`RN-FIJ-073`):** Dada la alta volumetría de información en la tabla `solicitud_vale_reserva` y la complejidad de las consultas relacionales requeridas (joins con `solicitud_vale_reserva_detalle`, `planobra`, `usuario`, etc.), **si no se aplica ningún filtro y se pulsa el botón "CONSULTAR", el sistema NO trae datos (la grilla no retorna registros, mostrando la tabla vacía)**. Es mandatorio que el usuario ingrese o seleccione necesariamente al menos un (1) criterio de búsqueda (`cboJefatura`, `cboEecc`, `cboFase`, `cboTipoSolicitud`, `cboEstadoAtencion` o `txtItemPlan`) para que la consulta sea despachada y se popule la grilla.
* 🚫 **Fuera de Alcance:** La validación o rechazo transaccional de materiales (se ejecuta en la Bandeja Solicitud VR por Gestores TDP), la creación o edición de solicitudes de Vale de Reserva, y la aprobación de órdenes CAPEX/OPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboJefatura` | Selector Desplegable (`Select2`) | No | Filtra por Jefatura territorial, dispara onChange | Despliega catálogo maestro de zonales/jefaturas SAP | ✅ Entregado |
| `cboEecc` | Selector Desplegable (`Select2`) | No | Filtra por Empresa Colaboradora, dispara onChange | Despliega catálogo de EECC. Para usuario contratista, fijado en solo lectura | ✅ Entregado |
| `cboFase` | Selector Desplegable (`Select2`) | No | Filtra por año operativo, dispara onChange | Valor por defecto: año en curso (`2026`). Permite seleccionar años históricos | ✅ Entregado |
| `cboTipoSolicitud` | Selector Desplegable (`Select2`) | No | Filtra por tipo de movimiento, dispara onChange | Opciones fijas: `Adicionar`, `Devolucion`, `Modificar` | ✅ Entregado |
| `cboEstadoAtencion` | Selector Desplegable (`Select2`) | No | Filtra por estado consolidado, dispara onChange | Opciones: `Atencion Parcial`, `Atencion Pendiente`, `Atencion Rechazada`, `Atencion Total` | ✅ Entregado |
| `txtItemPlan` | Cuadro de Texto / Input | No | Filtra puntualmente por código de obra, dispara onInput / onEnter | Longitud máxima 13 caracteres alfanuméricos | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Ejecuta consulta HTTP GET/POST, dispara onClick | Valida que al menos un (1) filtro de búsqueda esté seleccionado o ingresado. **Si no se aplica ningún filtro, no trae datos (muestra tabla vacía / `No data available in table` corroborado en `assets/Filtros.png`)**. Con al menos un filtro activo, despacha la petición al backend y renderiza los resultados en `tblAtencionSolicitudVr` (`assets/Grilla principal.png`) | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Buscador reactivo rápido interno, dispara onInput / debounce 300ms | Filtra en tiempo real sobre todas las columnas de la tabla en memoria cliente | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Cambia tamaño de página, dispara onChange | Opciones: 15 (defecto), 30, 45, Todo | ✅ Entregado |
| `btnPrint` | Botón de Acción | No | Genera vista de impresión, dispara onClick | Abre diálogo de impresión del navegador con estilos CSS de reporte | ✅ Entregado |
| `btnFullScreen` | Botón de Acción | No | Alterna pantalla completa, dispara onClick | Maximiza la vista de la grilla ocultando paneles superiores y laterales | ✅ Entregado |
| `btnExportExcel` | Botón de Acción | No | Exporta grilla a Excel, dispara onClick | Genera y descarga archivo `.xlsx` con los registros filtrados | ✅ Entregado |
| `btnExportCsv` | Botón de Acción | No | Exporta grilla a CSV, dispara onClick | Genera y descarga archivo `.csv` delimitado por comas | ✅ Entregado |
| `tblAtencionSolicitudVr` | Grilla DataTable | Sí | Despliega listado de solicitudes, ordenamiento reactivo | Grilla interactiva de 12 columnas con scroll horizontal y ordenamiento por cabecera | ✅ Entregado |
| `btnConsultarDetalle` | Botón de Fila (Ícono Llave Inglesa / Herramienta) | Sí | Abre modal de detalle "CONSULTA", dispara onClick | Columna 1 (ACCIÓN): Botón interactivo con ícono de herramienta (llave inglesa) corroborado en `assets/Grilla principal.png`. Captura `codigo_solicitud` y emite evento hacia `HU-FIJ-216` | ✅ Entregado |
| `lblItemPlan` | Etiqueta / Texto | Sí | Muestra código de obra (13 car.) | Columna 2: Solo lectura (ej. `26-9425212545`) | ✅ Entregado |
| `lblCodigo` | Etiqueta / Texto | Sí | Muestra código correlativo de solicitud | Columna 3: Código numérico/alfanumérico único (ej. `201935988`) | ✅ Entregado |
| `lblVr` | Etiqueta / Texto | Sí | Muestra código de Vale de Reserva (7d) | Columna 4: Código VR numérico de 7 dígitos (`RN-FIJ-023`) | ✅ Entregado |
| `lblVrRobot` | Etiqueta / Texto | Sí | Muestra código de VR asignado al robot | Columna 5: Código para sincronización RPA (`RN-FIJ-028`) | ✅ Entregado |
| `lblJefatura` | Etiqueta / Texto | Sí | Muestra demarcación territorial zonal | Columna 6: Solo lectura (ej. `LIMA`, `AREQUIPA`) | ✅ Entregado |
| `lblEecc` | Etiqueta / Texto | Sí | Razón social de la contrata | Columna 7: Solo lectura (ej. `DOMINION`, `COBRA`) | ✅ Entregado |
| `lblFase` | Etiqueta / Numérico | Sí | Año operativo de la obra | Columna 8: Solo lectura (ej. `2026`) | ✅ Entregado |
| `lblTipo` | Etiqueta / Texto | Sí | Tipos de movimientos en la solicitud | Columna 9: Concatenados por coma si hay múltiples (`RN-FIJ-035`) | ✅ Entregado |
| `lblFechaAtencion` | Etiqueta / Fecha y Hora | No | Marca temporal de atención | Columna 10: `DD/MM/AAAA HH:MM:SS` | ✅ Entregado |
| `lblUsuarioValidacion` | Etiqueta / Texto | No | Nombre/ID del gestor validador TDP | Columna 11: Traza de usuario que atendió la solicitud (`RN-FIJ-027`) | ✅ Entregado |
| `bdgEstado` | Badge de Estado Consolidado | Sí | Estado general de la solicitud | Columna 12: Badges (`ATENCIÓN PENDIENTE`, `ATENCIÓN PARCIAL`, etc.) | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de ItemPlan, Solicitud y Vale de Reserva son inmutables durante la consulta. | Integridad |
| `RN-GLO-002` | Autorización y Segregación SoD | Módulo 100% read-only. Contratas restringidas a sus propias solicitudes. | Seguridad / SoD |
| `RN-FIJ-023` | Formato Vale de Reserva | El código VR mostrado respeta la máscara estricta de 7 dígitos numéricos. | Formato |
| `RN-FIJ-026` | Determinación Dinámica de Estado | Estado consolidado evaluado por sumatoria de partidas validadas, pendientes y rechazadas. | Lógica de Negocio |
| `RN-FIJ-028` | Trazabilidad Robot RPA | Exhibición de `VR ROBOT` para auditar la asignación automatizada en SAP. | Trazabilidad |
| `RN-FIJ-035` | Concatenación de Tipos Múltiples | Solicitudes multimovimiento presentan sus tipos concatenados por coma (ej. `ADICIONAR,MODIFICAR`). | Presentación |
| `RN-FIJ-073` | Obligatoriedad de Criterio de Filtrado en Consulta | Para ejecutar la consulta sobre la bandeja de atención de solicitudes VR es mandatorio aplicar al menos un (1) filtro de búsqueda (Jefatura, EECC, Fase, Tipo de Solicitud, Estado de Atención o ItemPlan). Si se presiona CONSULTAR sin filtros, el sistema no trae datos. Esta medida es mandatoria debido a la alta volumetría de la tabla `solicitud_vale_reserva` y la complejidad de sus queries de unión, previniendo sobrecargas de base de datos y consultas masivas no acotadas. | Bloqueante / Rendimiento |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Seguridad:**  
  * `MSG-FIJ-622`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Atención de Solicitudes VR."`
* **Mensaje de Sesión Caducada:**  
  * `MSG-FIJ-621`: `"Su sesión ha caducado, actualizar la página"`
* **Mensaje Informativo de Búsqueda sin Resultados:**  
  * `MSG-FIJ-623`: `"No se encontraron registros para los criterios de búsqueda seleccionados."`
* **Mensajes Informativos de Estado RPA:**  
  * `MSG-FIJ-624`: `"CHECK RPA PENDIENTE"`
  * `MSG-FIJ-625`: `"RPA 100%"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosAtencion` (Panel de Filtros Superiores) y `btnConsultar`:**
  * *Función Operativa:* Permite combinar 6 dimensiones de consulta para acotar las solicitudes listadas (`Jefatura`, `EECC`, `Fase`, `Tipo de Solicitud`, `Estado Atención` e `ItemPlan`).
  * *Comportamiento Reactivo y Protección de Queries (`RN-FIJ-073`):*
    - **Obligatoriedad de Filtrado:** Debido a la alta volumetría histórica de la tabla `solicitud_vale_reserva` y al costo de procesamiento de sus queries (joins de partidas y detalles de materiales), **si el usuario hace clic en el botón CONSULTAR sin haber seleccionado ni ingresado ningún filtro, la grilla NO trae datos y permanece vacía** (`No data available in table`, corroborado en `assets/Filtros.png`).
    - **Activación de Búsqueda:** Es indispensable ingresar o seleccionar como mínimo un criterio (por ejemplo, `Seleccionar Estado Atencion: Atencion Parcial`, corroborado en `assets/Grilla principal.png`) para que el botón CONSULTAR despache la consulta al backend y popule la grilla interactiva.
  * *Restricción de Tenencia EECC:* Si el usuario es de contrata, `cboEecc` se bloquea con su empresa asignada.
* **`txtBuscarRegistros` (Input de Búsqueda Rápida):**
  * *Función Operativa:* Filtra reactivamente sobre las 12 columnas de `tblAtencionSolicitudVr` con `debounceTime(300)`.
* **`tblAtencionSolicitudVr` (Grilla Principal de 12 Columnas):**
  * *Función Operativa:* Despliega el resumen consolidado de las solicitudes sin permitir mutación de datos.
  * *Badge de Estado Consolidado (`bdgEstado`):*
    - `ATENCIÓN PENDIENTE`: Fondo gris neutro / texto oscuro.
    - `ATENCIÓN PARCIAL`: Fondo amarillo suave / texto oscuro.
    - `ATENCIÓN RECHAZADA`: Fondo rojo suave / texto rojo oscuro.
    - `ATENCIÓN TOTAL`: Fondo verde suave / texto verde oscuro.
* **`btnConsultarDetalle` (Botón de Acción en Fila):**
  * *Función Operativa:* Representado visualmente por un ícono de herramienta / llave inglesa en la columna ACCIÓN (`assets/Grilla principal.png`). Abre el modal de consulta granular de partidas de materiales (`HU-FIJ-216`) sin navegación de página.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Layout:** Encabezado institucional, barra de filtros superior en card colapsable, barra de herramientas utilitarias y grilla responsiva con scroll horizontal.
* **Manejo de Estado:** Angular Signals y componentes standalone optimizados para consultas asíncronas con feedback de carga mediante skeleton table.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-215 @validation @sin_filtros
Escenario: Intento de consulta sin filtros aplicados no retorna datos por regla de volumetría
  Dado que un usuario autorizado accede a la bandeja "/getBandejaAtencionSolicitud"
  Y mantiene todos los selectores de filtro en su estado inicial sin seleccionar
  Y el campo "txtItemPlan" se encuentra vacío
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema valida que no existen criterios de búsqueda aplicados
  Y no ejecuta la consulta masiva sobre la tabla "solicitud_vale_reserva"
  Y la grilla "tblAtencionSolicitudVr" no trae datos y muestra "No data available in table"
  Y preserva el rendimiento y la estabilidad del motor de base de datos.

@HU-FIJ-215 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes aplicando al menos un filtro de búsqueda
  Dado que un usuario autorizado (EECC o Integratel TDP) accede a "/getBandejaAtencionSolicitud"
  Cuando selecciona el filtro "cboEstadoAtencion" con el valor "Atencion Parcial"
  Y presiona el botón "btnConsultar"
  Entonces el sistema valida que existe al menos un criterio activo y ejecuta la consulta
  Y despliega la grilla "tblAtencionSolicitudVr" con 12 columnas pobladas de datos
  Y presenta en la columna ACCIÓN el botón con ícono de llave inglesa para consultar el detalle
  Y presenta en "bdgEstado" el estado consolidado de atención "ATENCIÓN PARCIAL"
  Y muestra el código de 7 dígitos en "lblVr" y el código asignado en "lblVrRobot"
  Y si la solicitud incluye movimientos múltiples, la columna "lblTipo" los muestra concatenados por coma.

@HU-FIJ-215 @filtering @busqueda_itemplan
Escenario: Búsqueda puntual inmediata por código de ItemPlan
  Dado que el operador ingresa el código "26-9425212545" en "txtItemPlan"
  Cuando hace clic en el botón "btnConsultar"
  Entonces el sistema filtra el dataset y despliega exclusivamente las solicitudes asociadas a dicha obra
  Y detalla en "lblFechaAtencion" la marca temporal y en "lblUsuarioValidacion" el gestor que ejecutó la validación.

@HU-FIJ-215 @security @sod_eecc
Escenario: Control de tenencia y restricción estricta de visibilidad para Contratas EECC
  Dado que un usuario con rol "TERRITORIO_INGENIERIA_CONTRATAS" perteneciente a "DOMINION" inicia sesión
  Cuando accede a la bandeja "/getBandejaAtencionSolicitud"
  Entonces el selector "cboEecc" se fija automáticamente en "DOMINION" y se deshabilita para edición
  Y la grilla únicamente lista solicitudes asociadas a su empresa colaboradora
  Impidiendo el acceso o visualización de solicitudes pertenecientes a otras contratas.

@HU-FIJ-215 @negative @no_records
Escenario: Notificación ante consulta con filtro que no arroja registros coincidentes
  Dado que el operador aplica un filtro válido que no arroja resultados coincidentes en base de datos
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema limpia la grilla y presenta el mensaje informativo "MSG-FIJ-623": "No se encontraron registros para los criterios de búsqueda seleccionados."
```\n