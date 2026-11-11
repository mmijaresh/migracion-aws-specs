---
id: HU-FIJ-242
title: "Especificación Funcional: Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-242 — Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_REDES_JEFE`, `CALIDAD_JEFE`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Seleccionar una cotización con inconsistencias técnicas o sobrecostos en la grilla de la bandeja de aprobación de Planta Interna (`/aprobInterna`) mediante el botón "Validación" (ícono check), presionar el botón "Rechazar" en el modal "SELECCIONAR UNA OPCIÓN", el cual abre directamente un modal de confirmación emergente ("¿Desea rechazar la cotizacion?") con botones [SI] y [NO] sin requerir motivos ni comentarios, y confirmar el rechazo pulsando "SI",
* **Para:** Desestimar de forma ágil y oportuna propuestas económicas con observaciones técnicas o sobrecostos, devolviendo el expediente de manera automática e inmediata a la Bandeja de Cotización de la empresa colaboradora (EECC) para su reformulación, salvaguardando la disciplina presupuestal y previniendo cobros indebidos en el Hito 9.3 de Planta Interna.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el ciclo de vida de Planta Interna ([planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md)), tras la auditoría analítica de partidas en el modal de cotización ([HU-FIJ-240](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-240/HU-FIJ-240-funcional.md)), el Gestor de Integratel evalúa la razonabilidad técnica y económica de la propuesta formulada por la empresa colaboradora.

Cuando el gestor detecta sobrecostos de mano de obra, actividades o partidas que no aplican al alcance de Planta Interna (PIN), metrados sobredimensionados respecto a las dimensiones físicas del MDF o sala técnica, o kits de materiales incompatibles, debe contar con un mecanismo ágil, directo y resolutivo para desaprobar la cotización.

Este procedimiento de desaprobación no suspende la obra de manera definitiva, sino que la retorna de forma automatizada al hito de formulación técnica ([bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md)) para que la contrata revise las partidas y remita una nueva propuesta económica subsanada.

### 2.1 Disposición Visual de los Modales de Dictamen y Confirmación (Wireframes Conceptuales Markdown)

#### A. Modal de Selección de Opción (`mdlSeleccionarOpcion` - Evidencia `assets/Validación.png`)
```text
+------------------------------------------------------------------------------------------------------------------------------------------+
| [VENTANA MODAL: SELECCIONAR UNA OPCIÓN] (mdlSeleccionarOpcion)                                                                           |
+------------------------------------------------------------------------------------------------------------------------------------------+
| CABECERA DEL MODAL (Banner Azul Corporativo):                                                                                            |
| SELECCIONAR UNA OPCIÓN                                                                                                                   |
+------------------------------------------------------------------------------------------------------------------------------------------+
| CUERPO CON BOTONES RESOLUTIVOS:                                                                                                          |
|                                                                                                                                          |
|        [ Aprobar ]                        [ Rechazar ]                        [ Cancelar ]                                               |
|        (#btnAprobar - Deriva a HU-241)    (#btnRechazar - Abre confirmación)  (#btnCancelarModal)                                        |
|                                                                                                                                          |
+------------------------------------------------------------------------------------------------------------------------------------------+
```

