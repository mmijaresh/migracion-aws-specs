---
id: "HU-FIJ-254"
title: "Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-252"
  - "HU-FIJ-253"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-003"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
legacy_reference:
  route: "/bandejaValidacion"
  permission_db_id: 99
  endpoint: "controllers/cf_plantaInterna/C_bandeja_validacion.php::aprobarValidacionPIN"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-254`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION`  
> **Estado:** Borrador Funcional Nuclear Homologado  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-254` (✅ Entregado)
* **Título de la Historia:** Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Validación PIN (`/bandejaValidacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos autorizados con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_GESTOR` [145], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `CALIDAD_JEFE` [158], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar desde la columna ACCIÓN de la grilla de validación uno de los dos botones de dictamen resolutivo:
  1. **Botón de Ícono de Check:** Para abrir el modal de confirmación de aprobación, validar la conformidad técnica de los trabajos, transicionar la obra al estado "Terminado" y disparar de forma automática las Solicitudes de Edición y/o Certificación de OC según exista variación económica frente a la cotización inicial.
  2. **Botón de Ícono de Tacho de Basura:** Para abrir la ventana de advertencia de rechazo, desestimar la preliquidación técnica y revertir de inmediato la obra al estado "En Obra" para que la contrata subsane las labores en campo, (✅ Entregado)
* **Valor / Beneficio (Para):** Concluir formalmente el ciclo operativo de ejecución de la obra de Planta Interna, activar el circuito financiero de órdenes de compra ante SAP ERP o exigir la subsanación física oportuna en campo ante inconformidades técnicas o documentales. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles técnicos de supervisión y calidad TDP con atribución resolutiva de validación (Permiso DB ID 99): `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_JEFE` (ID `158`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
* **Perfiles Excluidos por Política SoD (Segregación de Funciones):**
  * Contratistas EECC (perfiles `127` y `107`): Denegación absoluta. Quien ejecuta y preliquida la obra jamás puede emitir el dictamen de validación ni darse por terminada su propia obra.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validacion_pin:write` (homologado con Permiso DB ID `99`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Los botones de Check (Aprobar) y Tacho (Rechazar) están condicionados a la directiva estructural `*hasPermission="'fija:validacion_pin:write'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/aprobar` y `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/rechazar` asegurados con `@PreAuthorize("hasAuthority('fija:validacion_pin:write')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** El dictamen de validación en el Hito 9.7 culmina la fase física de obra y define el curso administrativo posterior del expediente. La aprobación conforme dispara la generación automática de solicitudes de OC gobernada por `RN-FIJ-003`, mientras que el rechazo devuelve la obra a campo.
* **Paso previo en la operación:** El gestor audita partidas, compara cantidades iniciales y finales, y verifica los sustentos fotográficos y reflectométricos (`HU-FIJ-253`).
* **Paso posterior en la operación:**
  * **Si se aprueba:** La obra pasa a `Terminado` y sus Solicitudes de Edición y/o Certificación quedan en estado `PENDIENTE` / `EN ESPERA ACTA` para atención en SAP ERP por ROBOTOC/GETEC (Hitos 9.8 y 9.9) y circuito de firmas digitales.
  * **Si se rechaza:** La obra revierte a `En Obra` para subsanación física y reliquidación en campo por la empresa colaboradora (sin emisión de notificaciones automáticas; la EECC consulta el estado actualizado ingresando a su respectiva bandeja en la plataforma).
* **Premisas de Estado:** El Itemplan debe encontrarse en estado `Pre Liquidado` (ID numérico interno `9`).
* 🚫 **Fuera de Alcance:** La atención, despacho o tramitación de las órdenes de compra en SAP ERP y la suscripción de actas de certificación electrónica.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `ico`, `spn`, `tst`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las capturas de producción (`assets/iconos.png`, `assets/Aprobar.png` y `assets/Rechazar.png`).

---

### 3.1 Botón de Ícono de Check — Dictamen de Aprobación, Finalización y Disparo de Solicitudes OC

> **Propósito Operativo:** Confirmar formalmente la conformidad técnica de los trabajos ejecutados por la contrata, transicionar el Itemplan al estado irreversible `Terminado` y activar el circuito de compra ante SAP ERP disparando las solicitudes de OC correspondientes.

#### 3.1.1 Disposición Visual y Wireframe Conceptual del Modal de Aprobación (Markdown ASCII)

```text
+-------------------------------------------------------------------------+
|                                                                         |
|                  ¿Está seguro de realizar esta acción?              [x] |
|                                                                         |
+-------------------------------------------------------------------------+
|                                                                         |
|      Al aceptar, se validará y se dará por terminada la obra.           |
|                                                                         |
|                                                                         |
|                                       [ Cerrar ]   [ Aceptar ]          |
|                                                                         |
+-------------------------------------------------------------------------+
```

#### 3.1.2 Matriz de Campos y Catálogo de Componentes UI (Botón Check / Aprobación)

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnAprobarObra` | Botón Ícono Check (Círculo Gris con Check Blanco) | Botón de Acción en Grilla | Sí | Ubicado en la fila inferior izquierda de la celda ACCIÓN (`iconos.png`). Dispara `onClick`. | Abre el diálogo modal emergente `mdlConfirmacionAprobacion` enviando el código de Itemplan. |
| `mdlConfirmacionAprobacion` | Diálogo: `¿Está seguro de realizar esta acción?` | Diálogo Modal Bloqueante | Sí | Ventana modal de confirmación con cabecera en fondo rojo distintivo y cuerpo informativo. | Diálogo bloqueante `MatDialog`. Exige acción explícita para evitar finalizaciones accidentales. |
| `btnCerrarXAprobacion` | Ícono "x" | Botón de Cierre | Sí | Ubicado en la esquina superior derecha de la cabecera roja. Dispara `onClick`. | Descarta el modal y regresa a la grilla sin aplicar cambios en base de datos. |
| `lblTituloModalAprobacion` | `¿Está seguro de realizar esta acción?` | Etiqueta de Cabecera | Sí | Texto de encabezado en color blanco sobre fondo rojo. | Mensaje de advertencia previo al dictamen de finalización. |
| `lblCuerpoModalAprobacion` | `Al aceptar, se validará y se dará por terminada la obra.` | Etiqueta Informativa | Sí | Texto descriptivo central del cuerpo del modal en tipografía itálica. | Informa al gestor el impacto operativo y transaccional irreversible de la acción. |
| `btnCancelarAprobacion` | Botón `Cerrar` | Botón de Cancelación | Sí | Botón con borde blanco ubicado al pie del modal. Dispara `onClick`. | Cierra la ventana emergente y mantiene la obra intacta en estado `Pre Liquidado`. |
| `btnConfirmarAprobacion` | Botón `Aceptar` (Azul Marino) | Botón de Confirmación | Sí | Botón principal de confirmación. Dispara `onClick`. | Activa el spinner `spnProcesandoAprobacion`, ejecuta la llamada HTTP `POST` a backend, transiciona la obra a `Terminado` y genera las solicitudes de OC según `RN-FIJ-003`. |
| `spnProcesandoAprobacion` | Spinner de Progreso | Spinner UI | No | Indicador visual de persistencia transaccional. | Permanece visible e inhabilita los botones del modal durante la persistencia en base de datos. |
| `tstNotificacionAprobado` | Notificación Flotante | Toast UI | Sí | Notificación de éxito tras la respuesta HTTP 200 conforme. | Despliega el mensaje oficial `MSG-FIJ-752` y remueve automáticamente la fila de la grilla de preliquidados. |

---

### 3.2 Botón de Ícono de Tacho de Basura — Dictamen de Rechazo y Reversión a Estado "En Obra"

> **Propósito Operativo:** Desestimar la preliquidación técnica ante inconsistencias de metrado, incumplimientos normativos o ausencia de protocolos reflectométricos/fotográficos, revirtiendo el expediente al estado `En Obra` para su corrección física en campo.

#### 3.2.1 Disposición Visual y Wireframe Conceptual del Modal de Rechazo (Markdown ASCII)

```text
+-------------------------------------------------------------------------+
|                                                                         |
|                                 ( ! )                                   |
|                                                                         |
|                 Esta seguro de realizar esta operacion??                |
|                                                                         |
|                    Asegurese de validar la informacion                  |
|                                                                         |
|                                                                         |
|                            [ SI ]       [ NO ]                          |
|                                                                         |
+-------------------------------------------------------------------------+
```

#### 3.2.2 Matriz de Campos y Catálogo de Componentes UI (Botón Tacho / Rechazo)

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnRechazarObra` | Botón Ícono Tacho de Basura (Gris) | Botón de Acción en Grilla | Sí | Ubicado en la fila inferior derecha de la celda ACCIÓN (`iconos.png`). Dispara `onClick`. | Abre el diálogo modal emergente de advertencia `mdlConfirmacionRechazo`. |
| `mdlConfirmacionRechazo` | Diálogo: `Esta seguro de realizar esta operacion??` | Diálogo Modal de Advertencia | Sí | Ventana modal tipo alerta con ícono circular de advertencia y fondo bloqueante. | Diálogo modal interactivo para prevención de rechazos involuntarios. |
| `icoAdvertenciaRechazo` | Ícono de Exclamación (`!`) | Ícono Visual de Advertencia | Sí | Círculo gráfico en tono naranja suave con signo de exclamación central. | Refuerzo visual del impacto crítico de devolver la obra a fase de ejecución. |
| `lblTituloModalRechazo` | `Esta seguro de realizar esta operacion??` | Etiqueta de Título | Sí | Texto principal central en color oscuro. | Interrogante de confirmación explícita de rechazo. |
| `lblSubtituloModalRechazo` | `Asegurese de validar la informacion` | Etiqueta de Subtítulo | Sí | Texto secundario descriptivo en color gris. | Recomienda al gestor constatar previamente el análisis de partidas y evidencias. |
| `btnCancelarRechazo` | Botón `NO` (Rojo / Coral) | Botón de Cancelación | Sí | Botón de descarte ubicado a la derecha. Dispara `onClick`. | Cancela la acción de rechazo y conserva la obra en estado `Pre Liquidado`. |
| `btnConfirmarRechazo` | Botón `SI` (Azul Marino) | Botón de Confirmación | Sí | Botón afirmativo ubicado a la izquierda. Dispara `onClick`. | Activa el spinner `spnProcesandoRechazo`, invoca el endpoint HTTP `POST` de rechazo y revierte la obra a `En Obra`, sin emitir notificaciones a la EECC (la contrata consulta el estado directamente en su bandeja de la plataforma). |
| `spnProcesandoRechazo` | Spinner de Progreso | Spinner UI | No | Indicador visual de reversión transaccional. | Inhabilita los botones durante la actualización atómica del estado en base de datos. |
| `tstNotificacionRechazado` | Notificación Flotante | Toast UI | Sí | Notificación de alerta tras la respuesta HTTP 200 conforme. | Emite el mensaje oficial `MSG-FIJ-753` y retira el expediente de la bandeja de validación. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Dictamen resolutivo reservado exclusivamente a personal TDP autorizado con Permiso DB ID 99. Prohibición absoluta a perfiles de contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Todo dictamen de aprobación o rechazo debe registrar obligatoriamente la bitácora transaccional inmutable en `log_planobra` con timestamp, usuario y motivo. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan objeto de dictamen debe encontrarse estrictamente en estado `Pre Liquidado` (ID 9). | Validación de Entidad |
| `RN-FIJ-002` | Aprobación Obligatoria de Validación | La transición canónica al estado `Terminado` exige la confirmación expresa del Gestor TDP a través de `btnConfirmarAprobacion`. | Transición de Estado |
| `RN-FIJ-003` | Disparo Inteligente de Solicitudes OC | • Caso con Variación ($\text{Monto Liquidado Final} \neq \text{Monto Cotizado Inicial}$): Genera simultáneamente la **Solicitud de EDICIÓN OC** (estado `PENDIENTE`) y la **Solicitud de CERTIFICACIÓN OC** (estado `EN ESPERA ACTA`). • Caso sin Variación ($\text{Monto Liquidado Final} = \text{Monto Cotizado Inicial}$): Genera directamente la **Solicitud de CERTIFICACIÓN OC**. | **Lógica Financiera Crítica** |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Obra ejecutada en salas técnicas cerradas; al terminarse avanza de inmediato al circuito de compras y actas sin requerir licencias municipales. | Regla de Dominio |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Las obras procesadas corresponden exclusivamente al segmento de Planta Interna (`idTipoPlanta = 2`). | Integridad de Segmento |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito en Aprobación:**
  * `MSG-FIJ-752`: `"La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas."` (Confirmación formal de finalización y creación de solicitudes de compra).
* **Mensaje de Advertencia en Rechazo:**
  * `MSG-FIJ-753`: `"La preliquidación ha sido rechazada y la obra ha retornado al estado En Obra."` (Confirmación de devolución a campo para subsanación).
* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-754`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Acceso no autorizado por falta de Permiso DB 99).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token JWT).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Botón de Ícono Check y Diálogo `mdlConfirmacionAprobacion` (Circuito de Aprobación):**
  * *Función Operativa:* Formalizar la conformidad técnica de los trabajos preliquidados y ordenar la finalización del expediente.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de Check en la grilla principal.
  * *Validación y Reglas Asociadas:* Despliega diálogo modal bloqueante con cabecera en rojo. Al presionar `btnConfirmarAprobacion`, se valida que la obra esté en `Pre Liquidado`, se cambia el estado a `Terminado` y se evalúa la variación económica conforme a `RN-FIJ-003`.
  * *Feedback Visual al Usuario:* Muestra spinner `spnProcesandoAprobacion`, descarta el modal, emite el toast de éxito `tstNotificacionAprobado` (`MSG-FIJ-752`) y remueve la fila de la grilla de preliquidados.

