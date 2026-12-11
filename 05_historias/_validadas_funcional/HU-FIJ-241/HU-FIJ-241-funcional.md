---
id: HU-FIJ-241
title: "Especificación Funcional: Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-011
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-241 — Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_REDES_JEFE`, `CALIDAD_JEFE`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Seleccionar una cotización auditada en la bandeja de aprobación de Planta Interna (`/aprobInterna`) mediante el botón "Validación" (ícono check), desplegar el diálogo modal "SELECCIONAR UNA OPCIÓN", presionar el botón "Aprobar" (denominado "validar" en el sistema As-Is legado), y confirmar en el diálogo emergente ("¿Desea aprobar la cotizacion?") pulsando "SI",
* **Para:** Formalizar la aprobación técnica y económica de las partidas evaluadas, congelar los montos de Mano de Obra y Materiales, y generar automáticamente la Solicitud de Creación de Orden de Compra (OC) en estado `PENDIENTE` para su posterior atención en SAP ERP por ROBOTOC/GETEC, manteniendo el Itemplan en estado `DISEÑO` hasta la atención de la OC (Hito 9.5) para su transición a `EN OBRA`.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

Dentro del flujo de Planta Interna ([planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md)), el Hito 9.3 constituye el punto de control financiero obligatorio previo a cualquier imputación contable o emisión de compromisos de pago. Una vez que el gestor fiscaliza las partidas y verifica que las cantidades, precios unitarios y factores de baremo son conformes ([HU-FIJ-240](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-240/HU-FIJ-240-funcional.md)), se requiere un mecanismo resolutivo atómico que formalice el dictamen aprobatorio.

La aprobación formal económica produce dos efectos indispensables:
1. **Congelamiento de Costos:** Los valores económicos de Mano de Obra (MO) y Materiales (MAT) quedan bloqueados para prevenir alteraciones posteriores por la empresa colaboradora.
2. **Disparo Automático de Solicitud de Compra:** Se genera de forma inmediata la Solicitud de Creación de Orden de Compra (OC) con un código correlativo anual unívoco, dejándola en cola de atención operativa para los sistemas de compras corporativas (ROBOTOC / GETEC ante SAP ERP).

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
|        (#btnAprobar - As-Is: validar)     (#btnRechazar - Deriva a HU-242)    (#btnCancelarModal)                                        |
|                                                                                                                                          |
+------------------------------------------------------------------------------------------------------------------------------------------+
```

