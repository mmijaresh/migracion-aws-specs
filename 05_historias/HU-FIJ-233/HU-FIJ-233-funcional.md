---
id: HU-FIJ-233
title: "Especificación Funcional: Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-233 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-233`  
> **Título:** Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREVALI` ([bandeja_validacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** `HU-FIJ-231` (Carga Automática y Consulta de ItemPlan Madre) y `HU-FIJ-232` (Evaluación Técnica Bipartita por Frentes)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Que al emitir el dictamen aprobatorio sobre el último frente técnico pendiente que completa el 100% de aprobación bipartita (check verde en Diseño y en Operación para la totalidad de hijos vinculados), el sistema ejecute de forma automática el cierre de validación técnica, retire el ItemPlan Madre de `/banIMadreVali`, promueva los hijos a estado `Validado`, y orqueste de manera dual y desatendida la creación de dos Solicitudes de Orden de Compra ante SAP ERP (`EDICION OC` en estado `PENDIENTE` y `CERTIFICACION OC` en estado `EN ESPERA ACTA`), desplegando el pop-up modal con check verde de éxito (`MSG-FIJ-688`),
* **Para:** Concluir fehacientemente la fase de certificación técnica de ingeniería y gatillar sin demoras operativas ni errores manuales los requerimientos contractuales ante SAP ERP para la ejecución de la obra pública.

---

## 2. Contexto Operativo y Alcance de Negocio

El cierre de validación técnica constituye la compuerta final y decisoria del ciclo de diseño en los proyectos de Obras Públicas. Cuando un ItemPlan Madre cuenta con la totalidad de sus obras hijas evaluadas y con dictamen favorable en ambos frentes técnicos (**Diseño** y **Operación**), se certifica que la obra no presenta objeciones técnicas, ni interferencias viales, ni inconsistencias presupuestales en sus partidas de materiales o mano de obra.

Al confirmarse la aprobación del último frente pendiente que completa el 100% de conformidad bipartita:
1. **Promoción de Estado de Hijos:** El diseño de todos los Itemplans hijos transiciona formalmente al estado `Validado` (`RN-FIJ-018`).
2. **Cierre y Retiro de Bandeja:** La obra madre concluye su etapa de evaluación y **desaparece automáticamente de la bandeja principal** `/banIMadreVali` (`RN-FIJ-018`).
3. **Disparo Automático Dual de Solicitudes OC:** El sistema genera de forma atómica y desatendida dos solicitudes de Órdenes de Compra vinculadas ante SAP ERP (`RN-FIJ-019`):
   * **Solicitud de `EDICION OC`** en estado `PENDIENTE` (para la actualización contractual de los montos y partidas definitivas de diseño).
   * **Solicitud de `CERTIFICACION OC`** en estado `EN ESPERA ACTA` (quedando encolada para el hito futuro de certificación de obra física).
4. **Confirmación Visual al Gestor:** El sistema despliega un pop-up modal interactivo con check verde y el mensaje oficial `MSG-FIJ-688`.

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Detección automática en servidor del cumplimiento del 100% de aprobación bipartita (check verde en Diseño y Operación en todos los hijos vinculados).
  * Promoción masiva y atómica de todos los tramos hijos al estado `Validado`.
  * Cierre del ciclo de evaluación técnica de la obra macro.
  * Generación automática dual de Solicitudes de Orden de Compra ante SAP ERP:
    * Solicitud de Edición de OC en estado `PENDIENTE`.
    * Solicitud de Certificación de OC en estado `EN ESPERA ACTA`.
  * Despliegue del diálogo modal interactivo `mdlExitoCierreValidacion` con check verde y mensaje oficial `MSG-FIJ-688`.
  * Retiro inmediato y reactivo del registro de la obra madre en la bandeja `/banIMadreVali` al confirmar el pop-up.
  * Registro inmutable de la marca temporal y usuario en la bitácora de auditoría.
  * Restricción total a perfiles de empresas contratistas (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * La aprobación contable o emisión formal del pedido de compra en los servidores centrales de SAP ERP por los robots RPA.
  * La suscripción y firma digital del Acta de Certificación de Obra Terminada.
  * La gestión de compras de materiales secundarios para tramos no validados.

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`mdl`, `lbl`, `btn`, `spn`).

### 3.1 Matriz de Componentes y Controles UI

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlDictamen` | Diálogo Modal de Dictamen | Sí | Ventana modal donde se emite la aprobación del último frente pendiente (`HU-FIJ-232`). | Al presionar `btnAceptarDictamen`, el backend evalúa si se alcanzó el 100% de conformidad. |
| `btnAceptarDictamen` | Botón Primario en Modal | Sí | Confirma el dictamen aprobatorio y gatilla la evaluación del cierre total. Evento `onClick`. | Envía la petición al backend. Si es el último dictamen favorable, dispara la orquestación dual. |
| `mdlExitoCierreValidacion` | Diálogo Modal de Éxito | Sí | Pop-up interactivo centrado con check verde que certifica el cierre técnico y la generación dual de OC. | Se despliega tras confirmación del 100% de aprobación (`RN-FIJ-018`, `MSG-FIJ-688`). |
| `lblMensajeExitoCierre` | Etiqueta de Texto | Sí | Despliega el texto de confirmación oficial (`MSG-FIJ-688`). | Texto oficial: *"Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"*. |
| `btnOkCierre` | Botón Primario en Modal | Sí | Cierra el diálogo de éxito y consuma el retiro de la obra madre en la bandeja. Evento `onClick`. | Cierra todos los modales abiertos y refresca la grilla `/banIMadreVali` (la obra ya no se lista). |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con credenciales vigentes y perfiles oficiales autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente, el sistema bloquea el acceso emitiendo error de autorización.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** Toda petición de cierre y dictamen exige portar token de autenticación íntegro y vigente con claims de red Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso oficial `299` gobierna el módulo. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido terminantemente el acceso al cierre técnico o emisión de órdenes de compra internas bajo política de segregación de funciones (SoD).
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** El cierre registra de forma inmutable en bitácora el usuario validador, estampa de tiempo oficial UTC y los códigos identificadores de las dos solicitudes de OC generadas.
* **`RN-FIJ-018` (Condición de Cierre de Validación y Desaparición de Grilla):** El ItemPlan Madre desaparece de `/banIMadreVali` únicamente cuando el 100% de sus Itemplan hijos cuentan con dictamen favorable (`APROBAR` con check verde) tanto en Diseño como en Operación. En ese instante, los hijos pasan a estado `Validado`.
* **`RN-FIJ-019` (Disparo Automático Dual de Solicitudes OC ante SAP ERP):** Al completarse la validación total del ItemPlan Madre, el sistema genera de forma atómica y obligatoria dos solicitudes de Órdenes de Compra vinculadas:
  1. Solicitud de `EDICION OC` en estado `PENDIENTE`.
  2. Solicitud de `CERTIFICACION OC` en estado `EN ESPERA ACTA`.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Operador |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-688` | Éxito (Pop-up) | *"Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"* | Detección del 100% de hijos y frentes aprobados; orquestación exitosa de las dos solicitudes de OC. | Presionar `OK` para retornar a la bandeja y verificar la actualización. |
| `MSG-FIJ-684` | Éxito (Toast) | *"Se valido correctamente"* | Confirmación del dictamen sobre un frente individual cuando aún restan frentes por evaluar. | Continuar con la evaluación de los restantes frentes. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración o invalidez de las credenciales de sesión activa. | Reautenticarse en el portal corporativo. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso sin contar con el perfil o scope autorizado. | Solicitar atribuciones al Administrador del Dominio. |

---

## 5. Diagrama de Flujo de Proceso y Transiciones (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor emite dictamen en último frente pendiente"]) --> SubmitDictamen["Clic en Aceptar (btnAceptarDictamen) en mdlDictamen"]
    SubmitDictamen --> ValidateInput["Validar comentario técnico y acción APROBAR"]
    
    ValidateInput --> ExecServerCheck["Microservicio ejecuta verificación de completitud bipartita"]
    ExecServerCheck --> CheckComplete{"¿Están el 100% de hijos aprobados en DISEÑO y en OPERACIÓN?"}
    
    %% Rama Parcial
    CheckComplete -- No --> PartialSuccess["Actualizar frente evaluado a APROBADO (check verde)"]
    PartialSuccess --> ToastIndividual["Mostrar notificación toast: 'Se valido correctamente' (MSG-FIJ-684)"]
    ToastIndividual --> KeepMadreInGrid["Mantener ItemPlan Madre listado en /banIMadreVali"]
    KeepMadreInGrid --> EndPartial(["🟢 Fin de Dictamen Parcial"])
    
    %% Rama Cierre Total
    CheckComplete -- Sí --> AtomicClosure["Ejecutar Transacción Atómica de Cierre Técnico"]
    
    subgraph ClosureLogic ["Orquestación Atómica de Cierre y Compras"]
        PromoteChildren["1. Promover todos los hijos vinculados al estado 'Validado'"]
        MarkMadreValidated["2. Marcar ItemPlan Madre con validación técnica concluida"]
        GenEdicionOC["3. Generar Solicitud de EDICION OC en estado PENDIENTE ante SAP ERP"]
        GenCertiOC["4. Generar Solicitud de CERTIFICACION OC en estado EN ESPERA ACTA"]
        AuditClose["5. Registrar entrada inmutable en bitácora histórica de auditoría"]
        PublishEvents["6. Publicar evento en Kafka MSK fija.validacion-completada"]
        PromoteChildren --> MarkMadreValidated --> GenEdicionOC --> GenCertiOC --> AuditClose --> PublishEvents
    end
    
    AtomicClosure --> ClosureLogic
    ClosureLogic --> OpenSuccessPop["Desplegar pop-up modal interactivo con check verde (mdlExitoCierreValidacion)"]
    OpenSuccessPop --> DisplayMsg688["Exhibir texto oficial: 'Validación técnica completada. Se generaron las solicitudes...' (MSG-FIJ-688)"]
    
    DisplayMsg688 --> PressOkBtn["Gestor presiona botón OK (btnOkCierre)"]
    PressOkBtn --> CloseAllModals["Cerrar automáticamente mdlDictamen y mdlItemplanHijos"]
    CloseAllModals --> RemoveFromGrid["Retirar ItemPlan Madre de la grilla /banIMadreVali (RN-FIJ-018)"]
    RemoveFromGrid --> EndTotalSuccess(["🟢 Fin: Obra Macro Validada y Solicitudes Duales OC Generadas"])
```