* **Botón de Ícono Tacho de Basura y Diálogo `mdlConfirmacionRechazo` (Circuito de Rechazo):**
  * *Función Operativa:* Desestimar la preliquidación ante discrepancias de metrado, fallas en pruebas o falta de evidencias fotográficas.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de Tacho de Basura en la grilla principal.
  * *Validación y Reglas Asociadas:* Despliega la ventana de advertencia con ícono de exclamación. Al presionar `btnConfirmarRechazo` ("SI"), revierte el estado a `En Obra` y registra el evento en `log_planobra`, sin emitir notificaciones a la EECC (la contrata consulta el cambio en su bandeja de la plataforma para subsanar en campo).
  * *Feedback Visual al Usuario:* Cierra el diálogo, muestra al gestor en sesión el toast de advertencia `tstNotificacionRechazado` (`MSG-FIJ-753`) y retira el expediente de la bandeja de validación.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modales emergentes bloqueantes implementados mediante `MatDialog`, garantizando foco accesible y respuesta visual inmediata.
* **Manejo de Estado Reactivo:** Uso de señales reactivas (`isApprovingSignal`, `isRejectingSignal`) que deshabilitan los controles interactivos durante la persistencia en backend para evitar dobles clics accidentales.
* **Flujo de Interacción:**
  1. El gestor concluye la auditoría de partidas y evidencias (`HU-FIJ-253`).
  2. **Caso Aprobación:**
     * Pulsa el ícono de Check (`btnAprobarObra`).
     * Se despliega `mdlConfirmacionAprobacion`.
     * Pulsa `btnConfirmarAprobacion` ("Aceptar").
     * El backend actualiza la obra a `Terminado`, evalúa la variación económica y genera las solicitudes de OC (`RN-FIJ-003`).
     * El frontend muestra en pantalla al gestor el éxito con `MSG-FIJ-752` y limpia la fila (sin enviar notificaciones a otros actores).
  3. **Caso Rechazo:**
     * Pulsa el ícono de Tacho (`btnRechazarObra`).
     * Se despliega `mdlConfirmacionRechazo`.
     * Pulsa `btnConfirmarRechazo` ("SI").
     * El backend revierte la obra a `En Obra` y asienta la auditoría, sin emitir notificaciones a la contrata (la EECC consulta el estado en su bandeja de la plataforma).
     * El frontend muestra en pantalla al gestor la confirmación visual `MSG-FIJ-753` y retira la fila.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-254 @smoke @happy_path @con_variacion
