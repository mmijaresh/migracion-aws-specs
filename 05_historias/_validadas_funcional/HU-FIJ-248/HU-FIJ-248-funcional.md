---
id: HU-FIJ-248
title: "Especificación Funcional: Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-015
  - RN-FIJ-017
  - RN-FIJ-019
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-248 — Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado con perfil técnico oficial (perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], scope `fija:po_rechazadas:write`).
* **Quiero:** Procesar internamente a nivel de backend la confirmación de la orden reconfigurada desde el modal de solicitud de exceso, validando de forma previa e inmutable que el Itemplan no se encuentre en fases finales cerradas ("Terminado", "En Certificación", "Certificado"), calcular el diferencial económico del exceso, persistir atómicamente la actualización de partidas de la PTR, insertar el registro de la Solicitud de Exceso en estado PENDIENTE tipo "EDIC. PIN" y asentar la trazabilidad documental en bitácora.
* **Para:** Prevenir el vacío funcional crítico de orfandad administrativa que desincroniza la contabilidad financiera con SAP ERP al intentar tramitar excesos sobre obras con liquidación o certificación concluida, garantizando que el incremento presupuestal se genere únicamente sobre expedientes en fases operativas viables.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

Cuando un gestor técnico de TDP reconfigura las partidas y metrados de una orden rechazada de Planta Interna mediante el modal interactivo de edición (`HU-FIJ-247`), el incremento resultante sobre el valor base de la PTR no puede consolidarse de manera silenciosa ni desgobernada. Todo incremento de costo respecto al presupuesto previo debe formalizarse mediante una **Solicitud de Exceso** que declare el diferencial financiero y mantenga trazabilidad auditable.

Sin embargo, en el sistema legacy existía una grave falla operativa: se permitía disparar solicitudes de exceso sobre obras que ya habían culminado su ciclo de vida ("Terminado", "En Certificación", "Certificado"). Dado que la bandeja corporativa de excesos únicamente puede gestionar y autorizar presupuestos adicionales sobre expedientes en fases de obra vivas, las solicitudes asociadas a obras cerradas quedaban en condición de **orfandad administrativa**, generando inconsistencias insalvables entre los costos registrados en Plan Obra y los saldos contables y contractuales liquidados en SAP ERP.

La presente historia implementa la salvaguarda arquitectural que intercepta y bloquea cualquier intento de edición o generación de excesos en obras cerradas, asegurando al mismo tiempo la correcta formulación del exceso en fases operativas tempranas.

### 2.1 Delimitación de Alcance y Desacoplamiento (SSOT)
* **Dentro del Alcance:**
  * La ejecución interna, validación anti-orfandad y persistencia atómica del exceso: intercepción del estado de la obra, cálculo matemático del diferencial de costo, actualización de partidas de la orden, registro de la solicitud en estado PENDIENTE tipo "EDIC. PIN", custodia documental del archivo de sustento y registro inmutable en bitácora.
  * Respuestas reactivas en frontend: notificación toast de éxito con código de solicitud (`MSG-FIJ-736`) o despliegue del modal de bloqueo anti-orfandad ante rechazo (`MSG-FIJ-737`).
* **Fuera del Alcance:**
  * **Módulo de Obras Nuevas:** El presente requerimiento no abarca las bandejas, filtros ni tablas del circuito de Obras Nuevas.
  * **Visualización y Resolución Externa del Exceso:** La consulta, evaluación, dictamen o aprobación de la Solicitud de Exceso se realiza fuera de esta bandeja, dentro del módulo corporativo de gestión de excesos. Por tanto, las pantallas de dicha bandeja externa son estrictamente referenciales.

### 2.2 Disposición Visual de Retroalimentación y Diálogo de Bloqueo (Wireframe Conceptual Markdown)