#### B. Modal de Confirmación de Aprobación (`mdlConfirmacionAprobacion` - Evidencia `assets/Aprobación.png`)
```text
+------------------------------------------------------------------------------------------------------------------------------------------+
| [DIÁLOGO MODAL: CONFIRMACIÓN DE APROBACIÓN] (mdlConfirmacionAprobacion)                                                                  |
+------------------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                          |
|                                                  ( ? )  [Ícono Circular Azul de Pregunta]                                                |
|                                                                                                                                          |
|                                              Desea aprobar la cotizacion?                                                                |
|                                         Asegurese de validar la informacion!                                                             |
|                                                                                                                                          |
|                                         [ SI ]                     [ NO ]                                                                |
|                                (#btnConfirmarAprobarSi)     (#btnConfirmarAprobarNo)                                                     |
|                                                                                                                                          |
+------------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Matriz de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `btnValidacion` | Botón de Ícono | Sí | Botón de check ubicado en la columna Acción de `tblCotizacionesPin`. Formalizado en el To-Be como **"Validación"** (As-Is: 'Aprobación'). Dispara `onClick`. | Abre el diálogo modal `mdlSeleccionarOpcion` para la cotización seleccionada. |
| `mdlSeleccionarOpcion` | Diálogo Modal Emergente | Sí | Modal de selección inicial con cabecera azul y título "SELECCIONAR UNA OPCIÓN" (`assets/Validación.png`). | Presenta backdrop bloqueante y despliega los botones `btnAprobar`, `btnRechazar` y `btnCancelarModal`. |
| `btnAprobar` | Botón de Acción | Sí | Botón de aprobación. Formalizado en el To-Be como **"Aprobar"** (en As-Is figuraba como *"validar"*). Dispara `onClick`. | Abre el diálogo modal de confirmación `mdlConfirmacionAprobacion`. |
| `btnRechazar` | Botón de Acción (Coral/Rojo) | Sí | Botón de rechazo dentro del modal de opciones de validación. Dispara `onClick`. | Abre directamente el diálogo de confirmación `mdlConfirmacionRechazo`, derivando la transacción a [HU-FIJ-242](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-242/HU-FIJ-242-funcional.md). |
| `mdlConfirmacionAprobacion` | Diálogo Modal de Confirmación | Sí | Diálogo con ícono `?`, título *"¿Desea aprobar la cotizacion?"* y advertencia *"Asegurese de validar la informacion!"* (`assets/Aprobación.png`). | Bloquea la pantalla y despliega las opciones binarias `[SI]` y `[NO]`. |
| `btnConfirmarAprobarSi` | Botón de Acción Principal | Sí | Dispara la confirmación del dictamen aprobatorio ("SI"). Dispara `onClick`. | Bloquea los controles, activa `spnProcesandoAprobacion`, congela costos y genera la Solicitud de OC en backend. |
| `btnConfirmarAprobarNo` | Botón Secundario | Sí | Cancela la confirmación ("NO"). Dispara `onClick`. | Cierra `mdlConfirmacionAprobacion` y retorna al modal de selección `mdlSeleccionarOpcion`. |
| `btnCancelarModal` | Botón Secundario | Sí | Cancela la operación y cierra el modal de selección. Dispara `onClick`. | Cierra `mdlSeleccionarOpcion` sin mutar el estado de la obra ni registrar información. |
| `spnProcesandoAprobacion` | Spinner de Progreso | No | Indicador visual animado de espera durante el procesamiento de la transacción. | Deshabilita los botones del modal para evitar envíos concurrentes o doble submit. |
| `tstNotificacionExito` | Notificación Toast | Sí | Alerta flotante de confirmación tras la aprobación exitosa. | Despliega el mensaje `MSG-FIJ-716` con el código correlativo de la Solicitud de OC generada. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Funciones):** El dictamen resolutivo de cotizaciones está reservado estrictamente al universo cerrado de 14 perfiles técnicos autorizados de Telefónica / Integratel que cuenten con el Permiso DB ID 59 (`Bandeja Aprobación - PIN`). Prohibición expresa y absoluta a perfiles de contratas colaboradoras EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [127] y `DESPLIEGUE_REDES_CONTRATAS` [107]). La empresa que formula la propuesta económica tiene prohibido auto-aprobarse costos o emitir solicitudes de compra.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Todo dictamen aprobatorio debe registrar de forma obligatoria e inmutable la bitácora transaccional con la estampa de tiempo, identificador del usuario gestor, montos aprobados (MO, MAT, Total), estado previo, estado resultante y código correlativo de la Solicitud de OC emitida.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** El Itemplan debe encontrarse activo en estado canónico `DISEÑO` (`ID 2`) con su cotización/PTR pendiente de dictamen para poder ser procesado.
* **`RN-FIJ-002` (Aprobación Obligatoria de Cotización por Integratel):** Queda estrictamente prohibido generar una Solicitud de Creación de OC si la cotización no cuenta con la aprobación expresa del Gestor TDP. Asimismo, se valida algorítmicamente que el Itemplan no cuente con una solicitud previa activa en estado `PENDIENTE`.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Al ser una obra ejecutada en recintos cerrados (centrales telefónicas, salas técnicas y MDFs), una vez aprobada la cotización, generada la solicitud de OC en `PENDIENTE` y atendida esta en SAP ERP (Hito 9.5), el flujo operativo no requiere licencias de vía pública y transiciona directamente al estado `EN OBRA`.

### 3.2 Mensajería Oficial del Sistema (SSOT)

* `MSG-FIJ-716`: `"Cotización de Planta Interna aprobada con éxito. Solicitud de OC generada: {cod_solicitud}."` (Notificación de confirmación exitosa con código correlativo anual).
* `MSG-FIJ-713`: `"El Itemplan ya cuenta con una solicitud de creación de OC previa en trámite."` (Notificación de bloqueo por duplicidad de solicitud).
* `MSG-FIJ-711`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Alerta de bloqueo por infracción de perfil o política SoD).
* `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Alerta de expiración de sesión del usuario).
* `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Alerta de falta de permisos de escritura para dictamen).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Flujo del Dictamen Aprobatorio (Flowchart Mermaid)

```mermaid
flowchart TD
    start(["🟢 Inicio: Auditoría Conforme en Grilla Principal"]) --> click_btn["Gestor TDP presiona botón 'Validación' [✔] en columna Acción (btnValidacion)"]
    
    click_btn --> open_modal["Sistema abre modal 'SELECCIONAR UNA OPCIÓN' (mdlSeleccionarOpcion)"]
    
    open_modal --> select_option{"¿Qué opción selecciona el Gestor?"}
    
    select_option -->|"Botón 'Aprobar'"| choose_approve["Gestor presiona botón 'Aprobar' (btnAprobar - As-Is: validar)"]
    choose_approve --> open_confirm["Sistema despliega diálogo de confirmación (mdlConfirmacionAprobacion): '¿Desea aprobar la cotizacion? Asegurese de validar la informacion!' [SI] [NO]"]
    
    open_confirm --> click_confirm{"¿Confirma aprobación?"}
    click_confirm -->|"Clic en 'SI'"| show_spinner["Sistema activa spinner (spnProcesandoAprobacion) y bloquea botones"]
    click_confirm -->|"Clic en 'NO'"| open_modal
    
    show_spinner --> validate_pre{"¿Existe solicitud OC previa en estado PENDIENTE?"}
    
    validate_pre -->|"Sí (Conflicto)"| show_err_dup["🔴 Error 409: Alerta MSG-FIJ-713 - Solicitud previa en trámite"]
    show_err_dup --> end_dup(["🔴 Fin: Transacción abortada sin cambios"])
    
    validate_pre -->|"No (Conforme)"| execute_tx["Sistema ejecuta transacción atómica de aprobación"]
    execute_tx --> freeze_costs["1. Congelar montos evaluados: Valor MO y Valor MAT"]
    freeze_costs --> gen_correlativo["2. Generar código correlativo de Solicitud de OC (ej. 2026-06-02159)"]
    gen_correlativo --> insert_sol["3. Registrar Solicitud de Creación OC en estado PENDIENTE"]
    insert_sol --> update_state["4. Mantener Itemplan en DISEÑO y marcar cotización/PTR como aprobada"]
    update_state --> log_audit["5. Registrar bitácora inmutable de auditoría"]
    
    log_audit --> close_modal["Cerrar diálogos modales automáticamente"]
    close_modal --> toast_ok["Mostrar notificación Toast (tstNotificacionExito) con MSG-FIJ-716"]
    toast_ok --> refresh_grid["Remover registro de la grilla de pendientes sin recargar página"]
    refresh_grid --> end_ok(["🟢 Fin: Obra en cola para atención en SAP ERP por ROBOTOC / GETEC"])
    
    select_option -->|"Botón 'Rechazar'"| click_rechazar["Gestor presiona botón 'Rechazar' (btnRechazar)"]
    click_rechazar --> open_confirm_rechazo["Sistema despliega directamente diálogo de confirmación (mdlConfirmacionRechazo): '¿Desea rechazar la cotizacion? Asegurese de validar la informacion!' [SI] [NO]"]
    open_confirm_rechazo --> click_confirm_rechazo{"¿Confirma rechazo?"}
    click_confirm_rechazo -->|"Clic en 'SI'"| deriv_rechazo["Deriva a flujo de Dictamen de Rechazo y Retorno a EECC (HU-FIJ-242)"]
    click_confirm_rechazo -->|"Clic en 'NO'"| open_modal
    deriv_rechazo --> end_rechazo(["🟠 Fin: Desestimación y devolución a EECC atendida en HU-FIJ-242"])
    
    select_option -->|"Botón 'Cancelar'"| click_cancel["Gestor presiona botón 'Cancelar' (btnCancelarModal)"]
    click_cancel --> close_modal_cancel["Cerrar modal sin registrar cambios"]
    close_modal_cancel --> end_cancel(["⚪ Fin: Cotización inalterada en la grilla"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Ciclo de Vida y Transición de Estados de la Obra

* **Estado Origen:** Itemplan en `DISEÑO` (`ID 2`) con cotización/PTR pendiente de validación (badge visual ámbar `Pendiente de Validación`, correspondiente al código `01`).
* **Evento Disparador:** Selección de `"Aprobar"` y confirmación `"SI"` en el modal `mdlConfirmacionAprobacion`.
* **Estado Resultante:** El Itemplan **conserva el estado `DISEÑO` (`ID 2`)**, la cotización/PTR queda marcada como aprobada con montos congelados y la Solicitud de Creación OC nace en estado **`PENDIENTE`** (transicionará a `EN OBRA` [`ID 3`] cuando ROBOTOC/GETEC atienda la OC en SAP ERP en el Hito 9.5).
* **Impacto en Grilla:** La fila procesada es retirada de forma reactiva de la bandeja `/aprobInterna`, reduciendo el contador de expedientes pendientes.

### 5.2 Estructura y Generación de la Solicitud de Creación de OC

Al aprobarse la cotización, el sistema genera una Solicitud de Creación de Orden de Compra con las siguientes especificaciones funcionales de negocio:
* **Código Correlativo Anual:** Formato normalizado `YYYY-MM-XXXXX` (ejemplo: `2026-06-02159`), donde `YYYY` es el año operativo, `MM` el mes cronológico y `XXXXX` el secuencial cronológico unívoco.
* **Monto Imputado:** Corresponde exactamente al Importe Total General consolidado de la cotización:
  $$\text{Monto Imputado OC} = \text{Valor MO Validado} + \text{Valor MAT Validado}$$
* **Estado de la Solicitud:** `PENDIENTE` (listo para lectura e ingesta por el componente robótico ROBOTOC o gestores comerciales de GETEC).
* **Tipo de Solicitud:** `CREACION_OC`.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Aprobación Exitosa y Emisión de Solicitud de OC)
1. El gestor TDP autorizado visualiza la cotización del Itemplan `26-6993469121` en la grilla `/aprobInterna` con Valor MAT `S/ 1,450.00`, Valor MO `S/ 2,830.00` y Total `S/ 4,280.00`.
2. El gestor presiona el botón **"Validación"** (`btnValidacion`) con ícono check en la columna Acción.
3. El sistema despliega el modal `mdlSeleccionarOpcion` con el título **"SELECCIONAR UNA OPCIÓN"** (evidencia `assets/Validación.png`).
4. El gestor hace clic en el botón **"Aprobar"** (`btnAprobar`, rotulado en el As-Is como *"validar"*).
5. El sistema despliega el diálogo modal de confirmación `mdlConfirmacionAprobacion` con la pregunta *"¿Desea aprobar la cotizacion?"* y advertencia *"Asegurese de validar la informacion!"* (evidencia `assets/Aprobación.png`).
6. El gestor presiona el botón **"SI"** (`btnConfirmarAprobarSi`).
7. El sistema activa el spinner `spnProcesandoAprobacion` deshabilitando los controles para prevenir doble submit.
8. El sistema verifica que no existan solicitudes previas activas (`RN-FIJ-002`), congela los montos evaluados, genera el código correlativo anual `2026-06-02159`, registra la Solicitud de OC por `S/ 4,280.00` en estado `PENDIENTE`, marca la cotización/PTR como aprobada manteniendo el Itemplan en `DISEÑO` y registra la auditoría en la bitácora.
9. El sistema cierra los modales, muestra la notificación toast con `MSG-FIJ-716` indicando el código `2026-06-02159` y retira el Itemplan de la grilla de pendientes.

### 6.2 Caso de Uso de Excepción (Conflicto por Solicitud de OC Previa en Trámite)
1. El gestor intenta aprobar una cotización para un Itemplan que ya cuenta con una solicitud de compra previa registrada en estado `PENDIENTE`.
2. Al pulsar **"SI"** en el diálogo de confirmación, el sistema intercepta la condición algorítmica de duplicidad (`RN-FIJ-002`).
3. El sistema aborta la transacción, detiene el spinner y despliega el mensaje de bloqueo `MSG-FIJ-713`.
4. No se genera ninguna solicitud adicional ni se alteran los costos ni el estado de la obra.

### 6.3 Caso de Uso de Excepción (Intento de Dictamen por Perfil No Autorizado o Contrata SoD)
1. Un usuario autenticado perteneciente a una empresa contratista (`TERRITORIO_INGENIERIA_CONTRATAS`) o sin el permiso DB 59 intenta ejecutar la acción de dictamen.
2. El sistema identifica la violación de política de segregación de funciones (`RN-GLO-001`).
3. El sistema bloquea inmediatamente la acción emitiendo el mensaje `MSG-FIJ-711` impidiendo cualquier persistencia transaccional.

### 6.4 Caso de Uso Alternativo (Cancelación de Modal de Selección o Confirmación)
1. El gestor abre el modal de opciones `mdlSeleccionarOpcion` o el diálogo de confirmación `mdlConfirmacionAprobacion`.
2. Tras revisar la información, decide no proseguir y presiona el botón `btnConfirmarAprobarNo` ("NO") o `btnCancelarModal` ("Cancelar").
3. El sistema cierra las ventanas emergentes de forma inmediata.
4. No se envían instrucciones de persistencia y el Itemplan permanece inalterado en estado `DISEÑO` con su cotización pendiente en la grilla principal.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-241 @smoke @happy_path
Escenario: Aprobación exitosa de cotización y generación automática de Solicitud de OC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" visualiza la cotización del Itemplan "26-6993469121" en la grilla
  Y la cotización tiene Valor MAT "S/ 1,450.00", Valor MO "S/ 2,830.00" y Total "S/ 4,280.00"
  Cuando hace clic en el botón "Validación" en la columna Acción
  Y en el modal "SELECCIONAR UNA OPCIÓN" presiona el botón "Aprobar"
  Y en el diálogo emergente de confirmación presiona el botón "SI"
  Entonces el sistema ejecuta la transacción atómica congelando los montos económicos
  Y genera una Solicitud de Creación de OC en estado "PENDIENTE" con código correlativo anual por "S/ 4,280.00"
  Y mantiene el estado del Itemplan en "DISEÑO" marcando la cotización/PTR como aprobada
  Y registra la bitácora transaccional con el ID del gestor y timestamp
  Y cierra el modal y muestra la notificación "MSG-FIJ-716" conteniendo el código de la solicitud de OC
  Y remueve el Itemplan de la lista de cotizaciones pendientes en la grilla.

@HU-FIJ-241 @negative @business_rule
Escenario: Bloqueo por existencia de solicitud de creación de OC previa en trámite
  Dado que el gestor intenta aprobar la cotización de un Itemplan que ya posee una solicitud de OC previa en estado PENDIENTE
  Cuando presiona "SI" en el diálogo de confirmación de aprobación
  Entonces el sistema intercepta la condición algorítmica de integridad (RN-FIJ-002)
  Y rechaza la transacción con código de conflicto de negocio
  Y muestra en pantalla la alerta de bloqueo "MSG-FIJ-713"
  Y no genera ninguna solicitud duplicada ni modifica el estado de la obra.

@HU-FIJ-241 @negative @security
Escenario: Intento de dictamen sin permisos de escritura o rol de contrata (SoD)
  Dado que un usuario sin el scope "fija:aprobacion_pin:write" intenta invocar la acción de dictamen
  Cuando envía la petición de aprobación
  Entonces el sistema responde bloqueando la acción por segregación de funciones
  Y muestra el mensaje oficial "MSG-FIJ-711" impidiendo cualquier persistencia transaccional.

@HU-FIJ-241 @alternative @cancel
Escenario: Cancelación de la acción de dictamen en el modal
  Dado que el gestor abrió el modal de selección de opción o confirmación de aprobación
  Cuando presiona el botón "NO" o "Cancelar"
  Entonces los diálogos se cierran inmediatamente sin realizar modificaciones
  Y el Itemplan permanece en estado "DISEÑO" con su cotización pendiente de dictamen en la grilla principal.
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Validación.png`](assets/Validaci%C3%B3n.png) | Captura de pantalla real del modal `SELECCIONAR UNA OPCIÓN` desplegado al presionar el botón "Validación" en la grilla. | Valida la cabecera azul institucional, los botones de acción resolutiva `[validar]` (formalizado en To-Be como `[Aprobar]`), `[Rechazar]` y `[Cancelar]`. |
| [`assets/Aprobación.png`](assets/Aprobaci%C3%B3n.png) | Captura de pantalla real del diálogo de confirmación `¿Desea aprobar la cotizacion?` desplegado tras pulsar "Aprobar". | Valida el ícono circular `?`, el texto principal `Desea aprobar la cotizacion?`, el mensaje secundario `Asegurese de validar la informacion!` y los botones binarios `[ SI ]` y `[ NO ]`. |
| [`assets/Filtros y tabla principal.png`](assets/Filtros%20y%20tabla%20principal.png) | Captura de pantalla real de la Bandeja de Aprobación PIN en producción (`/aprobInterna`). | Valida la columna `ACCIÓN` con el botón de check circular `[✔]` ("Validación") junto al botón `[$]`, los datos de la fila y el estado base pendiente de dictamen. |
| [`assets/Detalle Cotización.png`](assets/Detalle%20Cotizaci%C3%B3n.png) | Captura de pantalla real del modal de auditoría de cotización. | Valida el desglose previo de partidas técnicas que sustenta la decisión aprobatoria del gestor y los importes consolidados de Mano de Obra y Materiales a congelar en la Solicitud de OC. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores:**
  * [HU-FIJ-240](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-240/HU-FIJ-240-funcional.md) (Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación).
* **Flujos Sucesores:**
  * `HU-FIJ-242`: Dictamen de Rechazo de Cotización PIN y Retorno Automático a la EECC.
  * Hito 9.4 de Planta Interna: Atención y formalización de Orden de Compra ante SAP ERP por ROBOTOC y gestores de GETEC.
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo de actores, roles RBAC y scopes OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Insumo de levantamiento avanzado formalizado, roles RBAC homologados con Permiso DB 59, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002` y `RN-FIJ-011` catalogadas, wireframes del modal `mdlDictamenAprobacion` consistentes con el flujo oficial `FL-FIJ-RT-APROBINTERNA`.
* **DoD Funcional:** 4 criterios BDD Gherkin especificados, validación de políticas SoD incorporada, especificación sin entidades de base de datos cumpliendo la directiva Poka-Yoke de separación funcional, suite documental generada con status `Generated`.