Escenario: Aprobación de obra con variación de costos y disparo dual de solicitudes OC
  Dado que el Gestor TDP con scope "fija:validacion_pin:write" verifica que la obra preliquidada es conforme
  Y constata que existió variación económica entre el monto cotizado original y el monto liquidado final
  Cuando pulsa el ícono de Check ("btnAprobarObra") y presiona el botón "btnConfirmarAprobacion" ("Aceptar")
  Entonces el sistema procesa la transacción atómica transicionando el Itemplan al estado "Terminado"
  Y genera automáticamente la Solicitud de "EDICIÓN OC" en estado PENDIENTE
  Y genera automáticamente la Solicitud de "CERTIFICACIÓN OC" en estado EN ESPERA ACTA
  Y registra la bitácora transaccional en "log_planobra" con timestamp y usuario gestor
  Y cierra el diálogo mostrando la notificación de éxito "MSG-FIJ-752"
  Y remueve el registro de la bandeja de validación.

@HU-FIJ-254 @happy_path @sin_variacion
Escenario: Aprobación de obra sin variación de costos y disparo directo de certificación OC
  Dado que el gestor valida una obra preliquidada donde el monto liquidado es exactamente igual al monto cotizado inicial
  Cuando confirma la aprobación en el modal
  Entonces el sistema transiciona la obra a "Terminado"
  Y genera de forma directa y única la Solicitud de "CERTIFICACIÓN OC" por el monto liquidado
  Y asienta la bitácora transaccional en "log_planobra"
  Y muestra el mensaje oficial "MSG-FIJ-752".

