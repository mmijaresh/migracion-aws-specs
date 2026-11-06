---
id: "HU-FIJ-245"
title: "Navegación a Detalle de Obra y Cotización de Estación PIN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-243"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-011"
  - "RN-FIJ-020"
legacy_reference:
  route: "/detalleIP"
  permission_db_id: 96
  endpoint: "controllers/cf_plantaInterna/C_detalle_planta_interna.php::cotizarEstacionPin"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-245`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-245` (✅ Entregado)
* **Título de la Historia:** Navegación a Detalle de Obra y Cotización de Estación PIN (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Detalle de Obra y Cotización de Estación PIN (`/detalleIP?item=...`) (✅ Entregado)
* **Rol de Usuario (Como):** Operador de Empresa Colaboradora (EECC) (Perfil autorizado: `TERRITORIO_INGENIERIA_CONTRATAS` [127], scope `fija:eecc:operador`) con supervisión del Gestor TDP (✅ Entregado)
* **Acción / Necesidad (Quiero):** Hacer clic en el código de Itemplan en texto rojo en la grilla para navegar a la consola unificada `/detalleIP`, visualizar la barra de progresión de estados de la obra, acceder a la tarjeta de la estación técnica "PIN", accionar el botón "act_PIN", registrar las partidas de Mano de Obra (MO) y Materiales (MAT) y enviar la cotización a evaluación, (✅ Entregado)
* **Valor / Beneficio (Para):** Completar la formulación técnica y económica de la propuesta presupuestal de la obra, calcular automáticamente los costos totales baremados y despachar el expediente hacia la Bandeja de Aprobación PIN para el dictamen del Gestor TDP. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Actor principal encargado de formular y enviar las cotizaciones de partidas.
  * Perfiles TDP de auditoría y soporte: `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `DESPLIEGUE_REDES_GESTOR` (ID `110`), `TI_SOPORTE` (ID `149`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_pin:write` (homologado con Permiso DB ID `96`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (debe coincidir con la EECC asignada al Itemplan).
* **Comportamiento en Frontend (Angular 18+):** El botón interactivo `btnActividadPin` (`act_PIN`) solo se encuentra habilitado para perfiles con scope de escritura `fija:cotizacion_pin:write`. Los gestores TDP acceden en modo auditoría/lectura.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/obras/{itemplan}/estaciones/PIN/cotizar` asegurado mediante `@PreAuthorize("hasAuthority('fija:cotizacion_pin:write')")`. Valida que la obra pertenezca a la EECC autenticada y que se encuentre en estado editable (`PRE REGISTRO` o `PRE-DISEÑO`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el ciclo de vida de Planta Interna (`planta_interna.md`), el Hito 9.2 (Cotización de la Obra) culmina con el registro detallado de las partidas de mano de obra y kits de materiales. Esta historia gobierna la transición desde la grilla principal hacia la consola `/detalleIP`, la barra de estados y el modal de registro económico de la estación PIN.
* **Paso previo en la operación:** El operador EECC localiza su Itemplan en la Bandeja de Cotización PIN (`HU-FIJ-243`).
* **Paso posterior en la operación:** Tras el envío exitoso, el expediente pasa al estado `DISEÑO / COTIZADO` y se deriva a la Bandeja de Aprobación PIN (`bandeja_aprobacion_interna_pin.md` / `HU-FIJ-240`), donde el Gestor TDP evaluará y dictaminará la cotización.
* **Premisas de Estado:** El Itemplan debe encontrarse en estado `PRE-DISEÑO` (As-Is ID `1`) o devuelto por rechazo de aprobación.
* 🚫 **Fuera de Alcance:** La aprobación resolutiva y generación de la Solicitud de Creación de OC (atendida en `HU-FIJ-241`) y el rechazo en aprobación (atendido en `HU-FIJ-242`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`lnk`, `pnl`, `stp`, `crd`, `btn`, `mdl`, `cbo`, `lbl`, `txt`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `lnkItemplan` | Enlace / Botón | Sí | Código de Itemplan en texto rojo en la grilla. Dispara `onClick`. | Redirige a `/detalleIP?item=[CÓDIGO_ITEMPLAN]` transfiriendo el contexto de la obra. | ✅ Entregado |
| `pnlDetalleItemplan` | Vista / Panel Contenedor | Sí | Contenedor principal de la consola de Detalle de Obra. | Despliega cabecera institucional, datos del local, barra de estados y estaciones técnicas. | ✅ Entregado |
| `stpProgresionEstados` | Stepper / Barra de Avance | Sí | Muestra el estado del ciclo de vida de la obra. | Etapas: No Aprobado → Aprobado → Pendiente de Validación → Liquidado → Certificado. | ✅ Entregado |
| `crdEstacionPin` | Tarjeta Técnica UI | Sí | Tarjeta representativa de la estación Planta Interna ("PIN"). | Muestra el estatus de la estación PIN y aloja el botón de acción técnica. | ✅ Entregado |
| `btnActividadPin` | Botón de Acción (`act_PIN`) | Sí | Botón interactivo al interior de `crdEstacionPin`. Dispara `onClick`. | Abre el formulario modal `mdlCotizacionPin` para el ingreso de partidas MO y MAT. | ✅ Entregado |
| `mdlCotizacionPin` | Modal Emergente | Sí | Diálogo modal interactivo para formulación de cotización. | Contiene los formularios de partidas de Mano de Obra y Materiales. | ✅ Entregado |
| `cboActividadMo` | Selector Desplegable | Sí | Selector de partida técnica de Mano de Obra. Dispara `onChange`. | Despliega catálogo de actividades PIN autorizadas en el tarifario. | ✅ Entregado |
| `lblPrecioMo` | Etiqueta Numérica | Sí | Muestra la tarifa unitaria contractual de la actividad seleccionada. | Solo lectura. Formato moneda nacional (`S/ #,##0.00`). | ✅ Entregado |
| `lblBaremoMo` | Etiqueta Numérica | Sí | Muestra el factor baremo de complejidad de la partida. | Solo lectura. Formato decimal numérico. | ✅ Entregado |
| `txtCantidadMo` | Cuadro de Texto Numérico | Sí | Metrado o unidades solicitadas para la partida de MO. Dispara `onInput`. | Validación reactiva: numérico mayor a cero. Recalcula reactivamente el costo total. | ✅ Entregado |
| `lblCostoMoTotal` | Etiqueta Numérica | Sí | Costo calculado de la partida MO: Precio × Baremo × Cantidad. | Cálculo automático inmediato al ingresar cantidad. | ✅ Entregado |
| `cboKitMaterial` | Selector Desplegable | No | Selector de kit o paquete de materiales complementarios. Dispara `onChange`. | Catálogo maestro de kits de materiales homologados para PIN. | ✅ Entregado |
| `lblPrecioKit` | Etiqueta Numérica | No | Precio unitario del kit de materiales seleccionado. | Solo lectura. Formato moneda nacional. | ✅ Entregado |
| `txtCantidadMat` | Cuadro de Texto Numérico | No | Cantidad de kits de materiales requeridos. Dispara `onInput`. | Numérico entero o decimal. Recalcula el costo de materiales. | ✅ Entregado |
| `lblCostoMatTotal` | Etiqueta Numérica | No | Costo calculado de materiales: Precio Kit × Cantidad. | Cálculo automático reactivo. | ✅ Entregado |
| `lblTotalGeneralCotizado` | Etiqueta Numérica | Sí | Total consolidado general de la cotización: Total MO + Total MAT. | Resaltado en negrita al pie del formulario de cotización. | ✅ Entregado |
| `btnConfirmarEnviarCotizacion` | Botón de Acción | Sí | Confirma y envía la cotización a evaluación. Dispara `onClick`. | Bloquea formulario, activa spinner y envía datos al endpoint backend. | ✅ Entregado |
| `btnCancelarCotizacion` | Botón de Acción | Sí | Cierra el modal sin persistir cambios. Dispara `onClick`. | Cierra `mdlCotizacionPin` y regresa a la vista de la estación. | ✅ Entregado |
| `spnEnviandoCotizacion` | Spinner de Progreso | No | Indicador de espera durante la persistencia de partidas. | Evita dobles clics y solicitudes concurrentes. | ✅ Entregado |
| `tstCotizacionEnviada` | Notificación Toast | Sí | Alerta flotante confirmando el envío conforme. | Despliega mensaje de éxito `MSG-FIJ-726`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Formulación de cotización reservada al perfil EECC titular (`TERRITORIO_INGENIERIA_CONTRATAS`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El envío de la cotización genera estampa inmutable en `log_planobra` con usuario, fecha y montos. | Auditoría |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse en estado editable (`PRE REGISTRO` o `PRE-DISEÑO`). | Integridad de Entidad |
| `RN-FIJ-002` | Aprobación Obligatoria previa a Solicitud de OC | El envío de cotización no genera la OC; transiciona la obra a `DISEÑO / COTIZADO` para evaluación por TDP. | Transición de Estado |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Obra técnica en central; tras su aprobación avanza directo a la solicitud de OC. | Regla de Proceso |
| `RN-FIJ-020` | Enlace Bidireccional con Detalle de Obra | Navegación directa entre `/bandejaCotizacion` y `/detalleIP` garantizando persistencia de parámetros. | Navegabilidad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:**
  * `MSG-FIJ-726`: `"Cotización de estación PIN enviada con éxito a la Bandeja de Aprobación."` (Confirmación de despacho conforme).
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-704`: `"Debe completar todos los campos obligatorios del formulario"` (Intento de enviar cotización con metrados en cero o campos requeridos vacíos).
  * `MSG-FIJ-722`: `"Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."` (Perfil sin scope de cotización).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token de sesión).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`lnkItemplan` (Enlace de Texto Rojo en Grilla):**
  * *Función Operativa:* Actuar como pasarela de navegación directa hacia el detalle integral de la obra.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el código del Itemplan.
  * *Validación y Reglas Asociadas:* Valida que el Itemplan esté activo y redirige mediante el enrutador de Angular preservando parámetros de consulta (`/detalleIP?item=...`).
  * *Feedback Visual al Usuario:* Texto rojo con subrayado al hover; cursor puntero indicando enlace activo.

* **`stpProgresionEstados` (Línea de Progresión de Estados):**
  * *Función Operativa:* Visualizar claramente el avance del expediente en el ciclo de vida general.
  * *Evento / Acción Disparadora:* Renderizado al cargar `/detalleIP`.
  * *Validación y Reglas Asociadas:* Resalta en verde las etapas completadas, en azul la etapa activa y en gris las etapas futuras.
  * *Feedback Visual al Usuario:* Barra interactiva de etapas tipo stepper con íconos de estado.

* **`crdEstacionPin` y `btnActividadPin` (Tarjeta y Botón de Estación PIN):**
  * *Función Operativa:* Focalizar la intervención sobre la estación de Planta Interna.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre `btnActividadPin` (`act_PIN`).
  * *Validación y Reglas Asociadas:* Solo habilitado para contratistas si la obra está en fase de cotización.
  * *Feedback Visual al Usuario:* Despliega el modal `mdlCotizacionPin` para la carga de partidas.

* **`mdlCotizacionPin` y Formularios Reactivos de MO y Materiales:**
  * *Función Operativa:* Permitir la selección de partidas de baremo y kits de materiales con cálculo matemático en caliente.
  * *Evento / Acción Disparadora:* Selección en combos (`cboActividadMo`, `cboKitMaterial`) e ingreso de cantidades (`txtCantidadMo`, `txtCantidadMat`).
  * *Validación y Reglas Asociadas:* Aplica las fórmulas de liquidación:
    * $\text{Costo MO Total} = \text{Precio} \times \text{Baremo} \times \text{Cantidad}$
    * $\text{Costo Material} = \text{Precio Kit} \times \text{Cantidad}$
    * $\text{Total General} = \sum \text{Costo MO Total} + \sum \text{Costo Material}$
  * *Feedback Visual al Usuario:* Totales recalculados reactivamente en pantalla y habilitación de `btnConfirmarEnviarCotizacion` únicamente cuando los datos son válidos.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Pantalla completa en `/detalleIP` con tarjeta superior informativa de la obra, stepper de progresión y sección de tarjetas de estaciones (`mat-card`), complementada con modal `MatDialog` para la formulación económica.
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` con `FormArray` para múltiples partidas de MO y Materiales. Operaciones matemáticas gestionadas mediante Angular Signals computadas (`computed()`) que garantizan cero discrepancias de redondeo.
* **Flujo de Interacción:**
  1. El operador de la contrata hace clic sobre el código de Itemplan en texto rojo en la grilla.
  2. La aplicación navega fluidamente a `/detalleIP?item=24-1960413711`.
  3. El operador revisa la información de la central y localiza la tarjeta técnica "PIN".
  4. Presiona el botón interactivo "act_PIN" (`btnActividadPin`).
  5. Se abre el modal `mdlCotizacionPin`; la contrata selecciona las actividades técnicas de MO y kits de materiales requeridos, ingresando los metrados correspondientes.
  6. El sistema calcula en caliente los costos unitarios y el gran total cotizado.
  7. El operador pulsa "Confirmar y Enviar Cotización" (`btnConfirmarEnviarCotizacion`).
  8. El backend persiste las partidas, actualiza el estado de la obra a `DISEÑO / COTIZADO` y asienta el evento en `log_planobra`.
  9. Se muestra el toast `MSG-FIJ-726` y el expediente ingresa a la Bandeja de Aprobación PIN para el dictamen del Gestor TDP.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-245 @smoke @happy_path
Escenario: Navegación a Detalle de Obra y envío conforme de cotización de estación PIN
  Dado que el operador de la EECC "COBRA" visualiza el Itemplan "24-1960413711" en estado "PRE-DISEÑO" en la grilla
  Cuando hace clic en el enlace de texto rojo "lnkItemplan"
  Entonces el sistema navega a la pantalla "/detalleIP?item=24-1960413711"
  Y renderiza la barra visual de estados "stpProgresionEstados" y la tarjeta "crdEstacionPin"
  Y al pulsar el botón "btnActividadPin" ("act_PIN") abre el modal "mdlCotizacionPin"
  Y el operador selecciona una actividad de MO con Precio "S/ 100.00", Baremo "1.5" e ingresa Cantidad "10"
  Y selecciona un kit de materiales con Precio "S/ 50.00" e ingresa Cantidad "5"
  Entonces el sistema calcula reactivamente el Costo MO en "S/ 1,500.00", Materiales en "S/ 250.00" y Total en "S/ 1,750.00"
  Y cuando presiona "btnConfirmarEnviarCotizacion"
  Entonces persiste la cotización, actualiza la obra al estado "DISEÑO / COTIZADO", asienta la bitácora en "log_planobra"
  Y muestra la alerta de éxito "MSG-FIJ-726" derivando la obra a la Bandeja de Aprobación PIN.

@HU-FIJ-245 @negative @validation
Escenario: Bloqueo de envío por metrado en cero o partidas vacías
  Dado que el operador abre el modal de cotización de la estación PIN
  Cuando intenta confirmar el envío sin registrar metrados o con cantidades iguales a cero
  Entonces el formulario reactivo bloquea el botón "btnConfirmarEnviarCotizacion"
  Y resalta visualmente en rojo los campos obligatorios pendientes mostrando "MSG-FIJ-704".

@HU-FIJ-245 @negative @security
Escenario: Restricción de formulación de cotización para perfiles no autorizados
  Dado que un usuario gestor TDP (rol auditor) accede a "/detalleIP"
  Cuando visualiza la tarjeta "crdEstacionPin"
  Entonces el botón de cotización "act_PIN" se presenta en modo solo lectura / deshabilitado
  Y no se le permite registrar partidas de cotización bajo la política de segregación de roles.

@HU-FIJ-245 @alternative @cancel
Escenario: Cancelación de formulario de cotización sin mutación
  Dado que la contrata abrió el modal "mdlCotizacionPin" e ingresó partidas provisionales
  Cuando presiona el botón "btnCancelarCotizacion"
  Entonces el modal se descarta de inmediato
  Y no se persiste ninguna partida en base de datos manteniendo la obra en estado "PRE-DISEÑO".
```\n