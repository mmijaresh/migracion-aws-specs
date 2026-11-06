---
id: "HU-FIJ-249"
title: "Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDPENDIENTES"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
legacy_reference:
  route: "/bandPendientes"
  permission_db_id: 65
  endpoint: "controllers/cf_plantaInterna/C_bandeja_pendientes.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-249`  
> **Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-249` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Interna Pendiente (`/bandPendientes`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) (Perfiles técnicos oficiales autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de órdenes de Planta Interna pendientes de ejecución o liquidación, aplicar filtros selectivos por Proyecto, Subproyecto autocompletable y/o código de Itemplan (sin selectores redundantes de Tipo Planta), y visualizar una grilla paginada de 11 columnas con el código de Itemplan en texto plano inmutable y paginación fija de 15 registros por vista, (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear con exactitud la cartera viva de órdenes en sala técnica, localizando de forma inmediata las PTRs asignadas y optimizando la interfaz mediante la eliminación de filtros obsoletos. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular de supervisión de órdenes en centrales y nodos.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue de Red Fija.
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Operador de Empresa Colaboradora. Consulta órdenes asignadas a su contrata (`custom:eecc_id`).
  * `DESPLIEGUE_SOPORTE` (ID `106`) y `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte operativo y TI.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:ptr_pendiente_pin:read` (homologado con Permiso DB ID `65`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado por la directiva estructural `*hasPermission="'fija:ptr_pendiente_pin:read'"`. Si el usuario no cuenta con el scope, el enrutador bloquea la vista y muestra la notificación toast `MSG-FIJ-742`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/pendientes` protegido por `@PreAuthorize("hasAuthority('fija:ptr_pendiente_pin:read')")`. El servicio fija de manera inmutable `idTipoPlanta = 2` (Planta Interna) en la consulta SQL/JPA.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Dentro del ciclo de vida general de Planta Interna (`planta_interna.md`), una vez atendida la Orden de Compra (Hito 9.5), las obras transicionan a la fase `EN OBRA`. Esta historia centraliza el tablero de control de consulta pasiva donde se auditan las PTRs en curso antes de ingresar a la fase de liquidación (Hito 9.6).
* **Paso previo en la operación:** La cotización de la obra fue aprobada en la Bandeja de Aprobación PIN (`bandeja_aprobacion_interna_pin.md`), se generó la OC y la orden pasó a ejecución física.
* **Paso posterior en la operación:** Los auditores verifican los importes y fechas de ejecución en la grilla (`HU-FIJ-250`) o exportan el reporte para análisis presupuestal externo (`HU-FIJ-251`).
* **Premisas de Estado:** Las órdenes listadas pertenecen a Planta Interna y se encuentran en estado de ejecución activa (As-Is ID `1`).
* 🚫 **Fuera de Alcance:** La auditoría analítica de fórmulas matemáticas de costos (atendida en `HU-FIJ-250`), la exportación a formatos Excel/CSV e impresión (atendida en `HU-FIJ-251`), y cualquier acción operativa de mutación o cambio de estado.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `tbl`, `lbl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboProyecto` | Selector Desplegable | No | Filtra las órdenes por proyecto corporativo macro. Dispara `onChange`. | Carga asíncrona de proyectos de Red Fija autorizados. | ✅ Entregado |
| `cboSubproyecto` | Selector con Autocompletado | No | Selector de subproyecto PIN con caja de búsqueda interna. Dispara `onChange`. | Carga lista de subproyectos de PIN. Dispone de caja de texto para autocompletar dinámicamente opciones (ej. `OBRAS 020 CAPEX C.T.`). | ✅ Entregado |
| `txtItemplan` | Cuadro de Texto | No | Campo de texto libre para localizar un Itemplan específico. Dispara `onInput` / `onBlur`. | Permite búsqueda exacta por código alfanumérico (ej. `26-6993469121`). | ✅ Entregado |
| `txtBuscadorRapido` | Cuadro de Texto | No | Filtrado reactivo en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300ms. | Placeholder "Buscar registros...". Filtra en caliente por cualquier columna mostrada. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Control del número de registros por página. Dispara `onChange`. | Configurado por defecto en "15 Registros". Opciones: 15, 30, 50, 100. | ✅ Entregado |
| `tblPtrsPendientesPin` | Grilla DataTable | Sí | Grilla principal de 11 columnas operativas de solo lectura. | Columnas: ITEMPLAN, PTR, SUBPROYECTO, NODO/NODO, ZONAL, EECC, FEC. EJEC., COSTO MAT, COSTO MO, TOTAL, ESTADO. | ✅ Entregado |
| `lblItemplanPlano` | Etiqueta de Texto | Sí | Código de Itemplan renderizado en texto plano. | **Sin hipervínculos.** Formato inmutable para preservar la naturaleza de solo lectura (`RN-FIJ-017`). | ✅ Entregado |
| `spnCargaPendientes` | Spinner de Progreso | No | Indicador de espera durante la consulta al microservicio. | Se muestra activo mientras se descargan las órdenes en ejecución. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Acceso reservado a los 5 perfiles autorizados con Permiso DB ID 65. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría preservan estampa de acceso sin alterar registros. | Auditoría Pasiva |
| `RN-FIJ-001` | Validación de Itemplan y Existencia Operativa | Las órdenes deben pertenecer a Itemplans válidos en el maestro de obras. | Integridad de Datos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Peticiones de trabajo asociadas a centrales y salas técnicas cerradas sin licencias municipales. | Dominio Operativo |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Todas las órdenes listadas pertenecen exclusivamente a Planta Interna (`idTipoPlanta = 2`). El selector legacy "TIPO PLANTA" queda deprecado y eliminado de la interfaz To-Be. | Optimización Arquitectural |
| `RN-FIJ-017` | Carácter Estrictamente Informativo | La bandeja opera como un tablero de solo lectura. Queda prohibida la inclusión de hipervínculos o botones de mutación. | Poka-Yoke de Interfaz |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Acceso:**
  * `MSG-FIJ-742`: `"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."` (Perfil sin atribuciones).
  * `MSG-FIJ-741`: `"Su sesión ha caducado, recargue la página nuevamente."` (Expiración del token JWT).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Sesión caducada).