@HU-FIJ-254 @alternative @rechazo
Escenario: Rechazo de preliquidación y reversión automática a estado En Obra
  Dado que el gestor detecta metrados discordantes o ausencia de protocolos en una obra preliquidada
  Cuando hace clic en el ícono de Tacho ("btnRechazarObra") y confirma en la advertencia presionando "btnConfirmarRechazo" ("SI")
  Entonces el sistema revierte inmediatamente el estado del Itemplan a "En Obra"
  Y registra el motivo de rechazo en la bitácora "log_planobra"
  Y no emite notificaciones automáticas a la Empresa Colaboradora (la contrata verifica el retorno a "En Obra" ingresando a su bandeja de consulta en la plataforma para subsanar y volver a preliquidar)
  Y retira la obra de la bandeja de validación mostrando al gestor en sesión la alerta "MSG-FIJ-753".

@HU-FIJ-254 @alternative @cancel
Escenario: Cancelación de operación en diálogos de dictamen
  Dado que el gestor abrió el diálogo de confirmación de aprobación o de rechazo
  Cuando presiona el botón cancelar ("Cerrar" o "NO")
  Entonces el diálogo se descarta de inmediato sin realizar llamadas al backend
  Y el Itemplan permanece inalterado en estado "Pre Liquidado" en la grilla principal.
