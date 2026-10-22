---
id: "HU-FIJ-233"
title: "Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADREVALI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-231"
  - "HU-FIJ-232"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
legacy_reference:
  route: "/generarSolicitudOcCertiEdi"
  permission_db_id: 299
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_validacion.php::generarSolicitudOcCertiEdi"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-233`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-233` (✅ Entregado)
* **Título de la Historia:** Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Orquestador de Cierre de Validación y Solicitudes de Orden de Compra (`/banIMadreVali`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Que al emitir el dictamen aprobatorio sobre el último frente técnico pendiente que completa el 100% de aprobación bipartita (check verde en Diseño y en Operación para la totalidad de hijos vinculados), el sistema ejecute de forma automática el cierre de validación técnica, retire el ItemPlan Madre de `/banIMadreVali`, promueva los hijos a estado `Validado`, y orqueste de manera dual y desatendida la creación de dos Solicitudes de Orden de Compra ante SAP ERP (`EDICION OC` en estado `PENDIENTE` y `CERTIFICACION OC` en estado `EN ESPERA ACTA`), desplegando el pop-up modal con check verde de éxito (`MSG-FIJ-688`), (✅ Entregado)
* **Valor / Beneficio (Para):** Concluir fehacientemente la fase de certificación técnica de ingeniería y gatillar sin demoras operativas ni errores manuales los requerimientos contractuales ante SAP ERP para la ejecución de la obra pública. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor titular responsable de la validación técnica integral.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Gestor zonal.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Jefe territorial con supervisión y aprobación ejecutiva.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Validador operativo.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de ingeniería.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte transversal.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico y auditoría transaccional.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las contratas colaboradoras no pueden interactuar con el cierre técnico ni con la emisión de solicitudes de compra internas (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validacion_itemplan_madre:evaluate`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** El componente modal de dictamen captura la respuesta transaccional del backend. Si el servicio detecta la conformidad plena (100% aprobado), el frontend dispara el modal de cierre exitoso `mdlExitoCierreValidacion` y retira la fila de la grilla principal.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `POST /api/v1/obras-publicas/validacion-itemplan-madre/evaluar` ejecuta una transacción ACID que evalúa la compuerta de cierre total, actualiza los estados en base de datos y publica eventos en Kafka para la orquestación de compras en SAP ERP.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La culminación de la validación técnica representa la compuerta final de diseño en megaproyectos de Obras Públicas. Cuando el 100% de los tramos hijos están aprobados en Diseño y Operación, la obra madre alcanza la madurez requerida para comprometer fondos de ejecución. El efecto orquestador (`RN-FIJ-019`) genera dos solicitudes de OC en paralelo: la Solicitud de `EDICION OC` (para ajustar los montos y partidas contractuales del diseño a la realidad del campo) y la Solicitud de `CERTIFICACION OC` (preparada en estado `EN ESPERA ACTA` para la liquidación futura).
* **Paso previo en la operación:** Emisión progresiva de dictámenes aprobatorios (`APROBAR`) en los modales de dictamen de Diseño y Operación de cada Itemplan hijo (`HU-FIJ-232`).
* **Paso posterior en la operación:** El ItemPlan Madre desaparece de `/banIMadreVali` (`RN-FIJ-018`); las dos solicitudes de OC generadas se canalizan automáticamente hacia las bandejas de compras y seguimiento de órdenes de compra.
* **Premisas de Estado:** El 100% de los Itemplan hijos asociados deben contar con dictamen favorable (`APROBAR` con check verde) tanto en `DISEÑO` como en `OPERACIÓN`. Si resta al menos un frente o hijo pendiente o con aspa roja, la obra macro no se cierra y permanece listada en `/banIMadreVali`.
* 🚫 **Fuera de Alcance:** La confirmación final de la Orden de Compra por parte de los robots RPA de SAP ERP, y la emisión del Acta de Certificación formal (atendida en el módulo de certificación con firmas digitales).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`mdl`, `lbl`, `btn`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlDictamen` | Diálogo Modal de Dictamen | Sí | Ventana modal donde se emite la aprobación del último frente pendiente. | Al presionar `btnAceptarDictamen`, el backend evalúa si se alcanzó el 100% de conformidad. | ✅ Entregado |
| `btnAceptarDictamen` | Botón Primario en Modal | Sí | Confirma el dictamen aprobatorio y gatilla la evaluación del cierre total. Evento `onClick`. | Envía la petición al backend. Si es el último dictamen favorable, dispara la orquestación dual. | ✅ Entregado |
| `mdlExitoCierreValidacion` | Diálogo Modal de Éxito | No | Pop-up interactivo con check verde que certifica el cierre técnico y la generación dual de OC. | Se despliega tras confirmación del 100% de aprobación (`RN-FIJ-018`, `MSG-FIJ-688`). | ✅ Entregado |
| `lblMensajeExitoCierre` | Etiqueta de Texto | No | Despliega el texto de confirmación oficial (`MSG-FIJ-688`). | Texto: *"Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"*. | ✅ Entregado |
| `btnOkCierre` | Botón Primario en Modal | Sí | Cierra el pop-up de éxito y consuma el retiro de la obra madre en la bandeja. Evento `onClick`. | Cierra todos los modales abiertos y refresca la grilla `/banIMadreVali` (la obra ya no se lista). | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`. Las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | El cierre registra de forma inmutable en bitácora el usuario validador, estampa de tiempo y los IDs de las solicitudes de OC generadas. | Auditoría / Trazabilidad |
| `RN-FIJ-018` | Condición de Cierre de Validación y Desaparición de Grilla | El ItemPlan Madre desaparece de `/banIMadreVali` únicamente cuando el 100% de sus Itemplan hijos cuentan con dictamen favorable (`APROBAR` con check verde) tanto en Diseño como en Operación. En ese instante, los hijos pasan a estado `Validado`. | Cierre Técnico / Estado |
| `RN-FIJ-019` | Disparo Automático Dual de Solicitudes OC ante SAP ERP | Al completarse la validación total del ItemPlan Madre, el sistema genera de forma atómica y obligatoria dos solicitudes de Órdenes de Compra: (1) `EDICION OC` en estado `PENDIENTE`, y (2) `CERTIFICACION OC` en estado `EN ESPERA ACTA`. | Automatización / Transaccional |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito de Cierre Total:**  
  * `MSG-FIJ-688`: `"Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"`  
    *(Disparador: Culminación exitosa del 100% de hijos y frentes aprobados; desplegado en pop-up modal con check verde).*
* **Mensaje de Éxito de Dictamen Individual:**  
  * `MSG-FIJ-684`: `"Se valido correctamente"`  
    *(Disparador: Confirmación del dictamen de cada frente cuando aún no se alcanza el 100% de la obra).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Orquestador de Cierre Total en Frontend:**
  * *Función Operativa:* Detectar en la respuesta del backend la bandera de conclusión total (`flgValidacionCompleta == true`) tras la persistencia del último dictamen aprobatorio.
  * *Acción y Efecto:* Al detectarse el cumplimiento del 100% bipartito:
    1. Cierra automáticamente el modal de dictamen `mdlDictamen` y el modal de desglose de hijos `mdlItemplanHijos`.
    2. Despliega el diálogo modal interactivo `mdlExitoCierreValidacion` con check verde y texto oficial `MSG-FIJ-688`.
    3. Al hacer clic en `btnOkCierre`, retira reactivamente el registro del ItemPlan Madre de la grilla `/banIMadreVali` (`RN-FIJ-018`).
  * *Feedback Visual al Usuario:* Pop-up modal de celebración con animación de check verde, confirmación de los códigos de solicitud generados y refresco fluido de la pantalla principal.

* **`mdlExitoCierreValidacion` (Pop-up Modal de Confirmación de Cierre y Disparo de OC):**
  * *Función Operativa:* Certificar al Gestor TDP que la obra macro ha concluido su ciclo evaluativo de ingeniería y que los requerimientos de compras ya fueron despachados a SAP ERP.
  * *Evento / Acción Disparadora:* Respuesta HTTP 200 OK con indicador de cierre total.
  * *Validación y Reglas Asociadas:* Muestra el texto oficial `MSG-FIJ-688`. Contiene el botón primario `btnOkCierre`.
  * *Feedback Visual al Usuario:* Diálogo modal centrado con backdrop bloqueante.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modal reactivo integrado que actúa como el escalón final de la suite de validación.
* **Manejo de Estado Reactivo:** Implementado mediante **Angular Signals**:
  * `cierreValidacionSignal`: Señal booleana que se activa cuando el microservicio confirma que todos los hijos pasaron a estado `Validado`.
  * `solicitudesOcGeneradasSignal`: Almacena las referencias de las solicitudes duales (`EDICION OC` y `CERTIFICACION OC`).
* **Flujo de Interacción:**
  1. El Gestor evalúa el último frente pendiente de la obra y pulsa `btnAceptarDictamen`.
  2. El microservicio constata que el 100% de los hijos cuentan con check verde en Diseño y Operación.
  3. El backend actualiza los hijos a `Validado`, inserta las dos solicitudes de OC en SAP ERP y retorna la confirmación.
  4. El frontend abre `mdlExitoCierreValidacion` con el mensaje `MSG-FIJ-688`.
  5. El usuario presiona `btnOkCierre`. Los modales se cierran y la obra madre desaparece de `/banIMadreVali`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-233 @smoke @happy_path @cierre_total
Escenario: Cierre técnico exitoso del ItemPlan Madre con generación dual de solicitudes OC ante SAP ERP
  Dado que todos los Itemplan hijos vinculados al ItemPlan Madre "M-26-10-016" cuentan con check verde en DISEÑO y en OPERACIÓN salvo el frente de Operación del último hijo
  Cuando el Gestor de Integratel emite el dictamen "APROBAR" con comentario válido sobre el último frente pendiente
  Y presiona el botón "btnAceptarDictamen"
  Entonces el microservicio backend valida atómicamente el cumplimiento del 100% de aprobación bipartita
  Y promueve el estado de diseño de todos los Itemplan hijos a "Validado"
  Y genera automáticamente para el ItemPlan Madre la Solicitud de EDICION OC en estado "PENDIENTE" ante SAP ERP
  Y genera automáticamente para el ItemPlan Madre la Solicitud de CERTIFICACION OC en estado "EN ESPERA ACTA" ante SAP ERP
  Y despliega el pop-up modal interactivo "mdlExitoCierreValidacion" con check verde mostrando el mensaje oficial "MSG-FIJ-688": "Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"
  Cuando el usuario presiona el botón "btnOkCierre"
  Entonces se cierran todos los modales y el ItemPlan Madre "M-26-10-016" desaparece automáticamente de la grilla principal "/banIMadreVali"

@HU-FIJ-233 @happy_path @aprobacion_parcial
Escenario: Aprobación parcial sin cierre cuando restan frentes pendientes
  Dado que un ItemPlan Madre posee 3 hijos y solo se aprueban los frentes del primer hijo
  Cuando el Gestor confirma el dictamen aprobatorio
  Entonces el sistema emite la notificación "MSG-FIJ-684": "Se valido correctamente"
  Y la columna evaluada muestra el check verde
  Y el ItemPlan Madre permanece listado y visible en la bandeja "/banIMadreVali" a la espera de la evaluación de los restantes frentes

@HU-FIJ-233 @security @forbidden
Escenario: Bloqueo de acceso y cierre a perfiles no autorizados
  Dado que un usuario sin el scope "fija:validacion_itemplan_madre:evaluate" intenta enviar una confirmación de evaluación
  Cuando el microservicio backend intercepta la solicitud
  Entonces deniega la operación con error HTTP 403 Forbidden y no altera los estados de validación ni genera solicitudes de OC
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:validacion_itemplan_madre:evaluate`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-684`, `MSG-FIJ-688`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`mdl`, `lbl`, `btn`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path @cierre_total`, `@aprobacion_parcial` y `@forbidden`.
