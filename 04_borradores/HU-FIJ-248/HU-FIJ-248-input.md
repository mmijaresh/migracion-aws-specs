---
id: "HU-FIJ-248"
title: "Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJARECHAZADOS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-246"
  - "HU-FIJ-247"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandejaRechazados"
  permission_db_id: 103
  endpoint: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php::guardarConExceso"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-248`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Estado:** Borrador Funcional Nuclear Homologado  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-248` (✅ Entregado)
* **Título de la Historia:** Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Ejecución Interna de Exceso en PTR Rechazada (`/bandejaRechazados`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Procesar internamente a nivel de backend la confirmación de la orden reconfigurada desde el modal de solicitud de exceso, validando de forma previa e inmutable que el Itemplan no se encuentre en fases finales cerradas ("Terminado", "En Certificación", "Certificado"), calcular el diferencial económico del exceso, persistir atómicamente la actualización de partidas de la PTR, insertar el registro de la Solicitud de Exceso en estado PENDIENTE tipo "EDIC. PIN" y asentar la trazabilidad documental en bitácora, (✅ Entregado)
* **Valor / Beneficio (Para):** Prevenir el vacío funcional crítico de orfandad administrativa que desincroniza la contabilidad financiera con SAP ERP al intentar tramitar excesos sobre obras con liquidación o certificación concluida, garantizando que el incremento presupuestal se genere únicamente sobre expedientes en fases operativas viables. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:po_rechazadas:write`): Gestor titular de mantenimiento correctivo.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Supervisión y autorización de incrementos presupuestales.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo y auditoría de excepciones.
* **Perfiles Excluidos por Política SoD (Segregación de Funciones):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): Acceso estrictamente denegado (`RN-GLO-001`). Las contratas no tienen facultades de generación o alteración de excesos presupuestales.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po_rechazadas:write` (asociado a Permiso DB ID `103`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** El cliente web evalúa el estado del Itemplan reportado en la grilla; si está en estado final cerrado, deshabilita la acción de edición con tooltip preventivo (`RN-FIJ-017`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `POST /api/v1/fija/planta-interna/ptr/{ptr}/guardar-con-exceso` protegido con `@PreAuthorize("hasAuthority('fija:po_rechazadas:write')")`. Intercepta en base de datos el estado de la obra: si está cerrada, rechaza de forma atómica con `HTTP 409 Conflict` y código de error `MSG-FIJ-737`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando se corrigen cantidades y partidas sobre una orden rechazada (`HU-FIJ-247`), el incremento respecto al valor contractual previo no puede aplicarse de manera silenciosa ni desgobernada. Requiere formalizarse internamente como una **Solicitud de Exceso** que registre el delta financiero y mantenga trazabilidad auditable.
* **Delimitación de Alcance y Desacoplamiento (SSOT):**  
  * 🎯 **Dentro del Alcance:** La **ejecución interna y validación backend del exceso**: intercepción de estado del Itemplan (salvaguarda anti-orfandad), cálculo del monto excedente, persistencia atómica en `ptr_planta_interna`, inserción del registro en `solicitud_exceso` (Tipo: `EDIC. PIN`, Estación: `PIN`), registro inmutable en `log_planobra` y emisión de respuesta con código de solicitud al gestor (`MSG-FIJ-736`).
  * 🚫 **Fuera de Alcance:**  
    - **Módulo de Obras Nuevas:** El presente borrador **NO abarca "Obras Nuevas"**. Las bandejas, filtros, tablas o flujos de aprobación del circuito de Obras Nuevas pertenecen a otro módulo funcional desacoplado.
    - **Visualización y Resolución Externa del Exceso:** La consulta, dictamen o aprobación de la Solicitud de Exceso se realiza **fuera de esta bandeja**, en el módulo corporativo de gestión de excesos. Por tanto, las pantallas de dicha bandeja externa son estrictamente referenciales.
* **Paso previo en la operación:** El gestor confirma el modal "SOLICITUD EXCESO" adjuntando evidencia y comentario técnico (`HU-FIJ-247`).
* **Paso posterior en la operación:** La solicitud queda registrada en base de datos para su consumo por los servicios corporativos de exceso.

---

## 3. Comportamiento de Pantalla y Matriz de Componentes UI

> **Naturaleza del Requerimiento:** Esta historia es de carácter **Backend / Transaccional**. No introduce pantallas completas de navegación nuevas, sino componentes reactivos de retroalimentación, bloqueo y confirmación en el frontend.  
> **Estándar de Nomenclatura UI:** Convención estricta de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `spn`, `tst`).

### 3.1 Disposición Visual de Retroalimentación y Diálogo de Bloqueo (Wireframe Conceptual Markdown)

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

---

### 3.2 Matriz de Componentes UI y Controles de Interacción

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `btnGenerarSolicitudExceso` | Botón Primario de Modal | Sí | Disparador de la transacción de guardado con exceso en `HU-FIJ-247`. Dispara `onClick`. | Envía la trama multiparte (partidas, archivo y comentario) al endpoint backend. Bloquea la UI con `spnProcesandoExceso`. |
| `mdlBloqueoAntiOrfandad` | Diálogo Modal de Alerta | No | Alerta bloqueante ante respuesta `409 Conflict`. | Se despliega automáticamente si el backend detecta que la obra asociada se encuentra en estado final cerrado (`RN-FIJ-017`). |
| `lblMotivoBloqueoOrfandad` | Etiqueta de Alerta | No | Mensaje explicativo de la salvaguarda de arquitectura. | Muestra el texto institucional de `MSG-FIJ-737`. Solo lectura. |
| `btnAceptarBloqueo` | Botón de Acción | No | Botón para cerrar la alerta de bloqueo. Dispara `onClick`. | Cierra el diálogo `mdlBloqueoAntiOrfandad` y cancela la operación de edición. |
| `spnProcesandoExceso` | Spinner de Progreso | No | Indicador visual de persistencia asíncrona. | Se activa mientras el backend valida el estado, computa el diferencial e inserta el exceso. |
| `tstConfirmacionExceso` | Notificación Toast | Sí | Notificación flotante de confirmación exitosa. | Despliega `MSG-FIJ-736` con el correlativo único de la Solicitud de Exceso generada (ej. `2026-EXC-XXXXXX`). |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Ejecución reservada exclusivamente a personal de Redes TDP (Permiso DB 103). Prohibición absoluta a contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El disparo de la Solicitud de Exceso debe registrar de forma inmutable en `log_planobra` el usuario gestor, montos recalculados, código de exceso y sustento documental. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse activo en el maestro de obras de Red Fija. | Integridad de Entidad |
| `RN-FIJ-015` | Segmentación PIN | La orden intervenida pertenece a Planta Interna (`idTipoPlanta = 2`). En `solicitud_exceso` se persiste con Estación `PIN` y Tipo Solicitud `EDIC. PIN`. | Dominio Operativo |
| `RN-FIJ-017` | Inmutabilidad de Obras Cerradas (Salvaguarda Anti-Orfandad) | Queda terminantemente prohibido generar solicitudes de exceso o editar PTRs en obras con estado `Terminado`, `En Certificación` o `Certificado`. | **Regla Poka-Yoke Crítica** |
| `RN-FIJ-019` | Formulación Matemática del Exceso | El importe del exceso se determina como el delta entre el nuevo costo total y el costo base previo: $\Delta \text{Costo} = \text{Costo Solicitado} - \text{Costo Actual}$. | Consistencia Matemática |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Transaccional:**
  * `MSG-FIJ-736`: `"PTR modificada exitosamente. Se generó la Solicitud de Exceso: {cod_exceso}."` (Confirmación de registro con código correlativo).
* **Mensajes de Bloqueo y Excepción:**
  * `MSG-FIJ-737`: `"Operación bloqueada: No se permite modificar PTRs en obras con estado Terminado, En Certificación o Certificado."` (Salvaguarda arquitectural anti-orfandad).
  * `MSG-FIJ-734`: `"Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo."` (Validación de requisitos obligatorios).
  * `MSG-FIJ-731`: `"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."` (Falta de permisos).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado).

---

## 6. Lógica de Ejecución Interna del Exceso y Arquitectura Backend (To-Be)

### 6.1 Algoritmo de Procesamiento Transaccional Backend (Spring Boot 3)

Al recibir el comando en el endpoint `POST /api/v1/fija/planta-interna/ptr/{ptr}/guardar-con-exceso`:

```text
PASO 1 (Verificación RBAC): Validar scope 'fija:po_rechazadas:write' y claims ABAC.
PASO 2 (Inspección de Estado de la Obra - Salvaguarda Anti-Orfandad RN-FIJ-017):
       Consultar estado actual del Itemplan en planobra:
       SI estado_obra IN ('Terminado', 'En Certificación', 'Certificado') ENTONCES:
           Abortar transacción atómicamente.
           Retornar HTTP 409 Conflict con código MSG-FIJ-737.
PASO 3 (Cálculo del Delta de Exceso RN-FIJ-019):
       Obtener costo_actual de la PTR en base de datos.
       Calcular costo_solicitado = sumatoria(costo_mo + costo_mat) de las partidas editadas.
       Calcular monto_excedente = max(0, costo_solicitado - costo_actual).
PASO 4 (Persistencia Atómica):
       A) Actualizar partidas, metrados y costos en ptr_x_actividades y ptr_planta_interna.
       B) Insertar registro en solicitud_exceso:
          - tipo_solicitud: 'EDIC. PIN'
          - estacion: 'PIN'
          - tipo_area: area de la PTR ('MO' o 'MAT')
          - itemplan: itemplan asociado
          - ptr: codigo de la orden
          - costo_actual: costo_actual
          - costo_solicitado: costo_solicitado
          - monto_excedente: monto_excedente
          - estado: 'PENDIENTE'
          - origen: 'MANTENIMIENTO_RECHAZADAS'
       C) Subir archivo de sustento a S3 Documental y registrar metadatos.
       D) Insertar estampa de auditoría en log_planobra con usuario gestor, montos y comentario.
PASO 5 (Respuesta):
       Retornar HTTP 200 OK con DTO que incluye { cod_exceso, estado: 'PENDIENTE' }.
```

### 6.2 Experiencia de Usuario y Manejo Reactivo en Frontend (Angular 18+)

* **Caso Exitoso (Fases Tempranas: Pre-Diseño, Diseño, En Obra, Pre Liquidado):**
  1. El gestor confirma la Solicitud de Exceso en `HU-FIJ-247`.
  2. El microservicio procesa la transacción interna y retorna `HTTP 200`.
  3. El frontend cierra el diálogo modal de edición, despliega el toast `tstConfirmacionExceso` con el mensaje `MSG-FIJ-736` y refresca reactivamente la grilla de la bandeja.
* **Caso de Bloqueo (Fases Finales: Terminado, En Certificación, Certificado):**
  1. Si se intenta procesar una orden vinculada a una obra cerrada, el backend rechaza la transacción con `HTTP 409 Conflict`.
  2. El interceptor HTTP de Angular captura el error y despliega el diálogo modal `mdlBloqueoAntiOrfandad`.
  3. El usuario pulsa `btnAceptarBloqueo`; se cancela la edición y se preserva intacta la coherencia contable con SAP ERP.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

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
```

---

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Carácter de la Evidencia | Descripción del Contenido y Desacoplamiento |
| :--- | :---: | :--- |
| [`assets/Exceso generado.png`](assets/Exceso%20generado.png) | **Estrictamente Referencial** | Muestra la persistencia externa del registro resultante en la cola corporativa de excesos (`TIPO SOLICITUD: EDIC. PIN`, `ESTACION: PIN`, `TIPO AREA: MO`, `ESTADO: PENDIENTE`). **Aclaración de Alcance:** El presente requerimiento NO abarca las pantallas, filtros ni operativas del módulo "Bandeja de Excesos Obras Nuevas"; se limita exclusivamente a la ejecución interna, validación anti-orfandad y persistencia del exceso en base de datos. |