```

---

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/iconos.png`](assets/iconos.png) | Captura de la celda de la columna ACCIÓN en la grilla principal de la Bandeja de Validación PIN. | Valida la cuadrícula 2x2 de acciones operativas, identificando en la fila inferior el botón de Check en círculo gris (`btnAprobarObra`) y el botón de Tacho de Basura en color gris (`btnRechazarObra`). |
| [`assets/Aprobar.png`](assets/Aprobar.png) | Captura de pantalla real del diálogo modal de confirmación de aprobación (`mdlConfirmacionAprobacion`). | Valida la cabecera en fondo rojo con el título *"¿Está seguro de realizar esta acción?"*, botón superior de cierre "x", texto explicativo *"Al aceptar, se validará y se dará por terminada la obra."*, botón blanco `"Cerrar"` (`btnCancelarAprobacion`) y botón azul marino `"Aceptar"` (`btnConfirmarAprobacion`). |
| [`assets/Rechazar.png`](assets/Rechazar.png) | Captura de pantalla real del diálogo modal emergente de advertencia de rechazo (`mdlConfirmacionRechazo`). | Valida el ícono circular naranja con signo de exclamación `!`, el título principal *"Esta seguro de realizar esta operacion??"*, el subtítulo descriptivo *"Asegurese de validar la informacion"*, el botón azul marino `"SI"` (`btnConfirmarRechazo`) y el botón rojo/coral `"NO"` (`btnCancelarRechazo`). |
