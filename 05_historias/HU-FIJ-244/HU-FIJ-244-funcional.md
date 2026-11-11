---
id: HU-FIJ-244
title: "Especificación Funcional: Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-017
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-244 — Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas DETALLE IP y PLAN DE OBRA

## 1. Declaración de la Historia de Usuario

* **Como:** Operador de Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) autorizado con Permiso DB ID 96 (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Hacer clic en el botón con ícono de lupa ubicado en la columna "VER LOG" de la grilla principal de la Bandeja de Cotización (`/bandejaCotizacion`), desplegar la ventana modal interactiva titulada "ITEMPLAN: [CÓDIGO_ITEMPLAN]" estructurada estrictamente en dos pestañas temáticas ("DETALLE IP" y "PLAN DE OBRA"), e inspeccionar las fechas operativas clave de la obra y su bitácora histórica de intervenciones,
* **Para:** Auditar integralmente los antecedentes operativos del expediente, verificar plazos normativos contractuales y revisar observaciones técnicas emitidas en intervenciones previas sin abandonar la vista de la grilla principal ni alterar los filtros activos.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el marco del ciclo de vida de Planta Interna (Hito 9.2: Cotización de la Obra en `FL-FIJ-RT-BANDEJACOTIZACION`), tanto la empresa colaboradora como el gestor de supervisión de Integratel requieren auditar de forma inmediata los antecedentes del expediente antes de formular o evaluar cotizaciones técnicas. Esta necesidad surge particularmente cuando un expediente ha sido objeto de observaciones o rechazos previos en la etapa de aprobación, o cuando se precisa contrastar la fecha de inicio programada frente a la fecha límite prevista de ejecución.

El modal interactivo resuelve esta necesidad consolidando en un único diálogo emergente:
1. **Fechas Críticas de Planta Interna:** Resumen visual del ciclo temporal de la obra (creación, inicio programado, previsión de culminación, término físico y preliquidación).
2. **Bitácora Transaccional Inmutable:** Detalle cronológico de acciones ejecutadas sobre el expediente, identificando al usuario responsable, la fecha exacta y las observaciones técnicas ingresadas.

### 2.1 Disposición Visual del Modal de Trazabilidad (Wireframe Conceptual Markdown)

```text
+------------------------------------------------------------------------------------------------------------------------+
| [VENTANA MODAL: ITEMPLAN: 26-9913427334] (#mdlAuditoriaTrazabilidad)                                               [X] |
+------------------------------------------------------------------------------------------------------------------------+
| PESTAÑAS DE NAVEGACIÓN:                                                                                                |
| [  DETALLE IP  ] (#tabDetalleIp)             [  PLAN DE OBRA  ] (#tabPlanObra)                                         |
+------------------------------------------------------------------------------------------------------------------------+
| VISTA ACTIVA: PESTAÑA 1 - DETALLE IP                                                                                   |
|                                                                                                                        |
| TABLERO RESUMEN DE FECHAS CRÍTICAS OPERATIVAS (Detalle IP.png):                                                        |
| • FECHA DE CREACION:         2024-04-25 (#lblFechaCreacion)                                                            |
| • FECHA DE INICIO:           2024-04-26 (#lblFechaInicio)                                                              |
| • FECHA PREV. EJEC.:         2024-05-26 (#lblFechaPrevEjec)                                                            |
| • FECHA TERMINO:             - (#lblFechaTermino)                                                                      |
| • FECHA PRE LIQUIDACION:     - (#lblFechaPreLiquidacion)                                                               |
+------------------------------------------------------------------------------------------------------------------------+
| VISTA ACTIVA: PESTAÑA 2 - PLAN DE OBRA                                                                                 |
|                                                                                                                        |
| BITÁCORA TRANSACCIONAL DE MOVIMIENTOS (tblLogPlanObra):                                                                |
| +---------------------+-----------------------+---------------------+------------------------------------------------+ |
| | ACCIÓN              | USUARIO               | FECHA REGISTRO      | OBSERVACIONES                                  | |
| +---------------------+-----------------------+---------------------+------------------------------------------------+ |
| | CREACION            | TDP_GESTOR_01         | 2026-08-17 10:25:00 | Alta formal en Registro Obra PIN               | |
| | RECHAZO_COTIZACION  | TDP_SUPERVISOR_02     | 2026-08-25 16:10:12 | Partidas de materiales exceden metrado de sala | |
| +---------------------+-----------------------+---------------------+------------------------------------------------+ |
|                                                                                                                        |
| [Cerrar / x] (#btnCerrarModalAuditoria)                                                                                |
+------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Matriz de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `btnVerLog` | Botón de Ícono | Sí | Botón con ícono de lupa en la columna "VER LOG" de la grilla principal. Dispara `onClick`. | Captura el identificador del Itemplan de la fila, activa `spnCargaTrazabilidad` y abre el diálogo modal `mdlAuditoriaTrazabilidad`. |
| `mdlAuditoriaTrazabilidad` | Modal Emergente | Sí | Diálogo modal interactivo contenedor de trazabilidad. | Presenta backdrop bloqueante. Cabecera dinámica con formato: "ITEMPLAN: [CÓDIGO_ITEMPLAN]". Soporta cierre mediante tecla Escape o clic en backdrop si está habilitado. |
| `tabGroupTrazabilidad` | Contenedor de Pestañas | Sí | Componente agrupador de pestañas reactivas (`mat-tab-group`). Dispara `onTabChange`. | Contiene estrictamente 2 pestañas: "DETALLE IP" y "PLAN DE OBRA". Mantiene la pestaña seleccionada durante la sesión del modal. |
| `tabDetalleIp` | Pestaña de Navegación | Sí | Pestaña 1: Tablero con las 5 fechas clave de Planta Interna (`Detalle IP.png`). | Presenta las tarjetas resumen con las estampas de tiempo del ciclo operativo. |
| `lblFechaCreacion` | Etiqueta Informativa | Sí | Muestra la FECHA DE CREACION del expediente en la plataforma. | Solo lectura. Formato estándar `YYYY-MM-DD` (ej. `2024-04-25`). |
| `lblFechaInicio` | Etiqueta Informativa | Sí | Muestra la FECHA DE INICIO programada para el arranque de la obra. | Solo lectura. Formato estándar `YYYY-MM-DD` (ej. `2024-04-26`). |
| `lblFechaPrevEjec` | Etiqueta Informativa | Sí | Muestra la FECHA PREV. EJEC. comprometida para culminación. | Solo lectura. Formato estándar `YYYY-MM-DD` (ej. `2024-05-26`). |
| `lblFechaTermino` | Etiqueta Informativa | No | Muestra la FECHA TERMINO física de los trabajos. | Solo lectura. Muestra `-` si la obra se encuentra en formulación o ejecución abierta. |
| `lblFechaPreLiquidacion` | Etiqueta Informativa | No | Muestra la FECHA PRE LIQUIDACION del expediente. | Solo lectura. Muestra `-` si la obra aún no ha sido remitida a preliquidación. |
| `tabPlanObra` | Pestaña de Navegación | Sí | Pestaña 2: Bitácora transaccional histórica (`Plan de Obra.png`). | Despliega la tabla cronológica de eventos de auditoría de la obra. |
| `tblLogPlanObra` | Grilla DataTable | Sí | Tabla interactiva de eventos históricos de la obra. | Columnas obligatorias: ACCIÓN, USUARIO, FECHA REGISTRO, OBSERVACIONES. Ordenada descendentemente por fecha. |
| `btnCerrarModalAuditoria` | Botón de Ícono | Sí | Botón "x" en la esquina superior derecha del modal. Dispara `onClick`. | Cierra la ventana modal y restituye el foco a la celda de la grilla principal, preservando la página y filtros activos. |
| `spnCargaTrazabilidad` | Spinner de Progreso | No | Indicador animado durante la consulta asíncrona de datos. | Se muestra centrado en el modal mientras se descargan las fechas y la bitácora histórica. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Funciones):** El acceso a la Bandeja de Cotización y a la consulta de trazabilidad exige contar con el **Permiso DB ID `96` (`Bandeja Cotización PIN`)**. Este permiso habilita a las contratas colaboradoras titulares (`TERRITORIO_INGENIERIA_CONTRATAS` [127]) y a los perfiles de supervisión y gestión de Integratel TDP ([144, 145, 110, 119, 132, 126, 106, 149]). Los usuarios sin este permiso tienen bloqueada la invocación del endpoint de trazabilidad.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** La bitácora desplegada en la pestaña "PLAN DE OBRA" es de solo lectura y estrictamente inmutable. Refleja fielmente la totalidad de las intervenciones registradas en el historial de la obra, incluyendo altas, cambios de estado, cotizaciones registradas, rechazos técnicos y validaciones.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** La consulta de trazabilidad solo puede ejecutarse sobre un código de Itemplan formalmente existente y registrado en el sistema.
* **`RN-FIJ-017` (Aislamiento Territorial y Seguridad por Contrata):** Si el usuario autenticado pertenece a una Empresa Colaboradora (EECC), el sistema valida mandatoriamente que el Itemplan consultado esté asignado a su propia razón social. Se bloquea cualquier intento de inspeccionar expedientes asignados a contratas distintas.

### 3.2 Mensajería Oficial del Sistema (SSOT)

* `MSG-FIJ-722`: `"Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."` (Perfil sin permiso DB 96 asignado).
* `MSG-FIJ-721`: `"Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada."` (Usuario EECC sin pertenencia de empresa válida o intento de acceso a obra ajena).
* `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado durante la operación).
* `MSG-GLO-004`: `"El Itemplan especificado no existe o no se encuentra activo."` (Código de obra inexistente o desestimado).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Flujo del Modal de Auditoría y Trazabilidad (Flowchart Mermaid)