#### B. Modal de Confirmación de Rechazo (`mdlConfirmacionRechazo` - Evidencia `assets/Rechazar.png`)
```text
+------------------------------------------------------------------------------------------------------------------------------------------+
| [DIÁLOGO MODAL: CONFIRMACIÓN DE RECHAZO] (mdlConfirmacionRechazo)                                                                        |
+------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                          |
|                                                  ( ? )  [Ícono Circular Azul de Pregunta]                                                |
|                                                                                                                                          |
|                                              Desea rechazar la cotizacion?                                                               |
|                                         Asegurese de validar la informacion!                                                             |
|                                                                                                                                          |
|                                         [ SI ]                     [ NO ]                                                                |
|                                (#btnConfirmarRechazoSi)     (#btnConfirmarRechazoNo)                                                     |
|                                                                                                                                          |
+------------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Matriz de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `btnValidacion` | Botón de Ícono | Sí | Botón de check en columna Acción de `tblCotizacionesPin`. Formalizado en To-Be como **"Validación"** (As-Is: 'Aprobación'). Dispara `onClick`. | Abre el diálogo modal `mdlSeleccionarOpcion` para la cotización seleccionada. |
| `mdlSeleccionarOpcion` | Modal Emergente | Sí | Ventana modal de cabecera azul con título **"SELECCIONAR UNA OPCIÓN"** (`assets/Validación.png`). | Presenta backdrop bloqueante y despliega 3 botones: `btnAprobar`, `btnRechazar` y `btnCancelarModal`. |
| `btnRechazar` | Botón de Acción (Coral/Rojo) | Sí | Activa la vía resolutiva "Rechazar". Dispara `onClick`. | Abre directamente el diálogo de confirmación `mdlConfirmacionRechazo`. |
| `mdlConfirmacionRechazo` | Diálogo Modal de Confirmación | Sí | Ventana de confirmación con ícono circular `?`, título *"¿Desea rechazar la cotizacion?"* y advertencia *"Asegurese de validar la informacion!"* (`assets/Rechazar.png`). | **No incluye campos de motivos ni comentarios/observaciones.** Despliega exclusivamente los botones de decisión `[SI]` y `[NO]`. |
| `btnConfirmarRechazoSi` | Botón de Acción Principal (Azul) | Sí | Confirma el rechazo inmediato ("SI"). Dispara `onClick`. | Bloquea controles, activa `spnProcesandoRechazo`, desestima la cotización, devuelve la obra a la Bandeja de Cotización de la EECC (sin notificar a la contrata) y muestra en sesión `MSG-FIJ-717`. |
| `btnConfirmarRechazoNo` | Botón Secundario (Gris) | Sí | Cancela la confirmación de rechazo ("NO"). Dispara `onClick`. | Cierra `mdlConfirmacionRechazo` y retorna al diálogo `mdlSeleccionarOpcion`. |
| `btnCancelarModal` | Botón Secundario | Sí | Cancela la operación y cierra el modal de opciones. Dispara `onClick`. | Cierra `mdlSeleccionarOpcion` y restituye el foco a la grilla principal sin modificar el expediente. |
| `spnProcesandoRechazo` | Indicador de Espera (Spinner) | No | Indicador visual de procesamiento transaccional en curso. | Se muestra activo superpuesto deshabilitando botones para evitar envíos concurrentes. |
| `tstNotificacionRechazo` | Notificación Flotante (Toast) | Sí | Alerta flotante de confirmación en pantalla para el gestor en sesión tras respuesta HTTP 200. | Despliega únicamente al operador el mensaje oficial `MSG-FIJ-717` (sin emitir notificaciones a la EECC; la contrata consulta el estado en su bandeja). |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Funciones SoD):**
  * El dictamen de rechazo está reservado con carácter estricto a los 14 perfiles técnicos de Telefónica del Perú (TDP) autorizados con el Permiso DB ID 59 (`Bandeja Aprobación - PIN`) y provistos del scope OAuth2 `fija:aprobacion_pin:write`.
  * Queda terminantemente prohibido el acceso a perfiles de contratas colaboradoras EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [127] y `DESPLIEGUE_REDES_CONTRATAS` [107]). La empresa contratista formula la propuesta económica pero no puede fiscalizarla ni dictaminarla.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):**
  * Toda desaprobación debe asentar un registro inmutable en la bitácora transaccional (`log_planobra`), capturando: código de Itemplan, identificador del usuario gestor, estampa de tiempo en formato UTC y la conservación del estado `DISEÑO` tras la devolución de la cotización.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):**
  * La cotización objeto del dictamen debe pertenecer a un Itemplan existente en el maestro de obras de Red Fija y encontrarse en estado canónico `DISEÑO` (`ID 2`) con cotización/PTR pendiente de dictamen. Si la cotización ya fue dictaminada o su estado varió concurrentemente, el sistema bloquea la operación.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):**
  * Al desestimarse la cotización, el flujo operativo retorna directamente a la Bandeja de Cotización Planta Interna de la empresa colaboradora asignada (`bandeja_cotizacion_pin.md`). No se requiere anular el Itemplan ni reiniciar la fase previa de diseño, habilitando a la EECC la edición directa para el ajuste de partidas y posterior reenvío.

### 3.2 Mensajería Oficial del Sistema (SSOT)

* **`MSG-FIJ-717` (Mensaje Informativo de Confirmación):**
  * `"La cotización ha sido rechazada y devuelta a la Bandeja de Cotización de la EECC."`
  * Desplegado tras la ejecución exitosa de la mutación transaccional. Informa formalmente al gestor el retorno del expediente a la bandeja de la contrata.
* **`MSG-FIJ-711` (Mensaje de Bloqueo por Violación de SoD / Perfil No Autorizado):**
  * `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."`
  * Retornado ante intentos de invocación por usuarios de contratas colaboradoras o perfiles sin atribución técnica de dictamen.
* **`MSG-FIJ-691` (Mensaje de Autenticación Caducada):**
  * `"Su sesión ha expirado, ingrese nuevamente al sistema."`
  * Disparado ante expiración o invalidación del token JWT de sesión.