---

## 6. Mockups Estructurados y Especificación de Experiencia de Usuario (UI/UX)

### 6.1 Pop-up Modal de Cierre Exitoso (`mdlExitoCierreValidacion`)

```text
+---------------------------------------------------------------------------------+
|                                                                                 |
|                              ( V )  <- Check Verde Animado                      |
|                                                                                 |
|                        VALIDACIÓN TÉCNICA COMPLETADA                            |
|                                                                                 |
|       Validación técnica completada. Se generaron las solicitudes de            |
|       Edición OC (Pendiente) y Certificación OC (En Espera Acta).               |
|                                                                                 |
|       - Solicitud Edición OC:        SOC-2026-007001 (Estado: PENDIENTE)        |
|       - Solicitud Certificación OC:  SOC-2026-007002 (Estado: EN ESPERA ACTA)   |
|                                                                                 |
|       El ItemPlan Madre ha concluido su ciclo de evaluación y será              |
|       retirado de la bandeja principal de validación.                           |
|                                                                                 |
|                                  [  OK  ]                                       |
|                                                                                 |
+---------------------------------------------------------------------------------+
```

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-233 @smoke @happy_path @cierre_total
Característica: Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC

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

  @happy_path @aprobacion_parcial
  Escenario: Aprobación parcial sin cierre cuando restan frentes pendientes
    Dado que un ItemPlan Madre posee 3 hijos y solo se aprueban los frentes del primer hijo
    Cuando el Gestor confirma el dictamen aprobatorio
    Entonces el sistema emite la notificación "MSG-FIJ-684": "Se valido correctamente"
    Y la columna evaluada muestra el check verde
    Y el ItemPlan Madre permanece listado y visible en la bandeja "/banIMadreVali" a la espera de la evaluación de los restantes frentes

  @security @forbidden
  Escenario: Bloqueo de acceso y cierre a perfiles no autorizados
    Dado que un usuario sin el scope "fija:validacion_itemplan_madre:evaluate" intenta enviar una confirmación de evaluación
    Cuando el microservicio backend intercepta la solicitud
    Entonces deniega la operación con error HTTP 403 Forbidden y no altera los estados de validación ni genera solicitudes de OC