```mermaid
flowchart TD
    start(["🟢 Inicio: Usuario en Grilla de Bandeja de Cotización"]) --> click_lupa["Usuario presiona botón con ícono de lupa en columna 'VER LOG' (btnVerLog)"]
    
    click_lupa --> show_spin["Sistema despliega modal con spinner de carga (spnCargaTrazabilidad)"]
    show_spin --> val_permiso{"¿Usuario cuenta con Permiso DB ID 96?"}
    
    val_permiso -->|"No"| err_403["🔴 Error 403 Forbidden: MSG-FIJ-722"]
    err_403 --> fin_error(["🔴 Fin: Modal no carga y alerta al usuario"])
    
    val_permiso -->|"Sí"| val_contrata{"¿Es usuario EECC y la obra le pertenece?"}
    val_contrata -->|"No (Obra ajena)"| err_isol["🔴 Error 403 Forbidden: MSG-FIJ-721 (RN-FIJ-017)"]
    err_isol --> fin_error
    
    val_contrata -->|"Sí (Autorizado)"| load_data["Sistema recupera fechas de Planta Interna y bitácora histórica"]
    load_data --> render_modal["Renderizar modal 'ITEMPLAN: [CÓDIGO]' con 2 pestañas (#mdlAuditoriaTrazabilidad)"]
    
    render_modal --> user_tab{"¿Qué pestaña selecciona el usuario?"}
    
    user_tab -->|"Pestaña 'DETALLE IP'"| show_ip["Visualizar tablero de 5 fechas críticas: Creación, Inicio, Prev. Ejec., Término y Pre Liquidación (tabDetalleIp)"]
    
    user_tab -->|"Pestaña 'PLAN DE OBRA'"| show_log["Visualizar grilla cronológica de intervenciones: Acción, Usuario, Fecha y Observaciones (tblLogPlanObra)"]
    
    show_ip --> check_more{"¿Desea cambiar de pestaña o cerrar?"}
    show_log --> check_more
    
    check_more -->|"Cambiar pestaña"| user_tab
    check_more -->|"Pulsar botón 'x'"| click_close["Usuario pulsa botón 'x' (btnCerrarModalAuditoria)"]
    
    click_close --> close_modal["Cerrar modal y restituir foco a la grilla principal"]
    close_modal --> keep_state["Preservar filtros de cabecera, página activa y buscador rápido"]
    keep_state --> fin_ok(["🟢 Fin: Retorno transparente a la bandeja de cotización"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Estructura del Modal de 2 Pestañas

El diálogo modal `mdlAuditoriaTrazabilidad` se diseña bajo las directivas de diseño limpio de Angular Material (`MatDialog` y `MatTabs`):
* **Cabecera del Modal:** Franja superior que destaca el identificador unívoco de la obra con el texto `"ITEMPLAN: [CÓDIGO_ITEMPLAN]"`, acompañada en su extremo derecho del botón de cierre con glifo de cruz `"x"` (`btnCerrarModalAuditoria`).
* **Pestaña 1 ("DETALLE IP"):** Presenta una disposición de tarjetas de resumen (Key-Value) organizadas de forma vertical u horizontal responsiva con las cinco fechas del expediente (`Detalle IP.png`):
  * **FECHA DE CREACION:** Fecha de alta del expediente en la plataforma.
  * **FECHA DE INICIO:** Fecha formal de inicio programada en el registro de obra.
  * **FECHA PREV. EJEC.:** Fecha contractual de culminación prevista.
  * **FECHA TERMINO:** Fecha en que la contrata reportó la culminación física (se muestra un guion `-` si no ha culminado).
  * **FECHA PRE LIQUIDACION:** Fecha de envío al módulo de preliquidación (se muestra un guion `-` si aún se encuentra en cotización o ejecución).
* **Pestaña 2 ("PLAN DE OBRA"):** Presenta una grilla interactiva `tblLogPlanObra` (`Plan de Obra.png`) con las columnas:
  * **ACCIÓN:** Nombre del hito o transición transaccional (ej. `CREACION`, `COTIZACION`, `RECHAZO_COTIZACION`, `APROBACION_COTIZACION`).
  * **USUARIO:** Identificador de cuenta institucional del operador actuante.
  * **FECHA REGISTRO:** Marca temporal exacta en formato `YYYY-MM-DD HH:mm:ss`.
  * **OBSERVACIONES:** Texto libre con el sustento técnico, notas de replanteo o justificación emitida por el usuario.

### 5.2 Aclaración Arquitectural sobre la Pestaña EVIDENCIA

> [!IMPORTANT]
> **Prohibición Expresa de Pestaña EVIDENCIA en el Modal de Trazabilidad:**  
> A diferencia de otros módulos legados donde se mezclaban documentos y logs, en la arquitectura To-Be este modal interactivo **NO contiene pestaña de "Evidencia"**.  
> El sustento técnico documental adjuntado opcionalmente durante el alta de la obra se descarga de manera directa desde la primera columna (**Evidencia**) de la grilla principal de la Bandeja de Cotización (`HU-FIJ-243`). El modal se concentra exclusivamente en la auditoría temporal y de intervenciones.

### 5.3 Comportamiento Reactivo y Retorno de Foco

* **Apertura Asíncrona:** Al hacer clic en el botón con ícono de lupa (`btnVerLog`), la interfaz lanza la petición de consulta sin bloquear la interacción global del navegador y muestra el spinner `spnCargaTrazabilidad` únicamente dentro del marco del diálogo.
* **Persistencia de Estado de Grilla:** Al cerrarse el modal mediante `btnCerrarModalAuditoria`, la grilla principal conserva:
  * El término ingresado en el buscador rápido.
  * Los filtros superiores seleccionados (Subproyecto, Zonal, Mes Previsto, Usuario).
  * El número de página activa y el desplazamiento del scroll vertical.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Consulta y Auditoría de Fechas y Log)
1. El operador de la contrata o el gestor TDP localiza el Itemplan `26-9913427334` en la grilla principal de la Bandeja de Cotización (`/bandejaCotizacion`).
2. El usuario hace clic sobre el botón con ícono de lupa ubicado en la columna **VER LOG** (`btnVerLog`).
3. El sistema valida los permisos y la asignación de contrata, despliega el modal `mdlAuditoriaTrazabilidad` con el título `"ITEMPLAN: 26-9913427334"` e inicializa la vista en la pestaña **"DETALLE IP"**.
4. El usuario visualiza en la pestaña "DETALLE IP" las fechas de creación (`2024-04-25`), inicio (`2024-04-26`) y fecha prevista de ejecución (`2024-05-26`).
5. El usuario hace clic en la pestaña **"PLAN DE OBRA"**.
6. El sistema presenta la grilla `tblLogPlanObra` con el listado cronológico de intervenciones previas, permitiendo leer las observaciones técnicas emitidas en revisiones anteriores.
7. El usuario pulsa el botón `"x"` (`btnCerrarModalAuditoria`).
8. El modal se cierra de forma instantánea y la grilla permanece exactamente en la misma vista y estado de filtros.

### 6.2 Caso de Uso Alternativo (Alternancia Fluida entre Pestañas)
1. Con el modal abierto, el usuario conmuta entre las pestañas "DETALLE IP" y "PLAN DE OBRA" en reiteradas ocasiones.
2. La conmutación se ejecuta en memoria del cliente (Angular Signals / Reactive State) sin disparar nuevas peticiones de red ni experimentar demoras de recarga.

### 6.3 Caso de Uso de Excepción (Bloqueo por Perfil sin Permiso DB 96)
1. Un usuario sin el Permiso DB ID 96 intenta acceder a la funcionalidad.
2. El botón con ícono de lupa no es renderizado en la grilla mediante directiva de seguridad del cliente. Si se invoca el servicio backend de forma directa, este responde con código 403 Forbidden y mensaje `MSG-FIJ-722`.

### 6.4 Caso de Uso de Excepción (Aislamiento de Contrata - Intento de Consulta Cruzada)
1. Un operador autenticado con perfil de contrata EECC "COBRA" manipula la petición de consulta de trazabilidad ingresando un código de Itemplan asignado a la contrata "DOMINION".
2. El sistema backend intercepta la divergencia entre el identificador de contrata del token (`custom:eecc_id`) y la contrata asignada al expediente en la base de datos (`RN-FIJ-017`).
3. El sistema bloquea de inmediato la entrega de información, responde con código 403 Forbidden y genera el registro de advertencia de seguridad.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-244 @smoke @happy_path
Escenario: Apertura exitosa del modal de auditoría desde el ícono de lupa en la columna "VER LOG"
  Dado que el operador con Permiso DB ID 96 visualiza el Itemplan "26-9913427334" en la grilla principal
  Cuando hace clic en el botón con ícono de lupa en la columna "VER LOG"
  Entonces el sistema despliega el modal interactivo "mdlAuditoriaTrazabilidad" titulado "ITEMPLAN: 26-9913427334"
  Y presenta exactamente dos pestañas de navegación: "DETALLE IP" y "PLAN DE OBRA"
  Y no muestra ninguna pestaña de evidencias en el modal.

@HU-FIJ-244 @happy_path @tabs
Escenario: Navegación e inspección de fechas y bitácora entre pestañas
  Dado que el modal de auditoría está abierto para el Itemplan "26-9913427334"
  Cuando el usuario se ubica en la pestaña "DETALLE IP"
  Entonces visualiza las fechas de Creación ("2024-04-25"), Inicio ("2024-04-26"), Prev. Ejecución ("2024-05-26"), Término ("-") y Pre Liquidación ("-")
  Cuando hace clic en la pestaña "PLAN DE OBRA"
  Entonces visualiza la tabla "tblLogPlanObra" ordenada cronológicamente de forma descendente
  Y la tabla contiene las columnas Acción, Usuario, Fecha Registro y Observaciones.

@HU-FIJ-244 @happy_path @close
Escenario: Cierre del modal y preservación del estado de la grilla principal
  Dado que el usuario auditó la trazabilidad del Itemplan en el modal
  Cuando presiona el botón "x" de la esquina superior derecha
  Entonces el modal se cierra inmediatamente
  Y la pantalla retorna a la grilla principal conservando los filtros activos, la página actual y el término de búsqueda.

@HU-FIJ-244 @negative @security
Escenario: Bloqueo de consulta de trazabilidad por falta de permiso DB 96
  Dado que un usuario sin el Permiso DB ID 96 intenta consultar la trazabilidad de un Itemplan
  Cuando solicita la información al servicio de backend
  Entonces el sistema deniega el acceso con código HTTP 403 Forbidden
  Y emite el mensaje oficial "MSG-FIJ-722".

@HU-FIJ-244 @negative @isolation
Escenario: Bloqueo por intento de consulta de Itemplan de otra contrata colaboradora
  Dado que un usuario de la EECC "COBRA" intenta abrir la trazabilidad de un Itemplan asignado a "DOMINION"
  Cuando el backend evalúa los claims de seguridad frente al expediente (RN-FIJ-017)
  Entonces el sistema rechaza la solicitud con código HTTP 403 Forbidden
  Y emite el mensaje de bloqueo "MSG-FIJ-721".
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/ver log (lupa).png`](assets/ver%20log%20(lupa).png) | Captura de pantalla real de la Bandeja de Cotización PIN en producción (`/bandejaCotizacion`). | Valida la columna final **VER LOG** de la grilla principal conteniendo el botón interactivo con **ícono de lupa** para cada fila. |
| [`assets/Detalle IP.png`](assets/Detalle%20IP.png) | Captura de pantalla real del modal emergente con la pestaña **DETALLE IP** seleccionada. | Valida la cabecera "ITEMPLAN: [CÓDIGO]", las dos pestañas de navegación y el tablero resumen con las fechas de Creación, Inicio, Prev. Ejec., Término y Pre Liquidación. |
| [`assets/Plan de Obra.png`](assets/Plan%20de%20Obra.png) | Captura de pantalla real del modal emergente con la pestaña **PLAN DE OBRA** seleccionada. | Valida la grilla `tblLogPlanObra` con las columnas ACCIÓN, USUARIO, FECHA REGISTRO y OBSERVACIONES. |
| [`assets/Avance.png`](assets/Avance.png) | Captura de pantalla complementaria de auditoría y progreso operativo de obras. | Valida la coherencia de fechas e hitos transaccionales desplegados en la trazabilidad. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores:**
  * [HU-FIJ-243](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-243/HU-FIJ-243-funcional.md) (Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN).
* **Flujos Sucesores:**
  * [HU-FIJ-245](file:///c:/GESOSIS/migracion-aws-specs/05_historias/HU-FIJ-245/HU-FIJ-245-funcional.md) (Creación de PTR de Planta Interna y Cotización por Estación y Área en Detalle de Obra).
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo de actores, roles RBAC y scopes OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Ficha de levantamiento avanzado formalizada (`HU-FIJ-244-input.md`), roles RBAC homologados con Permiso DB ID 96, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001` y `RN-FIJ-017` catalogadas, wireframes del modal `mdlAuditoriaTrazabilidad` consistentes con las capturas de producción y con el flujo oficial `FL-FIJ-RT-BANDEJACOTIZACION`.
* **DoD Funcional:** 5 criterios BDD Gherkin especificados cubriendo happy path, conmutación de tabs, cierre preservando filtros y validaciones de seguridad/aislamiento, ausencia de entidades de base de datos en cumplimiento de la directiva Poka-Yoke, suite documental generada con status `Generated`.