```text
+------------------------------------------------------------------------------+
| DIÁLOGO MODAL: BLOQUEO ANTI-ORFANDAD (#mdlBloqueoAntiOrfandad)               |
|                                                                              |
|  [ ! ] OPERACIÓN BLOQUEADA POR SALVAGUARDA DE ARQUITECTURA                   |
|                                                                              |
|  No se permite modificar PTRs ni generar excesos sobre obras que han         |
|  alcanzado estados finales cerrados (Terminado, En Certificación,            |
|  Certificado), debido a que la Solicitud de Exceso quedaría en condición     |
|  huérfana e inatendible, desincronizando la contabilidad con SAP ERP.        |
|  (#lblMotivoBloqueoOrfandad - MSG-FIJ-737)                                   |
|                                                                              |
|                                  [ Aceptar ] (#btnAceptarBloqueo)            |
+------------------------------------------------------------------------------+

NOTIFICACIÓN TOAST: CONFIRMACIÓN DE DISPARO EXITOSO (#tstConfirmacionExceso)
+------------------------------------------------------------------------------+
| [✓] PTR modificada exitosamente.                                             |
|     Se generó la Solicitud de Exceso: 2026-EXC-004812 (Tipo: EDIC. PIN)       |
|     (MSG-FIJ-736)                                                            |
+------------------------------------------------------------------------------+
```

### 2.3 Matriz Exhaustiva de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