* **`MSG-FIJ-692` (Mensaje de Autorización Insuficiente):**
  * `"Acceso denegado: No cuenta con el permiso requerido para esta acción."`
  * Retornado cuando el token carece del scope específico `fija:aprobacion_pin:write`.

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

El siguiente diagrama modela el ciclo completo del dictamen de rechazo, desde la apertura del diálogo modal hasta la recepción de la cotización devuelta en la bandeja de la empresa colaboradora:

```mermaid
flowchart TD
    start(["🟢 Inicio: Gestor TDP audita cotización en /aprobInterna"]) --> click_btn["Clic en botón 'Validación' [✔] en columna Acción (btnValidacion)"]
    
    click_btn --> open_modal["Sistema despliega modal 'SELECCIONAR UNA OPCIÓN' (mdlSeleccionarOpcion)"]
    open_modal --> select_option{"¿Qué opción selecciona el Gestor?"}
    
    select_option -->|"Botón 'Rechazar'"| click_rechazar["Gestor presiona botón 'Rechazar' (btnRechazar)"]
    click_rechazar --> open_conf["Sistema despliega directamente diálogo de confirmación (mdlConfirmacionRechazo): '¿Desea rechazar la cotizacion? Asegurese de validar la informacion!' [SI] [NO]"]
    
    open_conf --> click_confirm{"¿Confirma el Gestor?"}
    click_confirm -->|"Clic en 'SI'"| show_spinner["Sistema activa spinner (spnProcesandoRechazo) y bloquea botones"]
    
    show_spinner --> send_mutation["Invocar POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen con payload {'accion': 'RECHAZAR'}"]
    
    send_mutation --> check_security{"¿Token válido y scope fija:aprobacion_pin:write?"}
    check_security -->|"No / Contrata SoD"| throw_403["🔴 Error 403: MSG-FIJ-711 - Bloqueo de seguridad"]
    throw_403 --> end_err(["🔴 Fin: Intento rechazado por SoD"])
    
    check_security -->|"Sí"| process_backend["Microservicio procesa el rechazo atómico"]
    process_backend --> write_audit["Asentar estampa de tiempo, usuario y reversión en log_planobra"]
    write_audit --> emit_kafka["Emitir evento asíncrono CotizacionRechazadaEvent a Apache Kafka"]
    emit_kafka --> return_200["Retornar HTTP 200 OK con mensaje MSG-FIJ-717"]
    
    return_200 --> close_modals["Cerrar modales mdlConfirmacionRechazo y mdlSeleccionarOpcion"]
    close_modals --> show_toast["Presentar toast (tstNotificacionRechazo) con MSG-FIJ-717"]
    show_toast --> remove_row["Remover reactivamente la cotización de tblCotizacionesPin"]
    
    remove_row --> eecc_bandeja["🔄 Retorno a Bandeja de Cotización PIN (sin notificación automática a EECC)"]
    eecc_bandeja --> eecc_editable["Contrata colaboradora consulta su bandeja en plataforma y visualiza la obra editable"]
    eecc_editable --> end_ok(["🟠 Fin: Cotización lista para reajuste técnico por la EECC"])
    
    click_confirm -->|"Clic en 'NO'"| open_modal
    
    select_option -->|"Botón 'Aprobar'"| deriv_aprobar["Deriva a flujo de aprobación (HU-FIJ-241)"]
    select_option -->|"Botón 'Cancelar'"| click_cancel["Gestor presiona 'Cancelar' (btnCancelarModal)"]
    click_cancel --> close_no_change["Cerrar modal sin persistencia"]
    close_no_change --> end_cancel(["⚪ Fin: Obra permanece sin modificaciones en grilla"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Dinámica Reactiva del Modal de Rechazo Directo

* **Comportamiento As-Is Legado:** En el sistema anterior, al presionar "Rechazar" se abría un diálogo con un mensaje de alerta directa de confirmación ("¿Desea rechazar la cotizacion? Asegurese de validar la informacion! [SI] [NO]"), sin campos de formulario de motivos ni comentarios.
* **Directiva To-Be Homologada (Angular 18+):**
  * Al hacer clic en el botón `btnValidacion` en la grilla principal, se abre el diálogo modal `mdlSeleccionarOpcion` ("SELECCIONAR UNA OPCIÓN").
  * Al pulsar el botón "Rechazar" (`btnRechazar`), se despliega directamente el diálogo modal de confirmación `mdlConfirmacionRechazo` con ícono circular `?`, título *"¿Desea rechazar la cotizacion?"*, advertencia *"Asegurese de validar la informacion!"* y los botones binarios `[SI]` y `[NO]`.
  * No existen campos obligatorios u opcionales de captura de texto ni selectores de motivos.
  * Al hacer clic en "SI" (`btnConfirmarRechazoSi`), se emite la petición transaccional hacia el backend, se muestra el spinner `spnProcesandoRechazo`, se cierran los diálogos, se presenta únicamente al gestor en sesión el toast `tstNotificacionRechazo` (`MSG-FIJ-717`) y se retira la fila de la grilla (sin emitir notificación a la EECC).
  * Al hacer clic en "NO" (`btnConfirmarRechazoNo`), se cierra el diálogo de confirmación y se retorna al diálogo `mdlSeleccionarOpcion`.

### 5.2 Normalización del Retorno a la Bandeja de Cotización de la EECC

Una vez confirmado el dictamen de desaprobación:
1. El expediente desaparece de la bandeja de aprobación del gestor de Integratel (`/aprobInterna`).
2. El registro queda inmediatamente disponible en la Bandeja de Cotización Planta Interna de la empresa colaboradora (`/bandejaCotizacion`).
3. En la interfaz de la contrata, el expediente se presenta en estado editable para que los técnicos de la EECC ajusten los metrados o sustituyan las partidas observadas.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Rechazo Conforme Directo y Devolución Automática a la EECC)

1. El Gestor de Integratel, tras auditar el desglose de partidas del Itemplan `26-6993469121`, determina que la cotización presenta inconsistencias técnicas o sobrecostos.
2. En la grilla `tblCotizacionesPin`, el gestor presiona el botón de acción "Validación" (`btnValidacion`).
3. El sistema despliega el modal `mdlSeleccionarOpcion` con el título "SELECCIONAR UNA OPCIÓN".
4. El gestor hace clic en el botón "Rechazar" (`btnRechazar`).
5. El sistema abre directamente el diálogo de confirmación `mdlConfirmacionRechazo` preguntando *"¿Desea rechazar la cotizacion?"*.
6. El gestor presiona el botón "SI" (`btnConfirmarRechazoSi`) sin ingresar motivos ni comentarios.
7. El backend ejecuta la transacción atómica, revierte el estado para edición de la EECC, registra la auditoría inmutable en `log_planobra`, emite el evento Kafka y retorna HTTP 200 OK con el mensaje `MSG-FIJ-717`.
8. La interfaz cierra los modales, muestra en pantalla al gestor en sesión el toast `tstNotificacionRechazo` y retira la fila de la bandeja de pendientes.
9. No se emite ninguna notificación automática; la contrata colaboradora visualiza el expediente devuelto para su corrección al ingresar y consultar su bandeja en la plataforma.

### 6.2 Caso de Uso Alternativo (Descarte de Dictamen mediante Botón NO o Cancelar)

1. El gestor abre el diálogo de confirmación "¿Desea rechazar la cotizacion?".
2. Antes de confirmar, el gestor decide no proceder y pulsa el botón "NO" (`btnConfirmarRechazoNo`) o "Cancelar" (`btnCancelarModal`).
3. Los diálogos modales se cierran de forma instantánea sin despachar llamadas al backend.
4. La cotización permanece visible en la grilla sin experimentar ninguna alteración de estado ni registro en auditoría.

### 6.3 Caso de Uso de Excepción (Intento No Autorizado por Perfil de Contrata SoD)

1. Un operador de una empresa colaboradora intenta invocar directamente el endpoint de rechazo mediante una herramienta de API utilizando credenciales con rol `TERRITORIO_INGENIERIA_CONTRATAS`.
2. El API Gateway y el microservicio backend interceptan la petición y evalúan las autorizaciones del usuario.
3. El sistema identifica la violación de la directiva SoD (`RN-GLO-001`), rechaza la solicitud retornando código HTTP 403 Forbidden y entrega el mensaje canónico `MSG-FIJ-711`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-242 @smoke @happy_path
Escenario: Rechazo conforme de cotización mediante diálogo de confirmación y devolución a la EECC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" detecta sobrecostos en el Itemplan "26-6993469121"
  Cuando hace clic en el botón "Validación" en la columna Acción
  Y en el modal "SELECCIONAR UNA OPCIÓN" presiona el botón "Rechazar"
  Y en el diálogo de confirmación presiona el botón "SI" sin ingresar motivos ni comentarios
  Entonces el sistema procesa el rechazo atómico de la cotización
  Y devuelve el Itemplan de forma inmediata a la "Bandeja de Cotización Planta Interna" de la contrata
  Y no emite notificaciones automáticas a la EECC (la contrata consulta la obra devuelta ingresando a su bandeja en la plataforma)
  Y habilita los permisos de edición a la EECC para su reajuste técnico
  Y registra la estampa de tiempo, usuario y acción de rechazo en la bitácora "log_planobra"
  Y cierra el diálogo modal mostrando al gestor en sesión la confirmación "MSG-FIJ-717"
  Y retira la obra de la bandeja de pendientes del gestor.

@HU-FIJ-242 @negative @security
Escenario: Intento no autorizado de rechazo por usuario con perfil de contrata (SoD)
  Dado que un usuario perteneciente a una empresa colaboradora intenta emitir una instrucción de rechazo en "/aprobInterna"
  Cuando la solicitud arriba al microservicio de Planta Interna
  Entonces el backend rechaza la petición retornando HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-711".

@HU-FIJ-242 @alternative @cancel
Escenario: Descarte del rechazo mediante botón NO o Cancelar
  Dado que el gestor abrió el diálogo de confirmación "¿Desea rechazar la cotizacion?"
  Cuando decide no proseguir y pulsa el botón "NO" o "Cancelar"
  Entonces los diálogos se cierran inmediatamente sin realizar llamadas mutacionales al backend
  Y la cotización permanece en su estado original en la grilla sin registrar afectación en base de datos.
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Validación.png`](assets/Validaci%C3%B3n.png) | Captura de pantalla real del modal `SELECCIONAR UNA OPCIÓN` desplegado al pulsar el botón "Validación" en la grilla. | Valida la cabecera azul institucional, los botones de acción resolutiva `[validar]` (To-Be: Aprobar), `[Rechazar]` y `[Cancelar]`. |
| [`assets/Rechazar.png`](assets/Rechazar.png) | Captura de pantalla real del diálogo modal de confirmación de rechazo desplegado al pulsar "Rechazar". | Valida el ícono circular `?`, el título principal `Desea rechazar la cotizacion?`, la advertencia `Asegurese de validar la informacion!` y los botones binarios `[ SI ]` y `[ NO ]`, confirmando la ausencia de campos de motivos o comentarios. |
| [`assets/Modal Rechazo Cotizacion.png`](assets/Modal%20Rechazo%20Cotizacion.png) | Captura detallada del diálogo de confirmación de rechazo en producción. | Valida la composición visual exacta del cuadro modal de confirmación SweetAlert/MatDialog. |
| [`assets/Filtros y tabla principal.png`](assets/Filtros%20y%20tabla%20principal.png) | Captura de pantalla real de la Bandeja de Aprobación PIN en producción (`/aprobInterna`). | Valida el botón de dictamen `[✔]` ("Validación") junto al botón `[$]` en la columna `ACCIÓN`. |
| [`assets/Detalle Cotización.png`](assets/Detalle%20Cotizaci%C3%B3n.png) | Captura de pantalla real del modal analítico de cotización (`$`). | Valida la instancia previa de inspección financiera de partidas donde el gestor audita metrados, baremos y costos para fundamentar el rechazo. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos y Módulos Antecesores:**
  * [bandeja_aprobacion_interna_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md) (Macro-proceso del Hito 9.3: Validación de Cotización).
  * [HU-FIJ-240](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-240/HU-FIJ-240-funcional.md) (Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación).
* **Flujos y Módulos Sucesores:**
  * [bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md) (Bandeja receptora donde la EECC retoma el expediente para corregir las partidas desestimadas).
  * `HU-FIJ-245` (Formulación y Edición de Partidas de Cotización PIN por la EECC).
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo corporativo de perfiles técnicos TDP, roles RBAC y scopes OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional (Definition of Ready):**
  * Insumo técnico verificado en producción y mapeado con el flujo oficial `FL-FIJ-RT-APROBINTERNA`.
  * Directiva de confirmación directa de rechazo sin captura de motivos ni comentarios formalizada según evidencia visual `assets/Rechazar.png`.
  * Protocolo de segregación de funciones (SoD) con exclusión estricta a perfiles de contratas validado.
* **DoD Funcional (Definition of Done):**
  * 3 escenarios BDD Gherkin completamente documentados cubriendo ruta principal, seguridad SoD y cancelación.
  * Diagrama de flujo de proceso en Mermaid nativo validado sintácticamente.
  * Wireframes conceptuales ASCII del modal de selección y del diálogo de confirmación directa alineados al estándar Java/.NET.
  * Suite documental generada en `05_historias/HU-FIJ-242/` con estado inicial mandatorio `status: Generated`.