* **Mensaje Informativo de Grilla:**
  * `MSG-FIJ-743`: `"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."` (Búsqueda sin coincidencias).
* **Mensaje de Éxito:**
  * `MSG-FIJ-746`: `"Consulta de órdenes de Planta Interna en ejecución completada con éxito."` (Recuperación conforme).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboProyecto`, `cboSubproyecto`, `txtItemplan` (Filtros de Cabecera):**
  * *Función Operativa:* Permitir al auditor delimitar las PTRs pendientes por proyecto macro, línea de subproyecto o código específico de obra.
  * *Evento / Acción Disparadora:* Evento `onChange` en combos y `onBlur` / `onEnter` en el campo de texto de Itemplan.
  * *Validación y Reglas Asociadas:* En `cboSubproyecto` se incluye buscador interno para autocompletar nombres largos de subproyectos (ej. `OBRAS 020 CAPEX C.T.`, `MICROONDAS CAPEX 2026`). Se omite el control legacy "TIPO PLANTA" al ser fijado internamente en `idTipoPlanta = 2`.
  * *Feedback Visual al Usuario:* Al modificar cualquier filtro, la grilla activa el spinner `spnCargaPendientes` y refresca los resultados de inmediato.

* **`txtBuscadorRapido` (Buscador Reactivo en Grilla):**
  * *Función Operativa:* Búsqueda interactiva en tiempo real sobre los datos cargados.
  * *Evento / Acción Disparadora:* Evento `onInput` con `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Coincidencia parcial insensible a mayúsculas/minúsculas en cualquier columna (Itemplan, PTR, Nodo, Zonal, EECC).
  * *Feedback Visual al Usuario:* Filtra instantáneamente las filas; si no hay coincidencias muestra el mensaje `MSG-FIJ-743`.

* **`tblPtrsPendientesPin` y `lblItemplanPlano` (Grilla Read-Only de 11 Columnas):**
  * *Función Operativa:* Desplegar la relación de órdenes en ejecución de solo lectura con paginación de 15 registros.
  * *Evento / Acción Disparadora:* Carga de vista y paginación.
  * *Validación y Reglas Asociadas:* La columna ITEMPLAN renderiza texto plano estricto (`lblItemplanPlano`), garantizando que el usuario no pueda navegar accidentalmente fuera de la auditoría.
  * *Feedback Visual al Usuario:* Filas alternadas en tonalidades neutras, sin cursor de enlace en las celdas y montos financieros alineados a la derecha.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con tarjeta de filtros `mat-card` optimizada a 3 controles, grilla reactiva `mat-table` con paginador `MatPaginator` fijo en 15 registros y barra utilitaria superior.
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` con observables enlazados a una Angular Signal `ptrsPendientesSignal`.
* **Flujo de Interacción:**
  1. El gestor TDP o contratista accede a `/bandPendientes`.
  2. El sistema valida el scope `fija:ptr_pendiente_pin:read` y carga las órdenes activas fijando `idTipoPlanta = 2`.
  3. El usuario aplica filtros (ej. Subproyecto: `OBRAS 020 CAPEX C.T.`).
  4. La grilla actualiza las 11 columnas con el código de Itemplan en texto plano y paginación de 15 registros por vista.
  5. El usuario procede a auditar los montos y fechas en la grilla (`HU-FIJ-250`) o a exportar la información (`HU-FIJ-251`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-249 @smoke @happy_path
Escenario: Consulta y filtrado de PTRs por Proyecto y Subproyecto autocompletable
  Dado que el usuario autenticado con scope "fija:ptr_pendiente_pin:read" accede a "/bandPendientes"
  Cuando selecciona el Proyecto "PIN" y autocompleta el Subproyecto "OBRAS 020 CAPEX C.T."
  Entonces el microservicio backend consulta las órdenes activas inyectando automáticamente idTipoPlanta = 2
  Y la interfaz no renderiza ningún selector para "TIPO PLANTA"
  Y despliega la tabla "tblPtrsPendientesPin" estructurada en 11 columnas con paginación de 15 registros por vista
  Y la columna ITEMPLAN presenta el código en texto plano sin enlaces clickeables.

@HU-FIJ-249 @negative @security
Escenario: Bloqueo de acceso por omisión de Permiso DB 65
  Dado que un usuario sin el permiso DB 65 ni scope "fija:ptr_pendiente_pin:read" intenta ingresar a "/bandPendientes"
  Cuando el sistema evalúa sus credenciales
  Entonces deniega el acceso con error HTTP 403 Forbidden
  Y presenta la notificación de seguridad "MSG-FIJ-742".

@HU-FIJ-249 @alternative @itemplan_search
Escenario: Búsqueda unívoca por código de Itemplan
  Dado que el gestor requiere consultar una orden específica
  Cuando ingresa el código "26-6993469121" en "txtItemplan" y pulsa enter
  Entonces el sistema consulta directamente dicha obra
  Y presenta la fila correspondiente con sus 11 columnas operativas de solo lectura.
```\n