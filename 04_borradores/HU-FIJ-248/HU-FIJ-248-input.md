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
legacy_reference:
  route: "/bandejaRechazados"
  permission_db_id: 103
  endpoint: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php::guardarConExceso"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-248`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-248` (✅ Entregado)
* **Título de la Historia:** Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Rechazadas (`/bandejaRechazados`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ejecutar el procesamiento backend tras confirmar la edición de una PTR, validando de forma previa e inmutable que el Itemplan no se encuentre en estados avanzados ("Terminado", "En Certificación", "Certificado"), persistir los montos ajustados en la orden y generar automáticamente la Solicitud de Exceso correspondiente en la Bandeja de Excesos, (✅ Entregado)
* **Valor / Beneficio (Para):** Prevenir el vacío funcional crítico de orfandad administrativa que bloquea la coherencia contable con SAP ERP ante modificaciones indebidas en obras cerradas, canalizando de forma controlada los excesos presupuestales únicamente en fases operativas tempranas. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular de mantenimiento correctivo.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Aprobación ejecutiva de excesos presupuestales.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo y auditoría.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po_rechazadas:write` (Permiso DB ID `103`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Si el Itemplan asociado se encuentra en estado `Terminado`, `En Certificación` o `Certificado`, el botón "Editar PTR" se deshabilita preventivamente en la grilla y muestra tooltip explicativo con la salvaguarda `RN-FIJ-017`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/ptr/{ptr}/guardar-con-exceso` asegurado con `@PreAuthorize("hasAuthority('fija:po_rechazadas:write')")`. Intercepta el estado de la obra en base de datos: si está cerrada, rechaza la transacción con `HTTP 409 Conflict` y código de excepción `MSG-FIJ-737`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** El análisis funcional crítico reveló un riesgo mayor de orfandad administrativa: cuando una Solicitud de Exceso se dispara sobre obras en estados finales (`Terminado`, `En Certificación`, `Certificado`), la solicitud no puede ser atendida administrativamente en la Bandeja de Excesos, dejando un saldo financiero huérfano y desincronizando la contabilidad con SAP ERP. Esta historia formaliza la salvaguarda arquitectural anti-orfandad recomendada por el CoE.
* **Paso previo en la operación:** El gestor completa la edición de partidas, adjunta sustento y redacta la justificación en `HU-FIJ-247`.
* **Paso posterior en la operación:** En obras válidas, la Solicitud de Exceso queda disponible en la Bandeja de Excesos para su atención administrativa en el circuito de obras/certificación.
* **Premisas de Estado:** La operación solo procede si el Itemplan se encuentra en fases operativas tempranas (`Diseño`, `En Obra`, `Pre Liquidado`).
* 🚫 **Fuera de Alcance:** La tramitación y liquidación de la Solicitud de Exceso en la Bandeja de Excesos y la compensación contable en SAP ERP.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `spn`, `tst`, `ntf`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnGuardarModificacionesPtr` | Botón de Acción | Sí | Disparador de la transacción transaccional. Dispara `onClick`. | Envía la trama al backend para evaluación de estado y generación de exceso. | ✅ Entregado |
| `mdlBloqueoAntiOrfandad` | Diálogo Modal / Alerta | No | Diálogo de advertencia ante intento de modificar obras cerradas. | Se despliega si el Itemplan está en estado Terminado, En Certificación o Certificado. | ✅ Entregado |
| `lblMotivoBloqueoOrfandad` | Etiqueta de Texto | No | Detalla la salvaguarda de arquitectura `RN-FIJ-017`. | Muestra el texto explicativo de `MSG-FIJ-737`. | ✅ Entregado |
| `btnAceptarBloqueo` | Botón de Acción | No | Descarta la alerta de bloqueo y cierra el diálogo. Dispara `onClick`. | Cierra la alerta y cancela la operación de edición. | ✅ Entregado |
| `spnProcesandoExceso` | Spinner de Progreso | No | Indicador durante la transacción backend. | Se muestra activo mientras se inserta el exceso y se asienta el log. | ✅ Entregado |
| `tstConfirmacionExceso` | Notificación Toast | Sí | Notificación de éxito flotante. | Muestra mensaje `MSG-FIJ-736` con el código unívoco de la Solicitud de Exceso generada. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Operación autorizada exclusivamente a perfiles técnicos de Redes TDP (Permiso DB 103). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El disparo de la Solicitud de Exceso debe persistir obligatoriamente en `log_planobra` el usuario, montos y sustento. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe estar activo en el maestro de obras. | Integridad de Datos |
| `RN-FIJ-015` | Segmentación PIN | La orden intervenida pertenece a Planta Interna (`idTipoPlanta = 2`). | Dominio Operativo |
| `RN-FIJ-017` | Inmutabilidad de Obras Cerradas (Salvaguarda Anti-Orfandad) | Queda terminantemente prohibido generar solicitudes de exceso o editar PTRs en obras con estado `Terminado`, `En Certificación` o `Certificado`. | **Regla Poka-Yoke Crítica** |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:**
  * `MSG-FIJ-736`: `"PTR modificada exitosamente. Se generó la Solicitud de Exceso: {cod_exceso}."` (Confirmación de transacción con correlativo de exceso).
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-737`: `"Operación bloqueada: No se permite modificar PTRs en obras con estado Terminado, En Certificación o Certificado."` (Salvaguarda arquitectural anti-orfandad).
  * `MSG-FIJ-731`: `"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."` (Falta de permisos).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Evaluación Preventiva en Grilla (`btnEditarPtr` condicionado):**
  * *Función Operativa:* Prevenir la apertura de edición en obras no elegibles.
  * *Evento / Acción Disparadora:* Carga de filas en `tblPtrsRechazadas`.
  * *Validación y Reglas Asociadas:* Si el estado del Itemplan es `Terminado`, `En Certificación` o `Certificado`, el botón se renderiza deshabilitado con un tooltip preventivo: *"No editable: obra en estado final cerrado"*.
  * *Feedback Visual al Usuario:* Botón gris bloqueado con ícono de candado.

* **Compuerta Lógica Backend e Interceptor de Orfandad:**
  * *Función Operativa:* Blindar la integridad de base de datos impidiendo bypass de interfaz.
  * *Evento / Acción Disparadora:* Recepción del comando en `POST /api/v1/fija/planta-interna/ptr/{ptr}/guardar-con-exceso`.
  * *Validación y Reglas Asociadas:* Consulta el estado actual del Itemplan en `planobra`. Si está en fase cerrada, aborta la transacción con HTTP 409 Conflict y lanza `MSG-FIJ-737`.
  * *Feedback Visual al Usuario:* Despliega diálogo de alerta `mdlBloqueoAntiOrfandad` explicando el motivo del rechazo.

* **Disparo de Solicitud de Exceso en Fases Tempranas:**
  * *Función Operativa:* Imputar el exceso presupuestal resultante en la Bandeja de Excesos.
  * *Evento / Acción Disparadora:* Transacción exitosa sobre obras en `Diseño`, `En Obra` o `Pre Liquidado`.
  * *Validación y Reglas Asociadas:* Genera correlativo anual de exceso, inserta registro en `solicitud_exceso`, actualiza importes en `ptr_x_actividades` y registra bitácora en `log_planobra`.
  * *Feedback Visual al Usuario:* Muestra toast `tstConfirmacionExceso` con `MSG-FIJ-736` conteniendo el código de la solicitud y refresca la grilla.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Manejo transparente de confirmación con diálogo modal de alerta ante bloqueos de arquitectura.
* **Manejo de Estado Reactivo:** Control de estados de petición mediante Angular Signal `isProcessingSignal`.
* **Flujo de Interacción:**
  1. El gestor confirma la edición de la PTR en el modal de `HU-FIJ-247`.
  2. El backend evalúa la fase del Itemplan:
     - **Caso A (Obra Temprana):** Persiste los montos, genera la Solicitud de Exceso en estado tramitable, registra auditoría en `log_planobra` y retorna HTTP 200 con el código de exceso (`MSG-FIJ-736`). El frontend cierra el modal y muestra la notificación exitosa.
     - **Caso B (Obra Cerrada / Bloqueo Anti-Orfandad):** El backend rechaza la transacción con HTTP 409. El frontend intercepta el error y despliega `mdlBloqueoAntiOrfandad` con `MSG-FIJ-737`, impidiendo la creación de excesos huérfanos.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-248 @smoke @happy_path
Escenario: Guardado exitoso de PTR y disparo de Solicitud de Exceso en obra temprana
  Dado que el gestor confirmó la edición de una PTR vinculada a un Itemplan en estado "En Obra"
  Cuando el microservicio procesa la transacción de guardado
  Entonces valida que el estado de la obra pertenece a una fase temprana elegible
  Y actualiza los importes de Mano de Obra y Materiales de la PTR
  Y genera de forma automática una Solicitud de Exceso en "solicitud_exceso"
  Y registra la bitácora transaccional en "log_planobra" con el archivo adjunto y comentario
  Y retorna el mensaje de éxito "MSG-FIJ-736" indicando el código unívoco del exceso generado
  Y la solicitud queda disponible para tramitación en la Bandeja de Excesos.

@HU-FIJ-248 @negative @poka_yoke_orphan
Escenario: Salvaguarda To-Be: Bloqueo tajante de edición y exceso sobre obras cerradas
  Dado que una orden pertenece a un Itemplan que alcanzó el estado "Terminado", "En Certificación" o "Certificado"
  Cuando el gestor intenta procesar una modificación sobre la PTR
  Entonces el sistema activa la salvaguarda arquitectural anti-orfandad bajo la regla RN-FIJ-017
  Y rechaza la transacción con código HTTP 409 Conflict
  Y presenta la alerta de bloqueo "MSG-FIJ-737"
  Y no genera ninguna Solicitud de Exceso ni modifica los importes de la PTR
  Y previene la desincronización contable y financiera con SAP ERP.

@HU-FIJ-248 @negative @security
Escenario: Intento no autorizado de disparo de excesos
  Dado que un usuario sin el scope "fija:po_rechazadas:write" intenta invocar el endpoint de guardado con exceso
  Cuando envía la petición
  Entonces el backend responde con error HTTP 403 Forbidden
  Y muestra la notificación de seguridad "MSG-FIJ-731".
```\n