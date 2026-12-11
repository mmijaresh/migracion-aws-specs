---
id: "HU-FIJ-231"
title: "Carga Automática y Consulta de ItemPlan Madre para Validación Técnica"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADREVALI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-020"
legacy_reference:
  route: "/banIMadreVali"
  permission_db_id: 299
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_validacion.php::getTbItemsMadre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-231`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-231` (✅ Entregado)
* **Título de la Historia:** Carga Automática y Consulta de ItemPlan Madre para Validación Técnica (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Bandeja de Validación de ItemPlan Madre (`/banIMadreVali`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de validación técnica `/banIMadreVali` para visualizar automáticamente todos los ItemPlan Madre que se encuentran en fase de diseño con hijos en estado "Diseño Ejecutado", disponiendo de filtro puntual por código maestro (`M-AA-MM-XXX`), paginación a 15 filas, controles utilitarios y acceso al modal de evaluación mediante el ícono de organigrama `Ver ItemPlan Hijos`, (✅ Entregado)
* **Valor / Beneficio (Para):** Identificar de forma inmediata y proactiva las obras públicas macro que requieren dictamen técnico de viabilidad constructiva e ingeniería, agilizando el flujo de trabajo previo al compromiso de órdenes de compra. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Validador titular exclusivo responsable del 100% de la operativa en su jurisdicción.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Validador zonal con filtro territorial.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Supervisión ejecutiva y dirimencia técnica sin restricción territorial.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Validador especializado en frentes operativos y planta externa.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de segundo nivel de ingeniería.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte transversal y regularización de expedientes.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico y auditoría transaccional.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** La Empresa Colaboradora evaluada carece de acceso a la bandeja de validación técnica (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validacion_itemplan_madre:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`. Para gestores zonales (`ID 130`, `ID 145`), se evalúa `custom:jefatura`.
* **Comportamiento en Frontend (Angular 18+):** Acceso a la ruta `/banIMadreVali` gobernado por la directiva estructural `*hasPermission="'fija:validacion_itemplan_madre:read'"`. Si el usuario carece del permiso, es redirigido a la vista inicial.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/obras-publicas/validacion-itemplan-madre` resguardado mediante anotación `@PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:read')")`. Si no cuenta con el scope, retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Toda obra macro de Obras Públicas requiere validar rigurosamente la calidad de ingeniería y la factibilidad operativa de sus tramos constructivos. La bandeja `/banIMadreVali` actúa como la consola central de dictamen, listando automáticamente las obras macro cuyos expedientes hijos han completado el diseño de campo (`RN-FIJ-015`).
* **Paso previo en la operación:** Registro del Itemplan Madre (`HU-FIJ-226`), generación de sus tramos hijos y conclusión del diseño físico que coloca a los hijos en estado "Diseño Ejecutado".
* **Paso posterior en la operación:** El Gestor presiona el ícono de organigrama `Ver ItemPlan Hijos` en la primera columna para abrir el modal de evaluación técnica (`HU-FIJ-232`).
* **Premisas de Estado:** La bandeja realiza una carga automática inicial al ingresar, mostrando exclusivamente ItemPlan Madre en fase de diseño con hijos en estado "Diseño Ejecutado".
* 🚫 **Fuera de Alcance:** La emisión de dictámenes de aprobación o rechazo (cubierto en `HU-FIJ-232`), el cierre de validación y generación de órdenes de compra (cubierto en `HU-FIJ-233`), y la gestión de observaciones por parte de contratas en `banIMadreObs`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`txt`, `btn`, `tbl`, `icn`, `bdg`, `cbo`, `pnl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtItemplanMadre` | Cuadro de Texto | No | Captura código de Itemplan Madre para búsqueda focalizada (`M-AA-MM-XXX`). Evento `onKeyUp.enter` o clic en `btnConsultar`. | Entrada alfanumérica opcional. Si se ingresa valor no conforme, se resalta preventivamente. | ✅ Entregado |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta filtrada en servidor. Evento `onClick`. | Habilitado permanentemente. Muestra spinner reactivo `spnCarga` durante la petición HTTP. | ✅ Entregado |
| `txtBuscar` | Cuadro de Texto | No | Filtrado reactivo en caliente sobre las 14 columnas de la grilla visible en cliente. Evento `onInput`. | Filtra instantáneamente en memoria del cliente sin peticiones adicionales a la red. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Control del tamaño de página. Evento `onChange`. | Fijo por defecto en `15 Filas` con opciones configuradas de 15, 25, 50 y 100 registros. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Genera vista optimizada para impresión física o PDF. Evento `onClick`. | Dispara diálogo nativo de impresión del navegador formateado para CSS print. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización de la grilla en pantalla completa. Evento `onClick`. | Alterna modo fullscreen reactivo sobre el contenedor `pnlGrillaValidacion`. | ✅ Entregado |
| `btnDescargar` | Botón Utilitario | No | Exporta los registros cargados a formato Excel/CSV. Evento `onClick`. | Genera archivo estructurado con las 14 columnas del listado visible. | ✅ Entregado |
| `tblItemplanMadreVali` | Grilla DataTable | Sí | Renderiza los registros macro pendientes de validación en 14 columnas oficiales. | Carga automática inicial. Grilla reactiva con ordenamiento (`onSort`), alternancia visual y badges. | ✅ Entregado |
| `icnVerHijos` | Ícono de Acción en Fila | Sí | Despliega el modal de inspección y dictamen de obras hijas (`#modalItemplanHijos`). Evento `onClick`. | Ubicado en la Columna 1 ("Acciones"). Abre el modal especializado de evaluación (delegado a `HU-FIJ-232`). | ✅ Entregado |
| `bdgPrioridad` | Badge de Estado | Sí | Indicador visual de criticidad o prioridad institucional. | Muestra condicionalmente `SI` o `NO` con color semántico. | ✅ Entregado |
| `spnCarga` | Spinner de Progreso | No | Indicador visual de comunicación asíncrona con el backend. | Activo durante la carga inicial y peticiones de filtrado en servidor. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`. Las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Toda consulta y acceso al módulo registra en bitácora inmutable el usuario, IP y marca temporal. | Auditoría / Trazabilidad |
| `RN-FIJ-015` | Condición de Ingreso Automática a la Bandeja | La bandeja lista automáticamente los ItemPlan Madre en fase de diseño cuyos hijos se encuentran en estado "Diseño Ejecutado". | Lógica de Negocio / Filtro |
| `RN-FIJ-016` | Persistencia en Bandeja ante Rechazos | Un ItemPlan Madre no desaparece de `/banIMadreVali` ante un dictamen de rechazo parcial; permanece listado para reevaluación tras subsanación. | Integridad Operativa |
| `RN-FIJ-020` | Parámetros Fijos y Nomenclatura Canónica | La columna `PROYECTO` muestra inmutablemente `OBRAS PUBLICAS` y el código maestro sigue el patrón `M-AA-MM-XXX`. | Formato de Datos |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Error de Consulta:**  
  * `MSG-FIJ-681`: `"Hubo problemas al mostrar datos solicitados"`  
    *(Disparador: Fallo en la comunicación o consulta asíncrona hacia el microservicio backend).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`tblItemplanMadreVali` (Grilla DataTable Principal de 14 Columnas):**
  * *Función Operativa:* Presentar el universo de expedientes macro que requieren evaluación técnica de diseño y operatividad en sus 14 columnas oficiales:
    1. **Acciones:** Ícono de organigrama `icnVerHijos` (`Ver ItemPlan Hijos`).
    2. **`ITEMPLAN MADRE`:** Código maestro bajo formato canónico (`M-AA-MM-XXX`).
    3. **`ITEMPLAN HIJOS`:** Conteo total de obras hijas vinculadas.
    4. **`NOMBRE`:** Denominación descriptiva de la obra pública.
    5. **`PROYECTO`:** Inmutablemente `OBRAS PUBLICAS` (`RN-FIJ-020`).
    6. **`SUB PROYECTO`:** Subproyecto asignado (ej: `MUNICIPALIDADES`, `INTERFERENCIAS`).
    7. **`PRIORIDAD`:** Badge `bdgPrioridad` con valores `SI` o `NO`.
    8. **`MONTO`:** Presupuesto referencial formateado con moneda local (`S/`).
    9. **`SOLICITUD`:** Código de solicitud presupuestal vinculado.
    10. **`ORDEN DE COMPRA`:** Número de OC registrada en SAP ERP (si aplica).
    11. **`EECC`:** Empresa Colaboradora responsable asignada.
    12. **`ENCARGADO`:** Supervisor o Gestor TDP responsable.
    13. **`NÚMERO DE CARTA`:** Oficio o carta formal de solicitud de la entidad pública.
    14. **`FECHA DE RECEPCIÓN`:** Fecha formal de ingreso de la obra (`DD/MM/YYYY`).
  * *Evento / Acción Disparadora:* Ordenamiento por cabecera de columna (`onSort`), cambio de página (`onPageChange`) y filtrado en caliente (`onInput`).
  * *Comportamiento Inicial:* Carga automática inmediata de registros al renderizarse el componente (`RN-FIJ-015`).
  * *Feedback Visual al Usuario:* Filas alternadas, efecto hover y badges visuales según prioridad.

* **`icnVerHijos` (Ícono de Organigrama en Fila):**
  * *Función Operativa:* Disparar la apertura de la ventana modal `#modalItemplanHijos` cargando el desglose de obras hijas asociadas para su evaluación por frentes (`HU-FIJ-232`).
  * *Evento / Acción Disparadora:* Evento `onClick` sobre la celda de la Columna 1.
  * *Validación y Reglas Asociadas:* Transmite el identificador del Itemplan Madre al componente modal hijo y solicita la apertura con backdrop oscuro bloqueante.
  * *Feedback Visual al Usuario:* Animación suave de apertura modal y spinner de carga mientras se recupera el listado de hijos.

* **`txtItemplanMadre` y `btnConsultar` (Filtro por Código de Obra Madre):**
  * *Función Operativa:* Permitir al Gestor acotar la vista cuando conoce el código exacto de la obra macro.
  * *Evento / Acción Disparadora:* Evento `onKeyUp.enter` o clic en `btnConsultar`.
  * *Validación y Reglas Asociadas:* Si el input está vacío, recarga la totalidad de registros pendientes. Si contiene valor, consulta por coincidencia exacta.
  * *Feedback Visual al Usuario:* Botón con estado loading y refresco de la grilla de datos.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con título del módulo, barra superior con filtro por código de Itemplan Madre y botón de consulta (`pnlFiltroCabecera`), barra de herramientas utilitarias con buscador en cliente a la derecha, y tabla principal `mat-table` con paginador reactivo `mat-paginator`.
* **Manejo de Estado Reactivo:** Implementado mediante **Angular Signals**:
  * `itemsMadreValiSignal`: Almacena la colección de expedientes recuperados automáticamente al iniciar.
  * `loadingValiSignal`: Controla la visualización del spinner `spnCarga` sobre la tabla.
  * `filtroCodigoSignal`: Maneja reactivamente el código ingresado en el buscador.
* **Flujo de Interacción:**
  1. El Gestor accede a `/banIMadreVali`. El componente ejecuta automáticamente la consulta inicial (`autoLoad`).
  2. La grilla muestra de inmediato los expedientes en evaluación con sus 14 columnas oficiales.
  3. El Gestor puede acotar la búsqueda mediante `txtItemplanMadre` o filtrar en cliente con `txtBuscar`.
  4. En la Columna 1, pulsa `icnVerHijos` sobre la fila elegida para abrir el modal de evaluación bipartita (`HU-FIJ-232`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-231 @smoke @happy_path @auto_load
Escenario: Carga inicial automática de expedientes pendientes de validación técnica
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 299 y scope "fija:validacion_itemplan_madre:read"
  Cuando accede a la ruta de la bandeja "/banIMadreVali"
  Entonces el sistema ejecuta la consulta automática inicial sin requerir interacción previa del usuario
  Y renderiza la grilla de datos mostrando los ItemPlan Madre en fase de diseño con hijos en estado "Diseño Ejecutado"
  Y la tabla despliega sus 14 columnas oficiales: Acciones, ITEMPLAN MADRE, ITEMPLAN HIJOS, NOMBRE, PROYECTO, SUB PROYECTO, PRIORIDAD, MONTO, SOLICITUD, ORDEN DE COMPRA, EECC, ENCARGADO, NÚMERO DE CARTA y FECHA DE RECEPCIÓN
  Y la primera columna muestra el ícono interactivo de organigrama "Ver ItemPlan Hijos"
  Y el paginador fija la visualización en 15 registros por página

@HU-FIJ-231 @happy_path @filter
Escenario: Filtrado puntual por código canónico de ItemPlan Madre
  Dado que el Gestor se encuentra en la bandeja "/banIMadreVali"
  Cuando ingresa el código "M-26-10-016" en el campo "txtItemplanMadre" y presiona el botón "btnConsultar"
  Entonces el microservicio backend retorna exclusivamente el expediente coincidente
  Y la grilla actualiza sus filas mostrando únicamente la obra "M-26-10-016" con su conteo de hijos y metadatos asociados

@HU-FIJ-231 @happy_path @open_modal_hijos
Escenario: Apertura del modal de hijos mediante ícono de organigrama
  Dado que el Gestor visualiza un expediente en la grilla principal
  Cuando presiona el ícono de organigrama "icnVerHijos" en la columna Acciones
  Entonces el sistema captura el código de la obra madre
  Y abre el diálogo modal "mdlItemplanHijos" ("ITEMPLAN HIJOS DEL ITEMPLAN MADRE") para iniciar la evaluación técnica

@HU-FIJ-231 @negative @error_consulta
Escenario: Manejo de error ante fallo de comunicación con el backend
  Dado que ocurre una indisponibilidad temporal en el microservicio backend al consultar la bandeja
  Cuando el componente intenta cargar la grilla
  Entonces el sistema captura la excepción
  Y despliega la alerta de error oficial "MSG-FIJ-681": "Hubo problemas al mostrar datos solicitados"

@HU-FIJ-231 @security @forbidden
Escenario: Bloqueo de acceso por segregación de funciones a Empresa Colaboradora (EECC)
  Dado que un usuario autenticado con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/banIMadreVali"
  Cuando el interceptor de seguridad evalúa los permisos del token JWT
  Entonces deniega el acceso aplicando la política SoD y RN-FIJ-001
  Y retorna el error HTTP 403 Forbidden impidiendo la visualización de la bandeja evaluadora
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:validacion_itemplan_madre:read`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-681`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `btn`, `tbl`, `icn`, `bdg`, `cbo`, `pnl`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path @auto_load`, `@filter`, `@open_modal_hijos`, `@error_consulta` y `@forbidden`.
