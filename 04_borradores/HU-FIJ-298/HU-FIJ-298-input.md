---
id: "HU-FIJ-298"
title: "Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-037"
  - "HU-FIJ-297"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-018"
  - "RN-FIJ-026"
legacy_reference:
  route: "/getBandejaValidCotizacion"
  permission_db_id: 187
  endpoint: "controllers/cf_cotizacion/C_bandeja_validacion_cotizacion.php::confirmarRechazarCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Critical"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-298`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-298` (✅ Entregado)
* **Título de la Historia:** Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Bandeja Validación Cotización Sisegos (`CONFIRMAR COTIZACIÓN`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ejecutar desde la columna `ACCIÓN` de `CONFIRMAR COTIZACIÓN` uno de los dos dictámenes excluyentes sobre un Sisego en `PDT CONFIRMACIÓN`: (1) **Confirmar / Aprobar** mediante el diálogo `"¿Está seguro de realizar esta acción?"` / `"Al aceptar se enviará la cotización a sisego web."` para remitir la trama a Web Smart y actualizar el flujo a `PDT APROBACIÓN` (`Aprobado en Bandeja de Confirmación` + `FECHA ENVIO COTIZACIÓN`), o (2) **Rechazar** mediante el diálogo `"Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."` ingresando una **`Observación`** obligatoria para ejecutar un **rollback** controlado hacia `PDT COTIZACIÓN` en la *Bandeja Cotización Individual* (✅ Entregado)
* **Valor / Beneficio (Para):** Asegurar que solo cotizaciones previamente auditadas y aprobadas por Integratel se transmitan a Web Smart con atomicidad transaccional, y permitir que toda cotización observada retorne ágilmente a la EECC con el sustento exacto sin truncar ni cancelar definitivamente el flujo de la obra (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` (Operador Principal), `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Exclusión Mandatoria (`SOD-FIJ-001`):** Acceso denegado a perfiles EECC.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_sisego:validate`.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (identidad del Gestor TDP estampada en la auditoría del dictamen).
* **Comportamiento en Frontend (Angular 18+):** Los botones `btnConfirmarAprobar` y `btnRechazar` se habilitan exclusivamente con `*hasPermission="'fija:cotizacion_sisego:validate'"`. En `mdlRechazarCotizacion`, `btnAceptarRechazo` valida de forma reactiva que `txtObservacionRechazo` contenga texto no vacío antes de invocar al backend.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `POST /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/confirmar` y `POST /api/v1/fija/cotizaciones-sisego/validacion/{codigoCl}/rechazar` protegidos con `@PreAuthorize("hasAuthority('SCOPE_fija:cotizacion_sisego:validate') and authentication.token.claims['custom:tipo_actor'] == 'TDP'")`. Ante fallo de Web Smart en la confirmación, ejecuta reversión transaccional preservando `PDT CONFIRMACIÓN` (`MSG-FIJ-795`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Esta capacidad materializa la compuerta vinculante de validación interna de Integratel antes de **Web Smart** (`sisego web`). La confirmación transmite la propuesta validada hacia Web Smart; el rechazo **no cancela ni trunca definitivamente la obra**, sino que funciona como un **rollback controlado** que devuelve el Sisego al estado **`PDT COTIZACIÓN`** para que la EECC lo recotice corrigiendo la observación registrada. (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP revisó el expediente en la grilla `CONFIRMAR COTIZACIÓN` (`HU-FIJ-037`) y auditó los 29 campos del modal `DETALLE COTIZACIÓN` y los adjuntos `.zip` (`HU-FIJ-297`). (✅ Entregado)
* **Paso posterior en la operación:**
  * **Tras Confirmar / Aprobar:** El expediente sale de `CONFIRMAR COTIZACIÓN`, pasa a **`PDT APROBACIÓN`** en `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`) con `BAND. CONFIRMACIÓN = Aprobado en Bandeja de Confirmación`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` actualizados, y queda a la espera del dictamen final de **Web Smart** (`Aprobado` con generación de `ItemPlan` o `Rechazado`).
  * **Tras Rechazar (Rollback):** El expediente sale de `CONFIRMAR COTIZACIÓN` y retorna a **`PDT COTIZACIÓN`** en `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`) con `BAND. CONFIRMACIÓN = Rechazado en Bandeja de Confirmación`, reactivando la edición para la EECC y exhibiendo usuario, fecha y `Observación` del Gestor TDP en la columna `ACCIÓN`. (✅ Entregado)
* **Premisas de Estado:**
  * El Sisego debe encontrarse vigente en estado **`PDT CONFIRMACIÓN`**.
  * Para rechazar es obligatorio completar el campo **`Observación`** con texto no vacío (`RN-FIJ-026`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta general de la bandeja y filtros superiores (cubierta en `HU-FIJ-037`).
  * La lectura de `DETALLE COTIZACIÓN` y descarga `.zip` (cubierta en `HU-FIJ-297`).
  * La recepción asíncrona del dictamen final proveniente de Web Smart (`Aprobado` / `Rechazado`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Diálogo de Validación — Aprobación | [Mensaje validación - aprobación.png](assets/Mensaje%20validaci%C3%B3n%20-%20aprobaci%C3%B3n.png) | Corrobora el diálogo `mdlConfirmarEnvioWebSmart` con título `"¿Está seguro de realizar esta acción?"`, mensaje `"Al aceptar se enviará la cotización a sisego web."` y botones `"Aceptar"` y `"Cerrar"`. |
| Diálogo de Éxito — Aprobación | [Mensaje de confirmación - aprobación.png](assets/Mensaje%20de%20confirmaci%C3%B3n%20-%20aprobaci%C3%B3n.png) | Corrobora el modal de resultado exitoso `mdlResultadoDictamen` tras aprobar: título As-Is `"Se aprobó correctamente"`, subtítulo `"correcto"`, botón `"OK"` y recarga automática de la grilla removiendo la fila confirmada. |
| Diálogo de Validación — Rechazo | [Mensaje validación - rechazo.png](assets/Mensaje%20validaci%C3%B3n%20-%20rechazo.png) | Corrobora el diálogo `mdlRechazarCotizacion` con título `"¿Está seguro de realizar esta acción?"`, mensaje literal As-Is `"Al aceptar volverá al estado PDTE COTIZACIÓN, si está seguro, ingrese la observación y acepte."`, campo editable `Observación` (ej. `pruebas dev`) y botones `"Aceptar"` y `"Cerrar"`. |
| Diálogo de Éxito — Rechazo | [Mensaje de confirmación - rechazo.png](assets/Mensaje%20de%20confirmaci%C3%B3n%20-%20rechazo.png) | Corrobora el modal de resultado exitoso `mdlResultadoDictamen` tras rechazar: título As-Is `"Se rechazó correctamente"`, subtítulo `"correcto"`, botón `"OK"` y recarga automática de la grilla retirando la fila devuelta. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `spn`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnConfirmarAprobar` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de confirmación/aprobación en fila de la grilla (`onClick`). | Abre `mdlConfirmarEnvioWebSmart` pasando el `CÓDIGO` seleccionado. | ✅ Entregado |
| `mdlConfirmarEnvioWebSmart` | Modal de Confirmación | Sí | Diálogo de confirmación de envío hacia Web Smart. | Muestra título literal **`"¿Está seguro de realizar esta acción?"`** y mensaje literal **`"Al aceptar se enviará la cotización a sisego web."`**. | ✅ Entregado |
| `btnAceptarConfirmacion` | Botón de Confirmación | Sí | Rotulado **`"Aceptar"`** (`onClick`). | Deshabilita botones mostrando `spnProcesandoDictamen`, ejecuta transmisión a Web Smart y, ante éxito, cierra el diálogo de confirmación, abre `mdlResultadoDictamen` (`MSG-FIJ-796`, en As-Is `"Se aprobó correctamente"` / `"correcto"`) y recarga la grilla retirando la fila procesada. | ✅ Entregado |
| `btnCerrarConfirmacion` | Botón de Descarte | Sí | Rotulado **`"Cerrar"`** (`onClick`). | Cierra `mdlConfirmarEnvioWebSmart` sin transmitir a Web Smart ni cambiar el estado `PDT CONFIRMACIÓN`. | ✅ Entregado |
| `btnRechazar` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de rechazo/rollback en fila de la grilla (`onClick`). | Abre `mdlRechazarCotizacion` inicializando `frmRechazoCotizacion`. | ✅ Entregado |
| `mdlRechazarCotizacion` | Modal de Rechazo | Sí | Diálogo de rollback a `PDT COTIZACIÓN` con captura obligatoria de sustento. | Muestra título literal **`"¿Está seguro de realizar esta acción?"`** y mensaje literal As-Is **`"Al aceptar volverá al estado PDTE COTIZACIÓN, si está seguro, ingrese la observación y acepte."`** *(en To-Be normalizar `PDTE COTIZACIÓN` a `PDT COTIZACIÓN`)*. | ✅ Entregado |
| `frmRechazoCotizacion` | Formulario Reactivo | Sí | Agrupa `txtObservacionRechazo` y valida obligatoriedad antes del envío (`onSubmit`). | Impide envío si la observación está vacía o compuesta únicamente por espacios. | ✅ Entregado |
| `txtObservacionRechazo` | Área de Texto (`textarea`) | Sí | Campo literal **`Observación`** (`onInput` / `onBlur`, ej. `pruebas dev`). | Obligatorio (`Validators.required`, trim no vacío). Al dejarlo vacío e intentar aceptar despliega alerta `MSG-FIJ-794`. | ✅ Entregado |
| `btnAceptarRechazo` | Botón de Confirmación | Sí | Rotulado **`"Aceptar"`** (`onClick`). | Valida `txtObservacionRechazo`, muestra `spnProcesandoDictamen`, ejecuta rollback a `PDT COTIZACIÓN`, cierra el diálogo de rechazo, abre `mdlResultadoDictamen` (`MSG-FIJ-797`, en As-Is `"Se rechazó correctamente"` / `"correcto"`) y recarga la grilla retirando la fila de la cola. | ✅ Entregado |
| `btnCerrarRechazo` | Botón de Descarte | Sí | Rotulado **`"Cerrar"`** (`onClick`). | Descarta lo digitado en `txtObservacionRechazo` y cierra `mdlRechazarCotizacion` sin alterar el estado del expediente. | ✅ Entregado |
| `mdlResultadoDictamen` | Modal de Resultado Exitoso | Sí | Diálogo posterior al dictamen (aprobación o rechazo). | En As-Is muestra título `"Se aprobó correctamente"` o `"Se rechazó correctamente"` con subtítulo `"correcto"`; en To-Be estandariza el texto descriptivo (`MSG-FIJ-796` / `MSG-FIJ-797`) con el código `CL` afectado. | ✅ Entregado |
| `btnOkResultadoDictamen` | Botón de Cierre de Resultado | Sí | Rotulado **`"OK"`** (`onClick`). | Cierra `mdlResultadoDictamen` devolviendo el foco a la grilla ya actualizada. | ✅ Entregado |
| `spnProcesandoDictamen` | Spinner de Carga | No | Indicador de procesamiento durante la confirmación (Web Smart) o rollback. | Bloquea dobles envíos mientras el servidor completa la transacción. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Muestra confirmación o bloqueo de negocio/integración. | Despliega `MSG-FIJ-791`, `MSG-FIJ-792`, `MSG-FIJ-794`, `MSG-FIJ-795`, `MSG-FIJ-796` o `MSG-FIJ-797`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC y Auditoría de Dictamen | Exige scope `fija:cotizacion_sisego:validate` y registra inmutablemente el usuario Gestor TDP, fecha/hora y acción ejecutada. | Seguridad / Auditoría |
| `RN-GLO-002` | Segregación de Funciones (`SOD-FIJ-001`) | Operación restringida exclusivamente a perfiles TDP (`custom:tipo_actor == "TDP"`). | Seguridad / SoD |
| `RN-FIJ-001` | Transiciones de Estado (`PDT APROBACIÓN` vs. Rollback `PDT COTIZACIÓN`) | Confirmar transiciona `PDT CONFIRMACIÓN` → `PDT APROBACIÓN` (`Aprobado en Bandeja de Confirmación` + actualización de `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`); rechazar realiza rollback `PDT CONFIRMACIÓN` → `PDT COTIZACIÓN` (`Rechazado en Bandeja de Confirmación`) sin cancelar la obra. | Transición |
| `RN-FIJ-002` | Compuerta Obligatoria Previa a Web Smart | Toda cotización confirmada aquí queda habilitada formalmente para transmisión hacia Web Smart (`sisego web`). | Negocio |
| `RN-FIJ-013` | Transmisión Síncrona hacia Web Smart | Al pulsar `"Aceptar"` en `mdlConfirmarEnvioWebSmart`, el backend envía la trama confirmada a **Web Smart** (`sisego web`). | Integración |
| `RN-FIJ-018` | Atomicidad / Reversión ante Fallo de Web Smart | Si Web Smart responde con error o timeout, la transacción local ejecuta rollback inmediato preservando `PDT CONFIRMACIÓN` y notificando `MSG-FIJ-795`. | Integridad / Bloqueante |
| `RN-FIJ-026` | Observación Obligatoria en Rollback por Rechazo | No se permite confirmar un rechazo sin texto válido en `Observación` (`MSG-FIJ-794`); el texto guardado se muestra en la columna `ACCIÓN` de `COTIZACIÓN INDIVIDUAL` junto con usuario y fecha del Gestor TDP. | Bloqueante / Auditoría |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Éxito (Modal `mdlResultadoDictamen` con botón `"OK"`):**
  * `MSG-FIJ-796`: `"Cotización confirmada y enviada exitosamente a sisego web."` *(Referencia As-Is corroborada: título `"Se aprobó correctamente"` / subtítulo `"correcto"`; en To-Be estandarizar con `MSG-FIJ-796` y código `CL`).*
  * `MSG-FIJ-797`: `"Cotización rechazada: el registro retornó al estado PDT COTIZACIÓN con la observación registrada."` *(Referencia As-Is corroborada: título `"Se rechazó correctamente"` / subtítulo `"correcto"`; en To-Be estandarizar con `MSG-FIJ-797` y código `CL`).*
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-791`: `"Su sesión ha caducado. Ingrese nuevamente para continuar."`
  * `MSG-FIJ-792`: `"Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos."`
  * `MSG-FIJ-794`: `"Debe ingresar una observación obligatoria para rechazar y devolver la cotización a PDT COTIZACIÓN."`
  * `MSG-FIJ-795`: `"Error al enviar la cotización a sisego web (Web Smart). La operación no se completó."`
* **Textos Literales de Diálogos de Confirmación:**
  * Confirmación Web Smart: `"¿Está seguro de realizar esta acción?"` / `"Al aceptar se enviará la cotización a sisego web."`
  * Rechazo (Rollback): `"¿Está seguro de realizar esta acción?"` / As-Is: `"Al aceptar volverá al estado PDTE COTIZACIÓN, si está seguro, ingrese la observación y acepte."` *(To-Be normalizado: `PDT COTIZACIÓN`)*.

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de textos y flujos.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlConfirmarEnvioWebSmart` (`btnAceptarConfirmacion`, `btnCerrarConfirmacion`):**
  * *Función Operativa:* Solicita confirmación explícita al Gestor TDP antes de enviar la cotización hacia **Web Smart** (`sisego web`).
  * *Evento / Acción Disparadora:* `onClick` en `btnConfirmarAprobar` abre el modal; `onClick` en `btnAceptarConfirmacion` dispara el envío transaccional y actualización de estado; `onClick` en `btnCerrarConfirmacion` cancela.
  * *Validación y Reglas Asociadas:* Garantiza atomicidad con Web Smart (`RN-FIJ-018`) evitando que el registro pase a `PDT APROBACIÓN` si el envío externo falla.
  * *Feedback Visual al Usuario:* Spinner `spnProcesandoDictamen`, diálogo de resultado exitoso `mdlResultadoDictamen` (`MSG-FIJ-796` con botón `"OK"`, reemplazando el texto genérico As-Is `"Se aprobó correctamente"` / `"correcto"`) o notificación `MSG-FIJ-795` (error con rollback), y recarga automática de la grilla removiendo la fila tras el éxito.
* **`mdlRechazarCotizacion` (`frmRechazoCotizacion`, `txtObservacionRechazo`, `btnAceptarRechazo`, `btnCerrarRechazo`):**
  * *Función Operativa:* Captura obligatoriamente la observación sustentatoria del Gestor TDP para ejecutar el rollback controlado del Sisego hacia `PDT COTIZACIÓN`.
  * *Evento / Acción Disparadora:* `onClick` en `btnRechazar` abre el modal; `onInput` valida contenido no vacío en `txtObservacionRechazo`; `onClick` en `btnAceptarRechazo` ejecuta el rollback; `onClick` en `btnCerrarRechazo` descarta.
  * *Validación y Reglas Asociadas:* Bloquea envío con observación vacía (`MSG-FIJ-794`); garantiza que el registro no se cancele, sino que retorne a `PDT COTIZACIÓN` en `COTIZACIÓN INDIVIDUAL` (`RN-FIJ-026`).
  * *Feedback Visual al Usuario:* Alerta de validación inline si `txtObservacionRechazo` está vacío, diálogo de resultado exitoso `mdlResultadoDictamen` (`MSG-FIJ-797` con botón `"OK"`, reemplazando el texto genérico As-Is `"Se rechazó correctamente"` / `"correcto"`) y recarga inmediata de la grilla retirando la fila de `CONFIRMAR COTIZACIÓN`.
* **`mdlResultadoDictamen` (`btnOkResultadoDictamen`):**
  * *Función Operativa:* Confirma formalmente al Gestor TDP que el dictamen (aprobación hacia Web Smart o rechazo/rollback) fue persistido con éxito.
  * *Evento / Acción Disparadora:* Se abre automáticamente tras respuesta HTTP `200` de confirmación o rechazo; `onClick` en `btnOkResultadoDictamen` (`"OK"`) cierra el diálogo y mantiene visible la grilla actualizada.
  * *Validación y Reglas Asociadas:* Preserva los criterios de filtro y paginación activos en la consola To-Be sin reiniciar el selector de registros (mejora sobre el reinicio de etiqueta observado en As-Is).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Dos diálogos modales dedicados (`MatDialog`) con cabecera de alerta, texto normativo literal, área de texto `txtObservacionRechazo` (en rechazo) y pie con botones `"Aceptar"` y `"Cerrar"`.
* **Manejo de Estado Reactivo:** `FormGroup` para validación instantánea de `txtObservacionRechazo`, Angular Signals para estado de envío (`spnProcesandoDictamen`) y sincronización reactiva de la tabla padre (`HU-FIJ-037`) removiendo la fila procesada sin recargar toda la página.
* **Flujo de Interacción:** Tras auditar el expediente, el Gestor TDP elige `btnConfirmarAprobar` (confirma `"Aceptar"` para remitir a Web Smart y pasar a `PDT APROBACIÓN`) o `btnRechazar` (ingresa `Observación` y pulsa `"Aceptar"` para devolver a `PDT COTIZACIÓN` en `COTIZACIÓN INDIVIDUAL`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-298 @smoke @happy_path
Escenario: Confirmación exitosa de cotización y envío síncrono hacia Web Smart
  Dado que el Gestor TDP con scope "fija:cotizacion_sisego:validate" visualiza la cotización "CL-441180" en estado "PDT CONFIRMACIÓN"
  Cuando pulsa "btnConfirmarAprobar", visualiza "¿Está seguro de realizar esta acción?" y "Al aceptar se enviará la cotización a sisego web." y pulsa "btnAceptarConfirmacion" ("Aceptar")
  Entonces el backend transmite la cotización a Web Smart ("sisego web") exitosamente
  Y actualiza el estado a "PDT APROBACIÓN", marca "BAND. CONFIRMACIÓN" como "Aprobado en Bandeja de Confirmación" y actualiza "FECHA ENVIO COTIZACIÓN" y "USUARIO ENVIO COTIZACIÓN"
  Y despliega el diálogo de resultado exitoso "mdlResultadoDictamen" con "MSG-FIJ-796" y botón "OK", removiendo la fila de la grilla de "CONFIRMAR COTIZACIÓN".

@HU-FIJ-298 @happy_path @rollback
Escenario: Rechazo exitoso con observación obligatoria y rollback a PDT COTIZACIÓN
  Dado que el Gestor TDP pulsa "btnRechazar" sobre la cotización "CL-441180"
  Cuando visualiza el texto "Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."
  Y registra una observación válida en "txtObservacionRechazo" y pulsa "btnAceptarRechazo" ("Aceptar")
  Entonces el sistema ejecuta rollback devolviendo la cotización a estado "PDT COTIZACIÓN" sin cancelar la obra
  Y actualiza "BAND. CONFIRMACIÓN" a "Rechazado en Bandeja de Confirmación" dejando visible usuario, fecha y observación para la EECC en "COTIZACIÓN INDIVIDUAL"
  Y muestra el diálogo de resultado exitoso "mdlResultadoDictamen" con "MSG-FIJ-797" y botón "OK", retirando la fila de la cola de confirmación.

@HU-FIJ-298 @negative @validation
Escenario: Bloqueo de rechazo cuando el campo Observación se encuentra vacío
  Dado que el Gestor TDP abrió "mdlRechazarCotizacion" sobre "CL-441180"
  Cuando deja vacío "txtObservacionRechazo" y pulsa "btnAceptarRechazo" ("Aceptar")
  Entonces el sistema bloquea el envío y muestra el mensaje "MSG-FIJ-794"
  Y mantiene la cotización en estado "PDT CONFIRMACIÓN".

@HU-FIJ-298 @negative @business_rule
Escenario: Reversión transaccional (rollback local) cuando falla la comunicación con Web Smart
  Dado que el Gestor TDP confirma "btnAceptarConfirmacion" sobre "CL-441180"
  Cuando la plataforma externa Web Smart ("sisego web") responde con error o tiempo de espera agotado
  Entonces el backend revierte la transacción local preservando intacto el estado "PDT CONFIRMACIÓN"
  Y despliega "MSG-FIJ-795" sin remover el registro de la bandeja.

@HU-FIJ-298 @alternative @cancel
Escenario: Cierre de los modales de confirmación o rechazo preservando estado PDT CONFIRMACIÓN
  Dado que el Gestor TDP abrió "mdlConfirmarEnvioWebSmart" o "mdlRechazarCotizacion"
  Cuando presiona el botón "Cerrar" ("btnCerrarConfirmacion" o "btnCerrarRechazo")
  Entonces el modal se cierra sin enviar tramas ni registrar cambios en servidor
  Y el expediente permanece inalterado en estado "PDT CONFIRMACIÓN".
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] Evidencias visuales As-Is contrastadas y enlazadas de forma estrictamente relativa en la Sección 2.1; diseño funcional To-Be descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `spn`, `frm`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-298` en estado `Draft`.