```

---

## 8. Casos Extremos, Manejo de Errores y Validaciones

1. **Colisión en el último dictamen (Aprobación concurrente):** Si dos gestores aprueban en simultáneo los dos últimos frentes pendientes, la transacción ACID bajo aislamiento `READ_COMMITTED` garantiza que solo una transacción dispare la generación dual de solicitudes de OC, evitando compras duplicadas.
2. **Indisponibilidad temporal en el broker de eventos Kafka:** Si Kafka experimenta intermitencias durante el cierre, las solicitudes de OC quedan persistidas de forma segura en base de datos PostgreSQL local bajo el patrón transactional outbox para su despacho posterior.
3. **Reversión automática ante fallos (Rollback):** Si ocurre un error al insertar la Solicitud de Certificación OC, la transacción completa se revierte, impidiendo estados inconsistentes donde solo se haya generado una de las dos solicitudes de compra.

---

## 9. Matriz de Trazabilidad Funcional y Dependencias

| Capacidad Operativa | Historia / Módulo | Dependencia / Interacción |
| :--- | :--- | :--- |
| **Bandeja de Validación** | `HU-FIJ-231` | Bandeja de origen desde donde la obra madre se retira automáticamente tras el cierre. |
| **Evaluación por Frentes** | `HU-FIJ-232` | Prerrequisito que provee la lógica de dictámenes atómicos en Diseño y Operación. |
| **Cierre y Emisión Dual OC** | `HU-FIJ-233` | **(Historia Actual)** Orquestación final del 100% de aprobación, pase a `Validado` y disparo dual de OC. |
| **Módulo de Compras / SAP** | GETEC / SAP ERP | Consume las solicitudes de Edición OC y Certificación OC generadas automáticamente. |

---

## 10. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Analista Funcional CoE | Versión oficial detallada de especificación funcional para la microhistoria `HU-FIJ-233` según estándar Docs-as-Code. |