| Identificador UI | Cabecera / Elemento | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnGenerarSolicitudExceso` | `Si, generar Solicitud!` | Botón Primario de Modal | Sí | Disparador de la transacción de guardado con exceso formulada en `HU-FIJ-247` (`onClick`). | Transmite la trama multiparte (partidas modificadas, archivo de sustento y comentario) al servicio backend. Bloquea la interacción con `spnProcesandoExceso`. |
| `mdlBloqueoAntiOrfandad` | Diálogo Bloqueo Anti-Orfandad | Diálogo Modal de Alerta | No | Alerta bloqueante que se despliega ante la activación de la salvaguarda arquitectural. | Se visualiza automáticamente si el backend detecta que la obra asociada se encuentra en estado final cerrado (`Terminado`, `En Certificación`, `Certificado`). |
| `lblMotivoBloqueoOrfandad` | Mensaje Explicativo de Bloqueo | Etiqueta de Texto | No | Explicación institucional del motivo del bloqueo funcional. | Renderiza el texto institucional de `MSG-FIJ-737`. Solo lectura. |
| `btnAceptarBloqueo` | `Aceptar` | Botón Secundario | No | Cierra el diálogo de alerta de bloqueo (`onClick`). | Cierra el modal `mdlBloqueoAntiOrfandad`, cancela la edición y mantiene los datos originales sin alteraciones. |
| `spnProcesandoExceso` | Indicador de Procesamiento | Spinner de Progreso | No | Retroalimentación visual durante el procesamiento de la transacción. | Se activa mientras el backend valida el estado de la obra, computa el diferencial presupuestal y persiste el registro. |
| `tstConfirmacionExceso` | Notificación Flotante | Toast Notification | Sí | Notificación de confirmación exitosa de la operación. | Despliega `MSG-FIJ-736` incorporando el código unívoco correlativo de la Solicitud de Exceso generada (ej. `2026-EXC-004812`). |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Funciones):** La facultad de tramitar modificaciones económicas en órdenes rechazadas y disparar solicitudes de exceso está reservada exclusivamente a personal técnico interno de Redes TDP (Permiso DB ID 103). Queda terminantemente prohibido el acceso a perfiles de contratas colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]), garantizando la segregación estricta de funciones financieras.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda confirmación de orden con exceso debe registrar de forma inmutable en la bitácora transaccional el identificador del gestor autenticado, la fecha y hora UTC, los costos antes y después de la modificación, el código de la solicitud de exceso creada y la justificación técnica adjunta.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** La orden intervenida debe pertenecer a un Itemplan activo y válidamente catalogado en el maestro de obras de Red Fija.
* **`RN-FIJ-015` (Segmentación PIN):** Las órdenes tratadas corresponden estrictamente a obras de Planta Interna (`idTipoPlanta = 2`). En la cola corporativa de excesos, la solicitud se clasifica con estación operativa `PIN` y tipología de solicitud `EDIC. PIN`.
* **`RN-FIJ-017` (Inmutabilidad de Obras Cerradas - Salvaguarda Anti-Orfandad):** Queda terminantemente prohibido generar solicitudes de exceso o alterar partidas en órdenes pertenecientes a obras que hayan alcanzado fases finales cerradas (`Terminado`, `En Certificación` o `Certificado`). El sistema debe abortar de inmediato cualquier transacción sobre dichas obras para salvaguardar la coherencia contable con SAP ERP.
* **`RN-FIJ-019` (Formulación Matemática del Exceso):** El monto excedente se determina como la diferencia positiva entre el nuevo costo total solicitado y el costo base vigente de la orden:
  $$\Delta \text{Costo} = \max(0, \text{Costo Solicitado} - \text{Costo Actual})$$
  Si el costo solicitado no supera el costo actual, no se genera exceso y la orden se actualiza directamente sin requerir trámite de ampliación presupuestal.

### 3.2 Mensajería Oficial del Sistema (SSOT Desduplicada)

* `MSG-FIJ-736`: *"PTR modificada exitosamente. Se generó la Solicitud de Exceso: {cod_exceso}."* (Notificación de confirmación tras el registro conforme del ajuste presupuestal).
* `MSG-FIJ-737`: *"Operación bloqueada: No se permite modificar PTRs en obras con estado Terminado, En Certificación o Certificado."* (Alerta bloqueante desplegada por la salvaguarda anti-orfandad).
* `MSG-FIJ-734`: *"Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo."* (Validación bloqueante si se intenta enviar la orden omitiendo los requisitos de guardado).
* `MSG-FIJ-731`: *"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."* (Alerta de seguridad por intento de invocación sin perfil o scope correspondiente).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Aviso de caducidad de credenciales de seguridad).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor TDP confirma orden reconfigurada en modal"]) --> CheckSecurity{"¿Usuario posee rol TDP y scope fija:po_rechazadas:write?"}
    
    CheckSecurity -->|No| SecError["Denegar acceso con HTTP 403 y mostrar MSG-FIJ-731"]
    SecError --> EndSec(["🔴 Fin: Petición Rechazada por Seguridad"])
    
    CheckSecurity -->|Sí| CheckRequisites{"¿Adjuntó archivo de sustento y comentario?"}
    
    CheckRequisites -->|No| ReqError["Bloquear guardado con HTTP 400 y mostrar MSG-FIJ-734"]
    ReqError --> EndReq(["🔴 Fin: Petición Rechazada por Requisitos"])
    
    CheckRequisites -->|Sí| InspectState{"¿En qué fase operativa se encuentra el Itemplan?"}
    
    InspectState -->|"Fase Cerrada: Terminado / En Certificación / Certificado"| TriggerSafeguard["Activar Salvaguarda Anti-Orfandad (RN-FIJ-017)"]
    TriggerSafeguard --> AbortTx["Abortar transacción atómicamente con HTTP 409 Conflict"]
    AbortTx --> OpenModalBlock["Frontend despliega diálogo mdlBloqueoAntiOrfandad con MSG-FIJ-737"]
    OpenModalBlock --> ClickAccept["Gestor pulsa btnAceptarBloqueo y se cancela la edición"]
    ClickAccept --> EndOrphan(["⚠️ Fin: Consistencia Financiera Preservada sin Orfandad"])
    
    InspectState -->|"Fase Viable: Pre-Diseño / Diseño / En Obra / Pre Liquidado"| CalcDelta["Calcular monto excedente: Delta = Costo Solicitado - Costo Actual"]
    
    CalcDelta --> CheckDelta{"¿Monto excedente > 0?"}
    
    CheckDelta -->|No| UpdateDirect["Actualizar partidas y costos directamente sin generar exceso"]
    UpdateDirect --> LogDirect["Asentar auditoría en bitácora"]
    LogDirect --> ToastDirect["Frontend despliega toast de actualización conforme"]
    ToastDirect --> EndDirect(["🟢 Fin: Orden Actualizada sin Exceso"])
    
    CheckDelta -->|Sí| GenerateExcessId["Generar código unívoco de exceso correlativo ej. 2026-EXC-004812"]
    GenerateExcessId --> SaveExcess["Persistir Solicitud de Exceso: Tipo EDIC. PIN, Estación PIN, Estado PENDIENTE"]
    SaveExcess --> UpdatePtr["Actualizar partidas, metrados y costos de la orden"]
    UpdatePtr --> SaveAudit["Registrar auditoría inmutable con sustento técnico"]
    SaveAudit --> EmitKafka["Emitir evento asíncrono hacia broker de mensajería"]
    EmitKafka --> ToastExcess["Frontend despliega toast tstConfirmacionExceso con MSG-FIJ-736"]
    ToastExcess --> RefreshGrid["Cerrar modal de edición y refrescar grilla de bandeja"]
    RefreshGrid --> EndSuccess(["🟢 Fin: Exceso Generado y Encolado Exitosamente"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Arquitectura Reactiva en Angular 18+ e Intercepción de Conflictos
* **Manejo Asíncrono de Guardado:** Al pulsar `btnGenerarSolicitudExceso`, el cliente bloquea la interfaz mostrando el spinner `spnProcesandoExceso` para evitar dobles envíos.
* **Captura de Conflicto (HTTP 409):** El interceptor HTTP de Angular evalúa el código de respuesta. Si recibe `409 Conflict` con código de error `MSG-FIJ-737`, inhabilita el cierre convencional del formulario y activa automáticamente el despliegue del modal de advertencia severa `mdlBloqueoAntiOrfandad`.
* **Confirmación y Refresco:** En caso de respuesta exitosa (`HTTP 200 OK`), el cliente cierra el modal de edición, emite la notificación toast `tstConfirmacionExceso` con el código correlativo devuelto y dispara la recarga reactiva de los datos de la grilla principal.

### 5.2 Modelo Matemático de Recálculo Presupuestal y Delta de Exceso
El cómputo del exceso se fundamenta en la conciliación del valor contractual previo versus la nueva composición de partidas:

1. **Costo Previo de la Orden:**
   $$\text{Costo Actual} = \text{Valor MO Actual} + \text{Valor MAT Actual}$$
2. **Costo Solicitado Reconfigurado:**
   $$\text{Costo Solicitado} = \sum_{i=1}^{n} (\text{Precio}_i \times \text{Baremo}_i \times \text{Cantidad}_i) + \sum_{i=1}^{n} (\text{Precio Kit}_i \times \text{Cantidad}_i)$$
3. **Monto Excedente Imputable:**
   $$\text{Monto Excedente} = \max(0, \text{Costo Solicitado} - \text{Costo Actual})$$

### 5.3 Transiciones de Estado y Ciclo de Vida del Exceso
* **Estado de la Solicitud:** Nace estrictamente en estado `PENDIENTE`.
* **Tipología Registrada:** `EDIC. PIN` (Edición de Planta Interna).
* **Estación Técnica Asignada:** `PIN`.
* **Encolamiento Downstream:** El registro queda inmediatamente disponible para que el motor de excesos corporativo realice la evaluación jerárquica de aprobación según los umbrales de delegación de facultades.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Disparo de Exceso en Fase Temprana)
1. El gestor de Integratel reconfigura partidas sobre la orden `2026-1681300147` vinculada al Itemplan `26-2124649727`.
2. La obra se encuentra en estado `Pre Liquidado` (fase operativa temprana admisible).
3. El costo previo era de S/ 129.57 y el nuevo costo solicitado suma S/ 13,457.73, resultando un monto excedente de S/ 13,328.16.
4. El gestor adjunta el informe técnico probatorio, redacta la justificación operativa y pulsa `btnGenerarSolicitudExceso`.
5. El backend valida los permisos, comprueba que la fase operativa permite la tramitación, actualiza las partidas de la orden y genera la Solicitud de Exceso correlativa `2026-EXC-004812` en estado `PENDIENTE`.
6. El sistema retorna `HTTP 200 OK`. El frontend cierra el modal de edición y despliega la notificación toast `tstConfirmacionExceso` con el mensaje `MSG-FIJ-736`.

### 6.2 Caso de Uso Crítico (Activación de Salvaguarda Anti-Orfandad en Obra Cerrada)
1. Un gestor intenta procesar una modificación con incremento presupuestal sobre una orden perteneciente a un Itemplan en estado `Terminado` o `Certificado`.
2. El gestor confirma la acción en el modal de edición.
3. El backend intercepta la solicitud y evalúa el estado del Itemplan en el maestro de obras.
4. Al verificar que la obra se encuentra en fase final cerrada, la regla `RN-FIJ-017` activa de forma inmediata la salvaguarda anti-orfandad.
5. El microservicio aborta la transacción, no genera registros en la cola de excesos ni altera los costos de la orden, y responde con `HTTP 409 Conflict`.
6. El frontend intercepta el error y despliega el diálogo modal `mdlBloqueoAntiOrfandad` exhibiendo el mensaje institucional `MSG-FIJ-737`.
7. El gestor pulsa `btnAceptarBloqueo`; se cancela la edición y se preserva intacta la conciliación contable y financiera con SAP ERP.

### 6.3 Caso de Uso de Excepción (Bloqueo por Omisión de Sustento o Comentario)
1. El gestor pulsa el botón de confirmación sin haber seleccionado un archivo de sustento o habiendo dejado el campo de comentario en blanco.
2. El sistema valida los requisitos obligatorios antes de procesar el guardado.
3. Se bloquea la petición emitiendo `HTTP 400 Bad Request` y mostrando el mensaje `MSG-FIJ-734`.
4. No se efectúa ningún cambio en la orden ni se genera solicitud de exceso.

### 6.4 Caso de Uso de Excepción (Denegación por Seguridad y Perfilamiento SoD)
1. Un usuario sin el permiso oficial DB ID 103 (o perteneciente a una contrata colaboradora) intenta invocar el servicio de guardado con exceso.
2. El mecanismo de control de acceso intercepta la petición.
3. Al no poseer el rol autorizado ni el scope `fija:po_rechazadas:write`, el sistema responde con `HTTP 403 Forbidden` y presenta la alerta de seguridad `MSG-FIJ-731`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-248 @smoke @happy_path
Escenario: Ejecución interna conforme de exceso en obra en fase operativa temprana
  Dado que el gestor confirmó la edición de la PTR "2026-1681300147" vinculada al Itemplan "26-2124649727"
  Y el Itemplan se encuentra en estado "Pre Liquidado" (fase temprana viable)
  Cuando el backend procesa el guardado con exceso
  Entonces valida que la fase operativa permite la tramitación presupuestal
  Y actualiza atómicamente los costos de la PTR
  Y persiste un registro en "solicitud_exceso" con tipo "EDIC. PIN", estación "PIN" y estado "PENDIENTE"
  Y registra la auditoría inmutable en "log_planobra" con usuario, montos y sustento técnico
  Y retorna el mensaje de éxito "MSG-FIJ-736" con el código unívoco de la solicitud
  Y el frontend despliega la confirmación toast y cierra el modal de edición.

@HU-FIJ-248 @negative @poka_yoke_orphan
Escenario: Activación de salvaguarda arquitectural anti-orfandad en obra cerrada
  Dado que una PTR pertenece a un Itemplan que alcanzó el estado "Terminado", "En Certificación" o "Certificado"
  Cuando se envía la solicitud de guardado con exceso al microservicio
  Entonces el interceptor backend activa la salvaguarda anti-orfandad bajo la regla RN-FIJ-017
  Y cancela de forma inmediata la transacción emitiendo HTTP 409 Conflict
  Y no genera ningún registro en "solicitud_exceso" ni modifica los importes en base de datos
  Y el frontend despliega el diálogo "mdlBloqueoAntiOrfandad" con la alerta "MSG-FIJ-737"
  Y previene la desincronización de saldos contables y contractuales con SAP ERP.

@HU-FIJ-248 @negative @security
Escenario: Bloqueo de invocación para perfiles no autorizados
  Dado que un usuario sin el scope "fija:po_rechazadas:write" intenta ejecutar el comando de guardado con exceso
  Cuando envía la petición al servicio REST
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y emite la notificación de seguridad "MSG-FIJ-731".

@HU-FIJ-248 @negative @validation
Escenario: Bloqueo por omisión de archivo de sustento o comentario técnico
  Dado que el gestor intenta enviar la solicitud omitiendo el archivo adjunto o con comentario vacío
  Cuando la petición arriba al microservicio
  Entonces el validador de payload rechaza la operación con HTTP 400 Bad Request
  Y retorna el código de validación "MSG-FIJ-734" sin generar registros de exceso ni actualizar la orden.
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Carácter de la Evidencia | Descripción del Contenido y Desacoplamiento |
| :--- | :---: | :--- |
| [`assets/Exceso generado.png`](assets/Exceso%20generado.png) | **Estrictamente Referencial** | Muestra la persistencia externa del registro resultante en la cola corporativa de excesos (`TIPO SOLICITUD: EDIC. PIN`, `ESTACION: PIN`, `TIPO AREA: MO`, `ESTADO: PENDIENTE`). **Aclaración de Alcance:** El presente requerimiento no abarca las pantallas, filtros ni operativas del módulo "Bandeja de Excesos Obras Nuevas"; se limita exclusivamente a la ejecución interna, validación anti-orfandad y persistencia del exceso en base de datos. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores e Historias Previas:**
  * [bandeja_po_rechazadas_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md): Flujo macro de mantenimiento técnico excepcional de órdenes rechazadas PIN.
  * `HU-FIJ-246`: Consulta y filtrado multicriterio de órdenes rechazadas en Planta Interna.
  * `HU-FIJ-247`: Edición de partidas de la orden rechazada con sustento técnico y comentario obligatorio.
* **Sistemas y Módulos Downstream:**
  * **Módulo Corporativo de Gestión de Excesos:** Bandeja externa que consume las solicitudes en estado `PENDIENTE` para el circuito de aprobación ejecutiva.
  * **Integración con SAP ERP:** La salvaguarda anti-orfandad protege la integridad contable garantizando que no se tramiten excesos desfasados sobre órdenes de compra y obras con liquidación concluida.
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo maestro de roles RBAC y scopes JWT OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Requerimiento formalizado a partir del input homologado y el flujo oficial `FL-FIJ-RT-BANDEJARECHAZADOS`, matriz de controles UI estructurada con nomenclatura oficial Java/.NET (`btn`, `mdl`, `lbl`, `spn`, `tst`), reglas de negocio `RN-FIJ-017` y `RN-FIJ-019` catalogadas, delimitación estricta de alcance frente a Obras Nuevas documentada y evidencia visual referenciada.
* **DoD Funcional:** 4 escenarios BDD Gherkin especificados cubriendo happy path, salvaguarda anti-orfandad Poka-Yoke, seguridad RBAC y validación de adjuntos; diagrama Mermaid con sintaxis Poka-Yoke; cero tags HTML; cero tabs; frontera funcional respetada al 100% sin entidades SQL/JPA; y suite documental generada con estado `Generated`.
