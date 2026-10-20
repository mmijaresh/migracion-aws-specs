---
id: "HU-FIJ-223"
title: "Inspección de Hijos y Habilitación Condicional de Edición"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADREOBS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-222"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-020"
legacy_reference:
  route: "/lstItemplanHijoObs"
  permission_db_id: 300
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_observacion.php::lstItemplanHijoObs"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-223`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-223` (✅ Entregado)
* **Título de la Historia:** Inspección de Hijos y Habilitación Condicional de Edición (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Modal de Desglose de Hijos Observados (`#modalItemplanHijos`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) / Gestor de Integratel (TDP) (Perfiles oficiales `TERRITORIO_INGENIERIA_CONTRATAS` / `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Desplegar el modal interactivo de obras hijas asociadas a un ItemPlan Madre observado para auditar sus 10 columnas oficiales, visualizar los costos acumulados por tramo y acceder a la edición técnica exclusivamente en las columnas que registraron rechazo (Diseño, Operación o ambas), así como consultar el desglose económico mediante el botón `$`, (✅ Entregado)
* **Valor / Beneficio (Para):** Focalizar la subsanación técnica únicamente en los frentes evaluados con no conformidad, impidiendo alteraciones en frentes conformes y asegurando la consistencia presupuestal del expediente macro. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Inspecciona observaciones técnicas de sus obras hijas asignadas para subsanación.
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor TDP que evalúa y detalle observaciones.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Consulta de frente operativo y planta externa.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo nacional.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Super-usuario y auditoría de tramas.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:observacion_itemplan_madre:read` (para inspección modal) y `fija:analisis_economico:read` (para acceso condicional al botón `$`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura del modal `mdlItemplanHijosObs` condicionada a la directiva `*hasPermission="'fija:observacion_itemplan_madre:read'"`. Habilitación del botón `btnAnalisisEconomico` (`$`) evaluada con `*hasPermission="'fija:analisis_economico:read'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/obras-publicas/itemplan-madre/{idMadre}/hijos-observados` protegido mediante `@PreAuthorize("hasAuthority('fija:observacion_itemplan_madre:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una obra macro de Obra Pública se desglosa en tramos físicos o sectores ejecutados por Itemplans hijos. Cuando uno o más hijos sufren rechazo durante la validación técnica en `/banIMadreVali`, el operador ingresa al modal para identificar qué frente específico falló (Diseño, Operación o ambos) antes de formalizar el sustento o ejecutar la subsanación (`RN-FIJ-017`).
* **Paso previo en la operación:** El operador pulsa el ícono de retorno con flecha circular (`icnVerHijos`) en la grilla principal de `HU-FIJ-222`.
* **Paso posterior en la operación:** El operador hace clic sobre el lápiz habilitado de Diseño u Operación para redactar o consultar la observación obligatoria en `HU-FIJ-224`.
* **Premisas de Estado:** Los Itemplans hijos desplegados en este modal presentan su estado operativo fijado e inmutable en **`Diseño Ejecutado`**.
* 🚫 **Fuera de Alcance:** Redacción o guardado del comentario de observación (cubierto en `HU-FIJ-224`). Habilitación de lápices sobre columnas que no registraron rechazo formal en validación.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `tbl`, `mdl`, `icn`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlItemplanHijosObs` | Diálogo Modal Emergente | Sí | Contenedor principal del desglose de obras hijas. | Apertura modal centrada con backdrop oscuro bloqueante y botón de cierre en cabecera. | ✅ Entregado |
| `lblTituloModal` | Etiqueta de Texto | Sí | Muestra el título y código del ItemPlan Madre inspeccionado. | Texto solo lectura: `Detalle Itemplan Hijos de: [CÓDIGO MADRE]`. | ✅ Entregado |
| `tblHijosObs` | Grilla DataTable Modal | Sí | Despliega las obras hijas en 10 columnas oficiales con totales al pie. | Carga asíncrona reactiva con scroll vertical y formateo numérico monetario. | ✅ Entregado |
| `lblItemplanHijo` | Etiqueta en Celda | Sí | Código canónico del Itemplan hijo (`AA-XXXXXXXXXX`). | Texto monoespaciado en Columna 4. | ✅ Entregado |
| `bdgEstadoHijo` | Badge en Celda | Sí | Estado operativo del hijo. | Fijado e inmutable en `Diseño Ejecutado`. Color representativo de estado técnico. | ✅ Estado Entregado |
| `icnEditarDiseno` | Ícono Interactivo en Celda | Condicional | Abre modal de observación de Diseño (`HU-FIJ-224`). Evento `onClick`. | **Regla RN-FIJ-017:** Visible **ÚNICAMENTE** si el frente Diseño fue evaluado como `RECHAZAR` en `/banIMadreVali`. Si no fue rechazado, la celda queda en modo lectura sin lápiz. | ✅ Entregado |
| `icnEditarOperacion` | Ícono Interactivo en Celda | Condicional | Abre modal de observación de Operación (`HU-FIJ-224`). Evento `onClick`. | **Regla RN-FIJ-017:** Visible **ÚNICAMENTE** si el frente Operación fue evaluado como `RECHAZAR` en `/banIMadreVali`. Si no fue rechazado, la celda queda en modo lectura sin lápiz. | ✅ Entregado |
| `lblCostoMo` | Etiqueta Numérica | Sí | Monto acumulado de Mano de Obra para el tramo. | Formato monetario `S/ #,##0.00`. | ✅ Entregado |
| `lblCostoMat` | Etiqueta Numérica | Sí | Monto acumulado de Materiales para el tramo. | Formato monetario `S/ #,##0.00`. | ✅ Entregado |
| `lblCostoTotal` | Etiqueta Numérica | Sí | Sumatoria de MO + Materiales por fila. | Formato monetario `S/ #,##0.00`. | ✅ Entregado |
| `btnAnalisisEconomico` | Botón Ícono en Celda | Sí | Redirige al Análisis Económico de la obra hija (`$`). Evento `onClick`. | **Regla RN-FIJ-020:** Evalúa permiso *"Analisis Economico"*. Si lo tiene, redirige a `/getAnalisisEconomico?itemplan=[codigo]`; si no, deniega acceso. | ✅ Entregado |
| `lblTotalMo` | Etiqueta en Pie de Tabla | Sí | Totalizador consolidado de Mano de Obra de todos los hijos. | Sumatoria matemática reactiva de la columna `COSTO MANO DE OBRA`. | ✅ Entregado |
| `lblTotalMat` | Etiqueta en Pie de Tabla | Sí | Totalizador consolidado de Materiales de todos los hijos. | Sumatoria matemática reactiva de la columna `COSTO MATERIAL`. | ✅ Entregado |
| `lblGranTotal` | Etiqueta en Pie de Tabla | Sí | Totalizador consolidado general de todos los hijos. | Sumatoria matemática reactiva de la columna `TOTAL`. | ✅ Entregado |
| `btnCerrarModal` | Botón Secundario | Sí | Cierra el modal de hijos. Evento `onClick`. | Descarta el modal y retorna el foco a la grilla principal de `HU-FIJ-222`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Exclusivo para usuarios autenticados con perfil autorizado (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro y vigente en la llamada de carga de obras hijas. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo | Permiso DB 300 para visualización modal. | Seguridad / Autorización |
| `RN-FIJ-017` | Habilitación Condicional de Lápiz | El lápiz de edición se renderiza exclusivamente en las columnas con rechazo activo en validación: (1) Solo rechazo en Diseño: lápiz únicamente en `DISEÑO`. (2) Solo rechazo en Operación: lápiz únicamente en `OPERACIÓN`. (3) Rechazo en ambos: lápiz en ambas columnas de forma independiente. (4) Frente conforme: sin lápiz (modo lectura). | Integridad Operativa / Bloqueante UI |
| `RN-FIJ-020` | Acceso Restringido a Análisis Económico | El botón `$` exige la posesión del permiso *"Analisis Economico"* (scope `fija:analisis_economico:read`). Sin este permiso, el acceso queda revocado. | Seguridad / ABAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Error de Consulta:**  
  * `MSG-FIJ-681`: `"Hubo problemas al mostrar datos solicitados"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlItemplanHijosObs` (Modal de Desglose de Obras Hijas):**
  * *Función Operativa:* Presenta de forma transparente el desglose técnico y financiero de todas las obras hijas vinculadas a la madre observada.
  * *Evento / Acción Disparadora:* Apertura gatillada desde el evento `onClick` de `icnVerHijos` en `HU-FIJ-222`.
  * *Validación y Reglas Asociadas:* Carga dinámica mediante petición `GET /api/v1/obras-publicas/itemplan-madre/{idMadre}/hijos-observados`. Si la llamada falla, despliega `MSG-FIJ-681`.
  * *Feedback Visual al Usuario:* Diálogo modal emergente con encabezado claro, tabla responsiva con barra de desplazamiento vertical y pie con totales consolidados.

* **`icnEditarDiseno` (Ícono de Lápiz en Columna Diseño):**
  * *Función Operativa:* Habilita el acceso al formulario de sustento técnico para el frente de Diseño.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Invariante `RN-FIJ-017`: Si el Itemplan hijo no registra rechazo en el frente de Diseño, el control no se renderiza en el DOM, mostrando únicamente el texto descriptivo del frente.
  * *Feedback Visual al Usuario:* Ícono interactivo con tooltip informativo: *"Registrar observación de diseño"*.

* **`icnEditarOperacion` (Ícono de Lápiz en Columna Operación):**
  * *Función Operativa:* Habilita el acceso al formulario de sustento técnico para el frente de Operación.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Invariante `RN-FIJ-017`: Si el Itemplan hijo no registra rechazo en el frente de Operación, el control se oculta del DOM, manteniéndose en modo solo lectura.
  * *Feedback Visual al Usuario:* Ícono interactivo con tooltip informativo: *"Registrar observación de operación"*.

* **`btnAnalisisEconomico` (Botón de Acción Económica `$ `):**
  * *Función Operativa:* Permite inspeccionar el desglose económico y la asignación de partidas de la obra hija en una vista especializada.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Invariante `RN-FIJ-020`: Evalúa en cliente y servidor la presencia del scope `fija:analisis_economico:read`. Si está autorizado, abre la ruta `/getAnalisisEconomico?itemplan=[codigo]`; en caso contrario, muestra toast de advertencia.
  * *Feedback Visual al Usuario:* Botón con ícono de moneda destacado.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Componente `MatDialog` con `mat-dialog-title`, `mat-dialog-content` conteniendo la tabla responsiva de 10 columnas y `mat-dialog-actions` con botón de cierre.
* **Manejo de Estado Reactivo:** Señales de Angular (`hijosSignal`, `totalesSignal`) alimentadas al recibir la respuesta DTO del backend. Evaluación de visibilidad de lápices mediante pipes o getters reactivos en el template (`canEditDiseno(hijo)`, `canEditOperacion(hijo)`).
* **Flujo de Interacción:** El operador visualiza la lista de tramos, comprueba qué columna exhibe el lápiz de edición según el frente rechazado y pulsa el lápiz correspondiente para abrir el modal de sustento de `HU-FIJ-224`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-223 @smoke @happy_path
Escenario: Apertura exitosa del modal de hijos con habilitación condicional de lápices
  Dado que el usuario pulsa el ícono de flecha circular de una obra observada
  Cuando el modal "mdlItemplanHijosObs" se despliega en pantalla
  Entonces el sistema renderiza la grilla de 10 columnas con todas las obras hijas vinculadas
  Y muestra el estado inmutable "Diseño Ejecutado" para cada registro
  Y muestra la fila de totales al pie de tabla consolidando MO, Materiales y Total

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación de lápiz exclusiva para frente de Diseño rechazado
  Dado que una obra hija registró dictamen "RECHAZAR" únicamente en el frente de Diseño
  Cuando el usuario visualiza la fila de dicho hijo en el modal
  Entonces la columna "DISEÑO" muestra el ícono de lápiz "icnEditarDiseno"
  Y la columna "OPERACIÓN" permanece en modo lectura sin ícono de lápiz

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación de lápiz exclusiva para frente de Operación rechazado
  Dado que una obra hija registró dictamen "RECHAZAR" únicamente en el frente de Operación
  Cuando el usuario visualiza la fila de dicho hijo en el modal
  Entonces la columna "OPERACIÓN" muestra el ícono de lápiz "icnEditarOperacion"
  Y la columna "DISEÑO" permanece en modo lectura sin ícono de lápiz

@HU-FIJ-223 @happy_path @conditional_ui
Escenario: Habilitación independiente de ambos lápices por rechazo integral
  Dado que una obra hija fue rechazada tanto en Diseño como en Operación
  Cuando el usuario visualiza la fila en el modal
  Entonces la columna "DISEÑO" muestra su lápiz independiente "icnEditarDiseno"
  Y la columna "OPERACIÓN" muestra su lápiz independiente "icnEditarOperacion"

@HU-FIJ-223 @security @analisis_economico
Escenario: Acceso al Análisis Económico condicionado a permisos ABAC
  Dado que el usuario pulsa el botón "$" en la fila de un Itemplan hijo
  Cuando el sistema valida que el usuario posee el scope "fija:analisis_economico:read"
  Entonces redirige a la vista "/getAnalisisEconomico?itemplan=[codigo]" en una nueva pestaña
  Y permite auditar el desglose de partidas de obra

@HU-FIJ-223 @negative @error_service
Escenario: Error en el servicio de consulta de obras hijas
  Dado que ocurre una interrupción de conectividad con la base de datos durante la apertura del modal
  Cuando el sistema intenta cargar el detalle de hijos
  Entonces muestra la alerta de error "MSG-FIJ-681": "Hubo problemas al mostrar datos solicitados"
  Y mantiene el modal en estado controlado permitiendo reintentar
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Cero tags HTML (`<br>`, `<div>`, `<span>`) y cero bloques de fórmulas LaTeX `$$`.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC (`fija:observacion_itemplan_madre:read`, `fija:analisis_economico:read`).
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-681`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `tbl`, `mdl`, `icn`, `bdg`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@conditional_ui`, `@security` y `@error_service`.
