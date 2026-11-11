---
id: HU-FIJ-254
title: "Especificación Funcional: Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-003
  - RN-FIJ-011
  - RN-FIJ-015
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-254 — Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con atribución técnica resolutiva de validación (perfiles oficiales autorizados bajo el Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_GESTOR` [ID 145], `CALIDAD_BUCLE_GESTOR` [ID 154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [ID 156], `CALIDAD_SBEFLM_GESTOR` [ID 155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [ID 157], `CALIDAD_JEFE` [ID 158], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149]).
* **Quiero:** Accionar desde la celda de la columna ACCIÓN de la grilla de validación uno de los dos botones de dictamen resolutivo:
  1. **Botón de Ícono de Check (`btnAprobarObra`):** Para abrir el modal de confirmación de aprobación en fondo rojo (`mdlConfirmacionAprobacion`), validar la conformidad técnica y física de los trabajos, transicionar la obra al estado "Terminado" y disparar de forma automática las Solicitudes de Edición y/o Certificación de OC según exista variación económica frente a la cotización inicial (`RN-FIJ-003`).
  2. **Botón de Ícono de Tacho de Basura (`btnRechazarObra`):** Para abrir el modal emergente de advertencia de rechazo en tono naranja con signo de exclamación (`mdlConfirmacionRechazo`), desestimar la preliquidación técnica y revertir de inmediato la obra al estado "En Obra" para que la empresa colaboradora (EECC) subsane las labores en campo.
* **Para:** Concluir formalmente el ciclo operativo de ejecución de la obra de Planta Interna, activar el circuito financiero de órdenes de compra ante SAP ERP o exigir la subsanación física oportuna en campo ante inconformidades técnicas o documentales.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el macro-proceso de despliegue de infraestructura de Red Fija para Planta Interna (PIN), el Hito 9.7 representa el punto culminante de la fase física y de campo. Una vez que la contratista o Empresa Colaboradora (EECC) ejecuta los trabajos dentro de las salas de datos, recintos MDF o nodos de transmisión y realiza la preliquidación de partidas y sustentos (Hito 9.6), el expediente ingresa a la Bandeja de Validación PIN (`/bandejaValidacion`) en estado `Pre Liquidado`.

En esta instancia, el Gestor de Integratel (TDP) actúa como el único actor con autoridad de fiscalización y dictamen. Tras auditar analíticamente las partidas preliquidadas, contrastar las cantidades iniciales versus las finales y examinar los protocolos reflectométricos e informes fotográficos adjuntos, el gestor debe emitir un dictamen formal e inapelable:

1. **Dictamen de Aprobación Conforme (Ícono Check):** Si los trabajos físicos, metrados y protocolos cumplen los estándares técnicos, el gestor confirma la aprobación. Esta acción produce dos efectos trascendentales:
   - Finaliza el ciclo operativo de la obra, promoviendo el Itemplan al estado formal e irreversible `Terminado`.
   - Activa el circuito financiero y de contratación gobernado por la regla `RN-FIJ-003`: evalúa de forma algorítmica si existió variación entre el monto cotizado original y el monto liquidado final. Ante variaciones económicas, emite simultáneamente la Solicitud de Edición de OC y la Solicitud de Certificación de OC; de no existir variaciones, emite de forma directa la Solicitud de Certificación de OC.
2. **Dictamen de Rechazo Técnico (Ícono Tacho de Basura):** Si el gestor detecta metrados discordantes, partidas no ejecutadas, ausencia de protocolos reflectométricos o fallas en el panel fotográfico, rechaza la preliquidación. La obra es devuelta de forma inmediata al estado `En Obra`, sin emitir notificaciones automáticas a la contratista (la EECC debe ingresar a la plataforma y consultar sus Itemplans en su respectiva bandeja de consulta para visualizar el retorno y efectuar la rectificación física en campo).

### 2.1 Delimitación de Alcance y Desacoplamiento (SSOT)
* **Dentro del Alcance:**
  * Componentes de pantalla para los botones de dictamen resolutivo en la celda de la columna ACCIÓN: botón de Check (`btnAprobarObra`) y botón de Tacho de Basura (`btnRechazarObra`).
  * Modal de confirmación de aprobación (`mdlConfirmacionAprobacion`) con cabecera en fondo rojo, texto descriptivo del impacto transaccional, botón de cierre (`btnCerrarXAprobacion`), botón cancelar (`btnCancelarAprobacion` "Cerrar") y botón confirmar (`btnConfirmarAprobacion` "Aceptar").
  * Modal de advertencia de rechazo (`mdlConfirmacionRechazo`) con ícono gráfico de exclamación en tono naranja (`icoAdvertenciaRechazo`), títulos de advertencia, botón cancelar (`btnCancelarRechazo` "NO") y botón confirmar (`btnConfirmarRechazo` "SI").
  * Transición canónica de estado de la obra: de `Pre Liquidado` a `Terminado` (en aprobación) o reversión a `En Obra` (en rechazo).
  * Disparo inteligente y automático de Solicitudes de Orden de Compra (`RN-FIJ-003`):
    * Con Variación de Costos: Generación simultánea de Solicitud de Edición OC (estado `PENDIENTE`) y Solicitud de Certificación OC (estado `EN ESPERA ACTA`).
    * Sin Variación de Costos: Generación directa de Solicitud de Certificación OC (estado `EN ESPERA ACTA`).
  * Asentamiento inmutable en la bitácora transaccional histórica con fecha, usuario y motivo.
  * Confirmación visual en pantalla para el gestor operador en sesión mediante toasts oficiales (`MSG-FIJ-752`, `MSG-FIJ-753`) y retiro reactivo de la fila de la grilla de trabajo pendiente (sin emitir notificaciones hacia la EECC ni hacia otros usuarios).
* **Fuera del Alcance:**
  * Consulta y filtros superiores de la bandeja de validación (cubiertos en `HU-FIJ-252`).
  * Modal de auditoría visual de partidas y visor de descarga de evidencias (cubiertos en `HU-FIJ-253`).
  * Atención, emisión y liberación de órdenes de compra en SAP ERP por ROBOTOC o gestores de compras (Hitos 9.8 y 9.9).
  * Circuito de firmas digitales jerárquicas y suscripción de actas de certificación (Hito 9.10).

---

### 2.2 Subsección 1: Botón de Ícono Check (`btnAprobarObra`) — Dictamen de Aprobación, Finalización y Disparo de Solicitudes OC

#### 2.2.1 Disposición Visual y Wireframe Conceptual del Modal de Aprobación (Markdown ASCII)

```text
+-------------------------------------------------------------------------+
| [Cabecera en Fondo Rojo]                                                |
|                  ¿Está seguro de realizar esta acción?              [x] |
|                                                                         |
+-------------------------------------------------------------------------+
| [Cuerpo Modal]                                                          |
|                                                                         |
|      Al aceptar, se validará y se dará por terminada la obra.           |
|                                                                         |
|                                                                         |
|                                       [ Cerrar ]   [ Aceptar ]          |
|                                                                         |
+-------------------------------------------------------------------------+
```

#### 2.2.2 Matriz de Campos y Catálogo de Componentes UI (Botón Check / Aprobación)

| Identificador Control | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnAprobarObra` | Botón Ícono Check (Círculo Gris con Check Blanco) | Botón de Acción en Grilla | Sí | Ubicado en la fila inferior izquierda de la celda de la columna ACCIÓN (`assets/iconos.png`). Dispara evento `onClick`. | Abre el diálogo modal interactivo `mdlConfirmacionAprobacion` enviando el identificador del Itemplan seleccionado. |
| `mdlConfirmacionAprobacion` | Diálogo: `¿Está seguro de realizar esta acción?` | Diálogo Modal Bloqueante | Sí | Ventana emergente modal de confirmación con cabecera en fondo rojo distintivo y área de contenido informativo. | Modal bloqueante (`MatDialog`). Captura el foco y exige interacción explícita para evitar finalizaciones accidentales. |
| `btnCerrarXAprobacion` | Ícono "x" | Botón de Cierre | Sí | Ubicado en el extremo superior derecho de la cabecera roja. Dispara `onClick`. | Descarta la ventana modal y restituye el control a la grilla principal sin modificar el registro. |
| `lblTituloModalAprobacion` | `¿Está seguro de realizar esta acción?` | Etiqueta de Cabecera | Sí | Texto de encabezado en tipografía blanca sobre fondo rojo institucional. | Alerta visual del impacto resolutivo de la acción sobre el expediente de obra. |
| `lblCuerpoModalAprobacion` | `Al aceptar, se validará y se dará por terminada la obra.` | Etiqueta Informativa | Sí | Texto explicativo central en cuerpo del diálogo con énfasis tipográfico en itálica. | Notifica al gestor que la obra será finalizada de forma irreversible y que se activará el circuito de compras. |
| `btnCancelarAprobacion` | Botón `Cerrar` | Botón de Cancelación | Sí | Botón con borde y fondo blanco ubicado en la barra inferior del diálogo. Dispara `onClick`. | Cierra el modal y mantiene la obra intacta en la bandeja en estado `Pre Liquidado`. |
| `btnConfirmarAprobacion` | Botón `Aceptar` (Azul Marino) | Botón de Confirmación | Sí | Botón principal de confirmación afirmativa. Dispara `onClick`. | Activa el indicador de progreso `spnProcesandoAprobacion`, ejecuta la llamada de confirmación, transiciona la obra a `Terminado` y dispara solicitudes OC bajo `RN-FIJ-003`. |
| `spnProcesandoAprobacion` | Spinner de Progreso | Spinner UI | No | Indicador visual de persistencia transaccional. | Se despliega sobre el botón `btnConfirmarAprobacion` inhabilitando los controles del modal durante la ejecución de la petición. |
| `tstNotificacionAprobado` | Notificación Flotante | Notificación Toast | Sí | Notificación de éxito ante la respuesta conforme del servicio. | Despliega el mensaje oficial `MSG-FIJ-752` y remueve de forma automática la fila de la grilla de preliquidados. |

---

### 2.3 Subsección 2: Botón de Ícono Tacho de Basura (`btnRechazarObra`) — Dictamen de Rechazo y Reversión a Estado "En Obra"

#### 2.3.1 Disposición Visual y Wireframe Conceptual del Modal de Rechazo (Markdown ASCII)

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

#### 2.3.2 Matriz de Campos y Catálogo de Componentes UI (Botón Tacho / Rechazo)

| Identificador Control | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnRechazarObra` | Botón Ícono Tacho de Basura (Gris) | Botón de Acción en Grilla | Sí | Ubicado en la fila inferior derecha de la celda de la columna ACCIÓN (`assets/iconos.png`). Dispara evento `onClick`. | Abre el diálogo modal de advertencia `mdlConfirmacionRechazo` contextualizado en el Itemplan a rechazar. |
| `mdlConfirmacionRechazo` | Diálogo: `Esta seguro de realizar esta operacion??` | Diálogo Modal de Advertencia | Sí | Ventana modal tipo alerta centrada en pantalla con fondo bloqueante e ícono gráfico de advertencia. | Diálogo interactivo bloqueante para prevenir devoluciones accidentales a fase de obra. |
| `icoAdvertenciaRechazo` | Ícono de Exclamación (`!`) | Ícono Visual de Advertencia | Sí | Círculo gráfico central en tono naranja suave con signo de exclamación en su interior (`assets/Rechazar.png`). | Refuerzo visual inmediato que advierte la criticidad de anular la preliquidación y devolver la obra a campo. |
| `lblTituloModalRechazo` | `Esta seguro de realizar esta operacion??` | Etiqueta de Título | Sí | Texto de interrogación principal en color oscuro y tipografía destacada. | Pregunta de confirmación explícita previa a la ejecución del rechazo. |
| `lblSubtituloModalRechazo` | `Asegurese de validar la informacion` | Etiqueta de Subtítulo | Sí | Texto descriptivo secundario en tono gris medio ubicado debajo del título. | Recomienda al gestor constatar previamente que las partidas observadas y los sustentos fueron debidamente analizados. |
| `btnCancelarRechazo` | Botón `NO` (Rojo / Coral) | Botón de Cancelación | Sí | Botón de descarte ubicado en la posición derecha inferior. Dispara `onClick`. | Cancela la acción de rechazo, cierra el diálogo y preserva el expediente en estado `Pre Liquidado`. |
| `btnConfirmarRechazo` | Botón `SI` (Azul Marino) | Botón de Confirmación | Sí | Botón afirmativo de rechazo ubicado en la posición izquierda inferior. Dispara `onClick`. | Activa el spinner `spnProcesandoRechazo`, invoca el servicio de reversión y actualiza el estado a `En Obra` sin emitir notificación a la contrata (la EECC consulta el estado actualizado directamente en su bandeja de la plataforma). |
| `spnProcesandoRechazo` | Spinner de Progreso | Spinner UI | No | Indicador visual de reversión transaccional. | Deshabilita los botones `btnConfirmarRechazo` y `btnCancelarRechazo` durante la confirmación en el servidor. |
| `tstNotificacionRechazado` | Notificación Flotante | Notificación Toast | Sí | Notificación de advertencia tras completarse la reversión. | Emite el mensaje oficial `MSG-FIJ-753` y retira de inmediato el registro de la bandeja de validación. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Roles SoD):** El dictamen resolutivo de validación está reservado exclusivamente a personal técnico de Integratel y Telefónica del Perú (TDP) con Permiso DB ID `99` (`Bandeja Validación PIN`). Los perfiles de empresas colaboradoras y contratistas (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127] y `DESPLIEGUE_REDES_CONTRATAS` [ID 107]) tienen denegado de forma absoluta el acceso a los botones y endpoints de dictamen. Quien preliquida en campo jamás puede validar ni darse por terminada su propia obra.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Todo dictamen de aprobación o rechazo debe registrar de forma inmutable la traza de auditoría en la bitácora del sistema, consignando la estampa de tiempo oficial, el identificador del gestor autenticado, el estado previo, el estado resultante, los montos económicos auditados y el motivo del dictamen.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** La obra objeto de dictamen debe encontrarse estrictamente en estado `Pre Liquidado` (ID numérico interno 9). Si la obra se encuentra en cualquier otro estado, la operación es rechazada de inmediato.
* **`RN-FIJ-002` (Aprobación Obligatoria de Validación por Integratel):** La transición canónica al estado `Terminado` exige la confirmación expresa del Gestor TDP a través de la acción afirmativa en el modal `btnConfirmarAprobacion`. Ningún proceso automático puede finalizar la obra sin este visto bueno.
* **`RN-FIJ-003` (Disparo Inteligente de Solicitudes de Orden de Compra):** Al confirmarse la aprobación de la obra, el sistema compara de forma algorítmica el Monto Liquidado Final contra el Monto Cotizado Original:
  * **Caso Con Variación de Costos ($\text{Monto Liquidado} \neq \text{Monto Cotizado}$):** El sistema genera automáticamente dos solicitudes:
    1. **Solicitud de EDICIÓN OC:** en estado `PENDIENTE` para que ROBOTOC y SAP sincronicen el nuevo importe contractual.
    2. **Solicitud de CERTIFICACIÓN OC:** en estado `EN ESPERA ACTA` por el importe total validado, lista para el circuito posterior de firmas digitales.
  * **Caso Sin Variación de Costos ($\text{Monto Liquidado} = \text{Monto Cotizado}$):** El sistema omite la solicitud de edición y genera directamente la **Solicitud de CERTIFICACIÓN OC** en estado `EN ESPERA ACTA`.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Las obras de Planta Interna se ejecutan en recintos técnicos cerrados y no requieren licencias municipales. Al darse por terminada la obra, avanza de inmediato al circuito de compras y actas electrónicas.
* **`RN-FIJ-015` (Segmentación Estricta de Planta Interna):** Las obras procesadas corresponden exclusivamente al segmento de Planta Interna (`idTipoPlanta = 2`).

### 3.2 Mensajería Oficial del Sistema (SSOT)

* `MSG-FIJ-752`: *"La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas."* (Notificación de éxito tras la aprobación y generación de órdenes de compra).
* `MSG-FIJ-753`: *"La preliquidación ha sido rechazada y la obra ha retornado al estado En Obra."* (Notificación de advertencia tras el rechazo y devolución a campo).
* `MSG-FIJ-754`: *"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."* (Notificación de bloqueo de seguridad por falta de atribuciones RBAC o SoD).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Notificación de caducidad de credenciales de seguridad).

---

## 4. Flujo Operativo Funcional

El siguiente diagrama modela la lógica secuencial del dictamen resolutivo en la Bandeja de Validación PIN:

```mermaid
flowchart TD
    inicio(["🟢 Inicio: Obra Preliquidada en Grilla de Validación"]) --> auditar["Auditoría previa de partidas y evidencias (HU-FIJ-253)"]
    auditar --> evaluar{"¿Qué dictamen emite el Gestor TDP?"}

    evaluar -->|"Botón Check (btnAprobarObra)"| abrir_aprob["Abre Modal de Aprobación en Fondo Rojo (mdlConfirmacionAprobacion)"]
    abrir_aprob --> conf_aprob{"¿El gestor confirma en el modal?"}
    conf_aprob -->|"Cerrar o 'x'"| cancel_aprob["Descarta modal sin aplicar cambios"]
    cancel_aprob --> fin_cancel(["🔴 Fin: Obra se mantiene Pre-Liquidada"])

    conf_aprob -->|"Aceptar (btnConfirmarAprobacion)"| act_aprob["Transiciona obra al estado TERMINADO"]
    act_aprob --> eval_var{"¿Hubo variación de costos entre Cotizado y Liquidado?"}
    eval_var -->|"SÍ (Con Variación)"| gen_dual["Genera Solicitud EDICIÓN OC (PENDIENTE) y Solicitud CERTIFICACIÓN OC (EN ESPERA ACTA)"]
    eval_var -->|"NO (Sin Variación)"| gen_cert["Genera Solicitud CERTIFICACIÓN OC (EN ESPERA ACTA)"]

    gen_dual --> reg_audit_aprob["Asienta bitácora transaccional en historial"]
    gen_cert --> reg_audit_aprob
    reg_audit_aprob --> toast_aprob["Muestra notificación de éxito MSG-FIJ-752"]
    toast_aprob --> remover_aprob["Remueve registro de la bandeja de validación"]
    remover_aprob --> fin_aprob(["🏁 Fin: Obra Terminada y Solicitudes OC Listas"])

    evaluar -->|"Botón Tacho (btnRechazarObra)"| abrir_rech["Abre Modal de Advertencia con ícono '!' (mdlConfirmacionRechazo)"]
    abrir_rech --> conf_rech{"¿El gestor confirma en la advertencia?"}
    conf_rech -->|"NO"| cancel_rech["Descarta advertencia sin aplicar cambios"]
    cancel_rech --> fin_cancel

    conf_rech -->|"SI (btnConfirmarRechazo)"| act_rech["Revierte obra al estado EN OBRA"]
    act_rech --> reg_audit_rech["Asienta rechazo y motivo en bitácora histórica"]
    reg_audit_rech --> sin_notif_eecc["Sin notificación automática a EECC (la contrata consulta en su bandeja)"]
    sin_notif_eecc --> toast_rech["Muestra confirmación visual en sesión al Gestor MSG-FIJ-753"]
    toast_rech --> remover_rech["Remueve registro de la bandeja de validación"]
    remover_rech --> fin_rech(["↩️ Fin: Obra en Campo para Subsanación"])
```

---

## 5. Prototipos y Estados de Interfaz To-Be

### 5.1 Modal de Aprobación Conforme (`mdlConfirmacionAprobacion`)
* **Cabecera Institucional Roja:** Diseñada con fondo rojo corporativo y texto en color blanco puro (`lblTituloModalAprobacion`), transmitiendo la trascendencia formal del cierre de obra. Contiene el ícono de descarte `"x"` (`btnCerrarXAprobacion`).
* **Cuerpo Descriptivo:** Texto central con espaciado generoso en tipografía regular e itálica (`lblCuerpoModalAprobacion`), advirtiendo: *"Al aceptar, se validará y se dará por terminada la obra."*.
* **Botonera de Decisión:**
  * Botón `"Cerrar"` (`btnCancelarAprobacion`): Fondo blanco con marco perimetral suave, cancela la acción.
  * Botón `"Aceptar"` (`btnConfirmarAprobacion`): Fondo azul marino destacado, confirma la acción transaccional.

### 5.2 Modal de Advertencia de Rechazo (`mdlConfirmacionRechazo`)
* **Ícono de Alerta Visual:** Círculo gráfico destacado en tonalidad naranja con un signo de exclamación central (`icoAdvertenciaRechazo`), ubicado en la parte superior central.
* **Títulos de Alerta:** Interrogante central en color oscuro (`lblTituloModalRechazo`: *"Esta seguro de realizar esta operacion??"*) complementada por la recomendación secundaria (`lblSubtituloModalRechazo`: *"Asegurese de validar la informacion"*).
* **Botonera Invertida de Seguridad:**
  * Botón `"SI"` (`btnConfirmarRechazo`): Ubicado a la izquierda en color azul marino para ratificar el dictamen.
  * Botón `"NO"` (`btnCancelarRechazo`): Ubicado a la derecha en tono coral/rojo para desistir de la reversión.

### 5.3 Estados Reactivos de Interfaz
* **Estado Reposo (Idle):** Botones en grilla activos. Modales ocultos.
* **Estado Procesando (Submitting):** Al presionar "Aceptar" o "SI", se bloquean inmediatamente todos los botones del modal y se despliega el spinner (`spnProcesandoAprobacion` o `spnProcesandoRechazo`), previniendo dobles envíos.
* **Estado Finalizado (Success):** Se cierra el modal automáticamente, se muestra la notificación toast en la esquina superior derecha y la fila procesada se desvanece de la grilla.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso 1: Aprobación de Obra con Variación Económica
* **Contexto:** La obra preliquidada en sala técnica registró partidas adicionales debidamente justificadas, resultando en un Monto Liquidado Final mayor al Monto Cotizado Inicial.
* **Secuencia:**
  1. El Gestor TDP audita las partidas en la grilla y verifica la justificación técnica.
  2. Pulsa el ícono de Check (`btnAprobarObra`).
  3. Se despliega el modal en fondo rojo `mdlConfirmacionAprobacion`.
  4. Presiona el botón `"Aceptar"` (`btnConfirmarAprobacion`).
  5. El sistema detecta la diferencia presupuestal, transiciona la obra al estado `Terminado` y genera automáticamente:
     - Solicitud de Edición de OC en estado `PENDIENTE`.
     - Solicitud de Certificación de OC en estado `EN ESPERA ACTA`.
  6. Se registra la auditoría y se despliega la notificación `MSG-FIJ-752`.
  7. El expediente sale de la bandeja de validación.

### 6.2 Caso de Uso 2: Aprobación de Obra sin Variación Económica
* **Contexto:** La obra preliquidada se ejecutó exactamente conforme al presupuesto original cotizado.
* **Secuencia:**
  1. El Gestor TDP constata que no hubo alteraciones en metrados ni partidas.
  2. Pulsa el ícono de Check (`btnAprobarObra`) y confirma en el modal.
  3. El sistema identifica montos idénticos, transiciona la obra a `Terminado` y genera de forma directa:
     - Solicitud de Certificación de OC en estado `EN ESPERA ACTA`.
  4. Se emite la notificación `MSG-FIJ-752` y la obra pasa al circuito de firmas.

### 6.3 Caso de Uso 3: Rechazo de Preliquidación por Discrepancia Técnica
* **Contexto:** Durante la auditoría se detecta omisión del informe fotográfico o metrados no conformes.
* **Secuencia:**
  1. El Gestor TDP decide devolver la obra a campo.
  2. Pulsa el ícono de Tacho de Basura (`btnRechazarObra`).
  3. Se despliega el diálogo emergente con ícono de exclamación `mdlConfirmacionRechazo`.
  4. Presiona el botón `"SI"` (`btnConfirmarRechazo`).
  5. El sistema invalida la preliquidación, revierte la obra a `En Obra` y asienta el evento en la bitácora.
  6. Se muestra en pantalla al gestor en sesión el toast `MSG-FIJ-753`; no se emite notificación automática a la contratista (la EECC debe ingresar a la plataforma y consultar sus Itemplans en su bandeja de consulta para detectar el retorno y subsanar los trabajos).

### 6.4 Caso de Uso 4: Cancelación en Modal
* **Contexto:** El gestor decide revisar una evidencia adicional antes de confirmar.
* **Secuencia:**
  1. El gestor tiene abierto el modal de aprobación o rechazo.
  2. Presiona `"Cerrar"`, `"NO"` o el ícono `"x"`.
  3. La ventana emergente se descarta y la obra se conserva inalterada en estado `Pre Liquidado`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-254 @smoke @happy_path @con_variacion
Scenario: Aprobación de obra con variación de costos y disparo dual de solicitudes OC
  Given el Gestor TDP con scope "fija:validacion_pin:write" visualiza una obra en estado "Pre Liquidado"
  And constata que existio variacion economica entre el monto cotizado original y el monto liquidado final
  When pulsa el boton con icono de Check ("btnAprobarObra") en la fila del Itemplan
  And presiona el boton "Aceptar" ("btnConfirmarAprobacion") en el modal "mdlConfirmacionAprobacion"
  Then el sistema procesa la transaccion atómica transicionando el Itemplan al estado "Terminado"
  And genera automaticamente la Solicitud de EDICION OC en estado PENDIENTE
  And genera automaticamente la Solicitud de CERTIFICACION OC en estado EN ESPERA ACTA
  And registra la bitacora inmutable de auditoria con usuario y fecha
  And muestra el mensaje oficial "MSG-FIJ-752"
  And remueve el registro de la bandeja de validacion.

@HU-FIJ-254 @happy_path @sin_variacion
Scenario: Aprobación de obra sin variación de costos y disparo directo de certificación OC
  Given el Gestor TDP valida una obra preliquidada donde el monto liquidado es identico al monto cotizado original
  When confirma la aprobacion en el modal "mdlConfirmacionAprobacion"
  Then el sistema transiciona la obra al estado "Terminado"
  And genera directamente y de forma unica la Solicitud de CERTIFICACION OC por el monto liquidado
  And asienta la bitacora de auditoria
  And despliega la notificacion oficial "MSG-FIJ-752"
  And retira la fila de la bandeja de validacion.

@HU-FIJ-254 @alternative @rechazo
Scenario: Rechazo de preliquidación técnica y reversión automática a estado En Obra
  Given el Gestor TDP detecta discrepancias de metrado o falta de evidencias en una obra preliquidada
  When pulsa el icono de Tacho de Basura ("btnRechazarObra") en la fila del Itemplan
  And confirma la operacion presionando el boton "SI" ("btnConfirmarRechazo") en el modal de advertencia "mdlConfirmacionRechazo"
  Entonces el sistema revierte de inmediato el estado del Itemplan a "En Obra"
  And registra el motivo y la reversion en la bitacora de auditoria
  And no emite notificaciones automaticas a la Empresa Colaboradora (la EECC verifica el retorno a "En Obra" ingresando a su bandeja en la plataforma para subsanar en campo)
  And retira la obra de la bandeja de validacion mostrando al gestor en sesion la alerta "MSG-FIJ-753".

@HU-FIJ-254 @negative @seguridad_sod
Scenario: Bloqueo de acceso y denegación de dictamen a operadores de contratistas EECC
  Given un usuario autenticado con perfil de Empresa Colaboradora (perfiles 127 o 107)
  When intenta invocar las acciones de aprobacion o rechazo de validacion PIN
  Then el sistema bloquea inmediatamente la operacion
  And despliega el mensaje de seguridad "MSG-FIJ-754".

@HU-FIJ-254 @alternative @cancel
Scenario: Cancelación de operación en modales de dictamen
  Given el gestor abrio el dialogo de aprobacion ("mdlConfirmacionAprobacion") o el dialogo de rechazo ("mdlConfirmacionRechazo")
  When presiona el boton "Cerrar" ("btnCancelarAprobacion") o el boton "NO" ("btnCancelarRechazo")
  Then el modal se cierra inmediatamente sin ejecutar mutaciones
  And el Itemplan permanece inalterado en estado "Pre Liquidado" en la grilla principal.
```

---

## 8. Evidencias Visuales As-Is y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
|---|---|---|
| [assets/iconos.png](assets/iconos.png) | Captura de la celda de la columna ACCIÓN en la grilla principal de la Bandeja de Validación PIN. | Valida la cuadrícula 2x2 de acciones operativas, identificando en la fila inferior el botón de Check en círculo gris (`btnAprobarObra`) y el botón de Tacho de Basura en color gris (`btnRechazarObra`). |
| [assets/Aprobar.png](assets/Aprobar.png) | Captura de pantalla real del diálogo modal de confirmación de aprobación (`mdlConfirmacionAprobacion`). | Valida la cabecera en fondo rojo con el título *"¿Está seguro de realizar esta acción?"*, botón superior de cierre "x", texto explicativo *"Al aceptar, se validará y se dará por terminada la obra."*, botón blanco `"Cerrar"` (`btnCancelarAprobacion`) y botón azul marino `"Aceptar"` (`btnConfirmarAprobacion`). |
| [assets/Rechazar.png](assets/Rechazar.png) | Captura de pantalla real del diálogo modal emergente de advertencia de rechazo (`mdlConfirmacionRechazo`). | Valida el ícono circular naranja con signo de exclamación `!`, el título principal *"Esta seguro de realizar esta operacion??"*, el subtítulo descriptivo *"Asegurese de validar la informacion"*, el botón azul marino `"SI"` (`btnConfirmarRechazo`) y el botón rojo/coral `"NO"` (`btnCancelarRechazo`). |

---

## 9. Dependencias e Integraciones Funcionales

* **Pre-requisitos Funcionales:**
  * `HU-FIJ-252`: Consulta, filtrado y visualización de la bandeja de validación PIN en estado `Pre Liquidado`.
  * `HU-FIJ-253`: Auditoría técnica de partidas y descarga de evidencias documentales/fotográficas adjuntas.
* **Integraciones Downstream:**
  * **Hito 9.8 / 9.9:** Integración con ROBOTOC y SAP ERP para el procesamiento y atención de las Solicitudes de Edición de OC y Certificación de OC generadas.
  * **Hito 9.10:** Integración con la Bandeja de Firmas Digitales para el circuito cuatripartito de aprobación de actas (`RN-FIJ-020`).
  * **Seguimiento de Contrata EECC (Consulta en Bandejas):** Tras el rechazo, el Itemplan queda disponible en estado `En Obra` dentro de la bandeja de consulta de la EECC en la plataforma (no se emiten notificaciones automáticas; la contratista consulta su bandeja periódicamente para tomar conocimiento y reprogramar la subsanación en campo).

---

## 10. Quality Gates Funcionales y Criterios de Aceptación de Entrega

* **Definition of Ready (DoR):**
  * Insumo funcional homologado con evidencias visuales en producción (`assets/iconos.png`, `assets/Aprobar.png`, `assets/Rechazar.png`).
  * Reglas de negocio catalogadas en SSOT (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-003`, `RN-FIJ-011`, `RN-FIJ-015`).
  * Separación estricta de responsabilidades (SoD) validada entre perfiles de gestión TDP y contratistas EECC.
* **Definition of Done (DoD):**
  * Especificación funcional pura sin código de presentación HTML ni entidades de base de datos.
  * Escenarios BDD Gherkin automatizables sin ambigüedades.
  * Diagrama de flujo nativo Mermaid sin errores de renderizado.
  * Aprobación del analista funcional responsable y validación por Integratel.
