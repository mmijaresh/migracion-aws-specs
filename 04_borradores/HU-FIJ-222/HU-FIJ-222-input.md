---
id: "HU-FIJ-222"
title: "Consulta y Filtrado de ItemPlan Madre Observados"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADREOBS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
legacy_reference:
  route: "/banIMadreObs"
  permission_db_id: 300
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_observacion.php::consultaTablaItemplanMadre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-222`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-222` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado de ItemPlan Madre Observados (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Bandeja de Observación de ItemPlan Madre (`/banIMadreObs`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) / Gestor de Integratel (TDP) (Perfiles oficiales `TERRITORIO_INGENIERIA_CONTRATAS` / `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar y filtrar el listado de expedientes de ItemPlan Madre que presentan observaciones técnicas por rechazo en validación, visualizando sus 14 columnas oficiales y accediendo al detalle de sus obras hijas mediante el ícono exclusivo de flecha circular, (✅ Entregado)
* **Valor / Beneficio (Para):** Identificar de forma oportuna las obras macro que requieren subsanación técnica y coordinar el levantamiento de observaciones sin permitir ediciones indebidas desde la vista consolidada. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Contrata adjudicada que consulta sus expedientes madre observados para subsanación.
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor de Integratel (TDP) responsable del seguimiento técnico.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Operaciones PEX / HFC para auditoría de interferencias.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte de despliegue nacional.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte TI y trazabilidad transversal.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:observacion_itemplan_madre:read` (asignado a los scopes `fija:eecc:operador`, `fija:op:gestor` y `fija:admin:soporte`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`. Si el usuario es EECC (`ID 127`), el backend filtra estrictamente por el claim `custom:eecc_id` del token JWT.
* **Comportamiento en Frontend (Angular 18+):** Acceso a la vista `/banIMadreObs` condicionado a la directiva estructural `*hasPermission="'fija:observacion_itemplan_madre:read'"`. Si el usuario carece del permiso, la ruta se redirige a la consola principal de navegación.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/obras-publicas/itemplan-madre/observados` protegido mediante `@PreAuthorize("hasAuthority('fija:observacion_itemplan_madre:read')")`. Si el token no cuenta con el scope, el servicio retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el marco de proyectos de Obras Públicas, cuando un expediente de obra hija es evaluado en la Bandeja de Validación (`/banIMadreVali`) y recibe un dictamen de `RECHAZAR` en Diseño, en Operación o en ambos frentes, el ItemPlan Madre es derivado automáticamente a esta bandeja para gestionar las correcciones requeridas (`RN-FIJ-015`).
* **Paso previo en la operación:** Dictamen formal de rechazo de al menos un Itemplan hijo en la Bandeja de Validación de ItemPlan Madre (`/banIMadreVali`, Permiso `299`).
* **Paso posterior en la operación:** El operador pulsa el ícono de retorno con flecha circular para abrir el modal de desglose de hijos (`HU-FIJ-223`).
* **Premisas de Estado:** Lista exclusivamente expedientes de ItemPlan Madre que tengan al menos una obra hija con registro de rechazo activo en validación técnica.
* 🚫 **Fuera de Alcance:** Edición de metadatos del ItemPlan Madre, registro de observaciones técnicas (cubierto en `HU-FIJ-224`) o gestión de cartas oficiales de alta. La tabla principal tiene expresamente prohibida la renderización de íconos de lápiz (`RN-FIJ-016`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `icn`, `bdg`, `pnl`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtItemplanMadre` | Cuadro de Texto | No | Captura código de ItemPlan Madre para búsqueda focalizada. Dispara `onKeyUp.enter` o clic en consultar. | Admite estructura canónica `M-AA-MM-XXX`. Si se ingresan caracteres no conformes, emite alerta `MSG-FIJ-651`. | ✅ Entregado |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta filtrada en backend. Evento `onClick`. | Habilitado permanentemente. Muestra spinner de carga reactivo durante la petición. | ✅ Entregado |
| `txtBuscar` | Cuadro de Texto | No | Filtro reactivo en cliente sobre la grilla cargada. Evento `onInput`. | Filtra en caliente sin llamadas a servidor sobre las 14 columnas de la tabla. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Control de tamaño de página. Evento `onChange`. | Fijo por defecto en `15 Filas` con opciones de 15, 25, 50 y 100 registros. | ✅ Entregado |
| `tblItemplanMadreObs` | Grilla DataTable | Sí | Despliega los expedientes observados en 14 columnas oficiales. | Paginación, ordenamiento por columnas (sorting) y renderizado condicional. | ✅ Entregado |
| `icnVerHijos` | Ícono de Acción en Fila | Sí | Despliega el modal de detalle de obras hijas. Evento `onClick`. | Ícono exclusivo de flecha circular en Columna 1. Abre modal `mdlItemplanHijosObs`. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Genera vista de impresión de la grilla. Evento `onClick`. | Abre diálogo nativo de impresión del navegador formateado para CSS print. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Expande la tabla a pantalla completa. Evento `onClick`. | Alterna clase CSS fullscreen reactiva sobre el contenedor de la grilla. | ✅ Entregado |
| `btnDescargar` | Botón Utilitario | No | Exporta la grilla visible a formato Excel/CSV. Evento `onClick`. | Genera archivo estructurado con las 14 columnas oficiales. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro y vigente en cada petición HTTP. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo | Permiso DB 300 (`ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE`). | Seguridad / Autorización |
| `RN-FIJ-015` | Condición de Ingreso por Derivación | Un ItemPlan Madre ingresa a la bandeja si al menos uno de sus hijos registra dictamen `RECHAZAR` en Diseño u Operación en `/banIMadreVali`. | Lógica de Negocio / Filtro |
| `RN-FIJ-016` | Navegación Exclusiva por Flecha Circular | La primera columna de la grilla muestra de forma exclusiva el ícono de retorno con flecha circular `Ver hijo de Itemplan Madre`. Queda prohibido renderizar lápiz en tabla principal. | Integridad UI / Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Validación de Búsqueda:**  
  * `MSG-FIJ-651`: `"Debe ingresar un código de ItemPlan Madre válido para consultar."`
* **Mensaje de Búsqueda Vacía:**  
  * `MSG-FIJ-653`: `"No se encontraron ItemPlan Madre con observaciones para los criterios seleccionados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`txtItemplanMadre` (Cuadro de Texto de Filtro):**
  * *Función Operativa:* Permite ingresar un código canónico de ItemPlan Madre (`M-AA-MM-XXX`) para acotar los resultados de la bandeja.
  * *Evento / Acción Disparadora:* Evento `onKeyUp.enter` o activación del botón `btnConsultar`.
  * *Validación y Reglas Asociadas:* Validación alfanumérica reactiva. Si el código ingresado no cumple con la nomenclatura canónica, se emite la advertencia `MSG-FIJ-651`.
  * *Feedback Visual al Usuario:* Resaltado del input y despliegue de mensaje de validación reactivo.

* **`btnConsultar` (Botón de Búsqueda):**
  * *Función Operativa:* Ejecuta la llamada asíncrona hacia el backend para cargar o refrescar la lista de expedientes observados.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Si el campo de texto está vacío, carga la totalidad de expedientes observados correspondientes a la asignación del usuario.
  * *Feedback Visual al Usuario:* Despliega indicador visual de carga (spinner reactivo) sobre la grilla durante la recuperación de datos.

* **`tblItemplanMadreObs` (Grilla Principal de 14 Columnas):**
  * *Función Operativa:* Presenta la información consolidada de cada obra macro observada:
    1. **Acciones:** Ícono exclusivo `icnVerHijos` (flecha circular).
    2. **ITEMPLAN MADRE:** Código canónico `M-AA-MM-XXX`.
    3. **ITEMPLAN HIJOS:** Conteo de obras hijas vinculadas.
    4. **NOMBRE:** Denominación descriptiva de la obra pública.
    5. **PROYECTO:** Fijado en `OBRAS PUBLICAS`.
    6. **SUB PROYECTO:** Subproyecto asignado (ej. `MTC`, `ATU`).
    7. **PRIORIDAD:** Badge destacado (`SI` / `NO`).
    8. **MONTO:** Presupuesto asignado formateado en moneda local (`S/`).
    9. **SOLICITUD:** Código de solicitud presupuestal vinculado.
    10. **ORDEN DE COMPRA:** Número formal de OC en SAP (si aplica).
    11. **EECC:** Empresa Colaboradora asignada.
    12. **ENCARGADO:** Supervisor o gestor TDP responsable.
    13. **NÚMERO DE CARTA:** Oficio de solicitud oficial.
    14. **FECHA DE RECEPCIÓN:** Fecha de recepción de la solicitud de obra (`DD/MM/YYYY`).
  * *Evento / Acción Disparadora:* Ordenamiento por cabecera de columna (`onSort`) y paginación reactiva.
  * *Validación y Reglas Asociadas:* Invariante `RN-FIJ-016`: prohíbe terminantemente la presencia de botones de edición o lápiz en la Columna 1.
  * *Feedback Visual al Usuario:* Filas alternadas con efecto hover y badge visual de criticidad en la columna de prioridad.

* **`icnVerHijos` (Ícono de Retorno con Flecha Circular):**
  * *Función Operativa:* Dispara la apertura del modal `#modalItemplanHijosObs` para auditar los tramos hijos y los frentes observados.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre la celda de acción de la fila correspondiente.
  * *Validación y Reglas Asociadas:* Transmite el identificador del ItemPlan Madre al componente modal hijo.
  * *Feedback Visual al Usuario:* Transición modal fluida con backdrop oscuro bloqueante.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con tarjeta de filtros superiores (`pnlFiltros`), barra de herramientas utilitarias alineada a la derecha y contenedor principal de grilla `mat-table` con paginador reactivo integrado `mat-paginator`.
* **Manejo de Estado Reactivo:** Uso de Angular Signals para el estado de carga (`loadingSignal`), signal de expedientes observados (`itemplansMadreObsSignal`) y reactividad en caliente para el buscador interno.
* **Flujo de Interacción:** El operador accede al módulo `/banIMadreObs`, visualiza inmediatamente los expedientes derivados por rechazo, filtra por código si requiere precisión y pulsa el ícono de flecha circular para auditar el detalle de los hijos.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-222 @smoke @happy_path
Escenario: Carga inicial y consulta exitosa de ItemPlan Madre observados
  Dado que el usuario autenticado posee el perfil "TERRITORIO_INGENIERIA_CONTRATAS" o "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y scope "fija:observacion_itemplan_madre:read"
  Cuando accede a la ruta de la bandeja "/banIMadreObs"
  Entonces el sistema despliega la grilla de datos con sus 14 columnas oficiales
  Y la primera columna "Acción" muestra exclusivamente el ícono de retorno con flecha circular
  Y ninguna fila de la grilla presenta ícono de lápiz de edición
  Y la grilla muestra la paginación predeterminada a 15 filas por página

@HU-FIJ-222 @happy_path @filter
Escenario: Filtrado puntual por código de ItemPlan Madre válido
  Dado que el usuario se encuentra en la bandeja "/banIMadreObs"
  Cuando ingresa el código canónico "M-26-10-016" en el campo "txtItemplanMadre" y presiona "btnConsultar"
  Entonces el sistema consulta en backend y renderiza únicamente las obras coincidentes con el código ingresado
  Y muestra la cantidad exacta de Itemplans hijos asociados y su estado operativo

@HU-FIJ-222 @negative @validation
Escenario: Advertencia por ingreso de formato no válido en código de ItemPlan Madre
  Dado que el usuario ingresa un texto no conforme como "MADRE-123" en "txtItemplanMadre"
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema detecta la inconsistencia de sintaxis
  Y despliega la notificación de advertencia "MSG-FIJ-651": "Debe ingresar un código de ItemPlan Madre válido para consultar."
  Y no ejecuta la consulta en la base de datos

@HU-FIJ-222 @negative @not_found
Escenario: Búsqueda sin registros observados coincidentes
  Dado que el usuario ingresa un código de ItemPlan Madre válido que no registra rechazos activos
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema retorna un listado vacío
  Y despliega el mensaje informativo "MSG-FIJ-653": "No se encontraron ItemPlan Madre con observaciones para los criterios seleccionados."

@HU-FIJ-222 @security @access_denied
Escenario: Bloqueo de acceso a usuario sin permisos de bandeja de observaciones
  Dado que un usuario sin el permiso RBAC 300 o sin el scope "fija:observacion_itemplan_madre:read" intenta acceder a "/banIMadreObs"
  Cuando invoca la ruta en el navegador
  Entonces el sistema deniega el acceso con error HTTP 403 Forbidden
  Y redirige al usuario a la página de inicio del sistema
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:observacion_itemplan_madre:read`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-651`, `MSG-FIJ-653`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `icn`, `bdg`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@not_found` y `@access_denied`.
