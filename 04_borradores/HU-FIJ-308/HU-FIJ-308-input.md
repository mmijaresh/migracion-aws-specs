---
id: "HU-FIJ-308"
title: "Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETVALIDARCOTIZACIONPEX"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/mayorista.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-043"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-002"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
legacy_reference:
  route: "/getValidarCotizacionPex"
  permission_db_id: 420
  endpoint: "controllers/cf_cotizacion_smart/C_validar_cotizacion_pex.php::validarCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Critical"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-308`  
> **Flujo Origen:** `FL-FIJ-RT-GETVALIDARCOTIZACIONPEX`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-308` (✅ Entregado)
* **Título de la Historia:** Aprobación Presupuestal Directa en Modal APROBAR COTIZACIÓN (Modo CAPEX PEP 2/GRAFO y Modo OPEX LISTA DE COMBINATORIAS) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Mayorista (`VALIDAR COTIZACIÓN MAYORISTA`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir desde el botón `Aprobar cotización` de `VALIDAR COTIZACIÓN MAYORISTA` el modal adaptable **`APROBAR COTIZACION`** (con control de cierre `X` y botón `Aceptar`) que, sin ejecutar validación presupuestal automática a nivel de subproyecto, me permita asociar directamente al `ITEM PLAN`: (a) en obras **CAPEX** (`HL MAYORISTA CAPEX`), mediante ingreso manual de **`PEP2`** (`P-0000-00-0000-00000-000`) y **`GRAFO`** (`000000000000`) con vista de referencia **`LISTA DE PEPS`** (5 columnas), o (b) en obras **OPEX** (`HL MAYORISTA OPEX`), mediante ingreso manual o selección mediante casilla en **`LISTA DE COMBINATORIAS`** (8 columnas) donde marcar una fila en `ACCIÓN` autocompleta **`LÍNEA OPEX`**, **`CECO`**, **`CUENTA`** y **`AREA FUNCIONAL`** (y desmarcarla los limpia), pasar por la confirmación intermedia (`"Esta seguro de validar el itemplan?"` — `SI` / `NO`) y recibir el diálogo de confirmación final (As-Is `"Aviso"` / `"Se valido correctamente."` / `"OK"`, estandarizado en TO-BE con el código `ITEM PLAN`) (✅ Entregado)
* **Valor / Beneficio (Para):** Imputar directa y explícitamente la estructura financiera CAPEX (`PEP 2`/`GRAFO`) u OPEX (`LÍNEA OPEX`/`CECO`/`CUENTA`/`ÁREA FUNCIONAL`) al `ITEMPLAN` mayorista al momento de aprobar, atendiendo la flexibilidad presupuestal propia del proyecto `MAYORISTA` y manteniendo la generación de solicitud de OC exclusivamente por `MONTO MO` (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP, 7 perfiles):**
  * `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Exclusión Mandatoria:** Acceso denegado a perfiles EECC.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validar_cotizacion_mayorista:write`.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (Gestor TDP que aprueba y asocia presupuesto).
* **Comportamiento en Frontend (Angular 18+):** `mdlAprobarCotizacionMayorista` inspecciona la modalidad presupuestal (`CAPEX` | `OPEX`) del `SUBPROYECTO` de la fila seleccionada para renderizar el subformulario correspondiente, manejando reactivamente el autocompletado y limpieza bidireccional al marcar/desmarcar una fila de `tblListaCombinatorias`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/modal-aprobacion` y `POST /api/v1/fija/cotizaciones-mayorista/validacion/{itemplan}/aprobar` protegidos con `@PreAuthorize` (`custom:tipo_actor == 'TDP'`). Valida completitud de campos CAPEX (`PEP 2`, `GRAFO`) u OPEX (`LÍNEA OPEX`, `CECO`, `CUENTA`, `ÁREA FUNCIONAL`) (`MSG-FIJ-844`), asocia directamente al `ITEMPLAN` sin exigir validación presupuestal previa por subproyecto, genera solicitud OC exclusivamente por `MONTO MO` (`RN-FIJ-019`) y devuelve `MSG-FIJ-846` con el código `ITEMPLAN`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** A diferencia de `Validar Cotización Red` (`HU-FIJ-305`), donde el sistema valida automáticamente si el subproyecto cuenta con PEP o línea OPEX configurada, en **`VALIDAR COTIZACIÓN MAYORISTA`** no existe esa validación automática por subproyecto: el Gestor TDP debe asignar directamente los datos presupuestales al `ITEMPLAN` dentro del modal **`APROBAR COTIZACIÓN`**, cuya estructura varía según el subproyecto mayorista sea **CAPEX** u **OPEX**. (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP revisó la obra `MAYORISTA` y su archivo adjunto en la grilla directa de 15 columnas (`HU-FIJ-043`) y pulsó el botón de aprobación en la columna `ACCIONES`. (✅ Entregado)
* **Paso posterior en la operación:** Al pulsar **`Aceptar`**, el sistema despliega el diálogo de confirmación intermedia (`"Esta seguro de validar el itemplan?"` — `SI` / `NO`). Al confirmar **`SI`**, asocia los datos presupuestales al `ITEM PLAN`, muestra el diálogo de éxito (As-Is `"Aviso"` / `"Se valido correctamente."` con botón `"OK"`; TO-BE estandarizado con código `ITEM PLAN`, `MSG-FIJ-846`), retira la fila de la grilla, actualiza el historial manteniendo coherencia con `FECHA ENVIO.` / `USUARIO ENVIO.` y aplica la regla transversal de solicitud de creación de OC (`CREACION OC`, estado `PENDIENTE`) tomando exclusivamente `MONTO MO` (`RN-FIJ-019`). (✅ Entregado)
* **Premisas de Estado:**
  * Obra `PROYECTO = MAYORISTA` pendiente en `VALIDAR COTIZACIÓN MAYORISTA`.
  * En modo CAPEX: `PEP2` y `GRAFO` obligatorios antes de confirmar `Aceptar`.
  * En modo OPEX: `LÍNEA OPEX`, `CECO`, `CUENTA` y `AREA FUNCIONAL` completos (manuales o autocompletados desde `LISTA DE COMBINATORIAS`) antes de confirmar `Aceptar`. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La carga directa de la grilla de 15 columnas, descarga `.zip` de evidencias y acciones de devolución/rechazo (cubiertas en `HU-FIJ-043`).
  * La validación presupuestal automática a nivel de subproyecto de proyectos no mayoristas (`HU-FIJ-305`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal `APROBAR COTIZACION` — Modo CAPEX | [Modal Capex.png](assets/Modal%20Capex.png) | Corrobora título `APROBAR COTIZACION` + cierre `X`, campos `PEP2` (placeholder `P-0000-00-0000-00000-000`) y `GRAFO` (placeholder `000000000000`), tabla `LISTA DE PEPS` (`15 Filas`, 5 columnas `ITEMPLAN`, `PEP2`, `GRAFO`, `ÁREA`, `ACCIÓN`, estado vacío `Ningún dato disponible en esta tabla` / `Mostrando 0 de 0 de un total de 0 registros`) y botón `Aceptar`. |
| Modal `APROBAR COTIZACION` — Modo OPEX | [Modal Opex.png](assets/Modal%20Opex.png) | Corrobora los 4 campos superiores (`LÍNEA OPEX`, `CECO`, `CUENTA`, `AREA FUNCIONAL`), tabla `LISTA DE COMBINATORIAS` (`15 Filas`, 8 columnas `CECO`, `CUENTA`, `AREA FUNCIONAL`, `MONTO`, `FASE`, `LINEA OPEX`, `ESTADO`, `ACCIÓN` con casilla de verificación `chkSeleccionarCombinatoria`, ejemplo real `55000641` / `6220104000` / `90020020` / `-604817.91` / `2023` / `SIN LINEA` / `ACTIVO`, pie `Mostrando 1 de 1 de un total de 1 registros`) y botón `Aceptar`. |
| Diálogo Intermedio de Confirmación | [Mensaje de validación.png](assets/Mensaje%20de%20validaci%C3%B3n.png) | Corrobora el diálogo intermedio tras pulsar `Aceptar`: título As-Is `"Esta seguro de validar el itemplan?"`, subtítulo `"Asegurese de validar la información"` y botones `"SI"` / `"NO"`. |
| Diálogo de Confirmación Exitosa y Retiro de Fila | [Mensaje de confirmación.png](assets/Mensaje%20de%20confirmaci%C3%B3n.png) | Corrobora el modal final As-Is (`"Aviso"` / `"Se valido correctamente."` / botón `"OK"`) y el retiro inmediato de la fila aprobada (`26-2247771480`) de la grilla de fondo. |
| Referencia de Solicitud OC en `GESTION DE OBRA` | [Generación de solicitud - Gestión de obra.png](assets/Generaci%C3%B3n%20de%20solicitud%20-%20Gesti%C3%B3n%20de%20obra.png) | Referencia visual en `LOG SOLICITUD OC` de la regla transversal `RN-FIJ-019` (`TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`, `COSTO` correspondiente exclusivamente a `MONTO MO`). |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `tbl`, `mdl`, `dlg`, `spn`, `frm`, `tst`).

### 3.1 Contenedor Modal Común, Confirmación Intermedia y Modo A — Escenario **CAPEX**

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlAprobarCotizacionMayorista` | Ventana Modal Adaptable | Sí | Título literal As-Is **`APROBAR COTIZACION`** *(To-Be: `APROBAR COTIZACIÓN`)*. Se abre al pulsar `btnAprobarCotizacion`. | Conmuta su contenido entre Modo CAPEX (`HL MAYORISTA CAPEX`) y Modo OPEX (`HL MAYORISTA OPEX`) según el `SUB PROYECTO` de la obra. | ✅ Entregado |
| `btnCerrarAprobarModal` | Botón de Cierre | Sí | Control **`X`** (`onClick`). | Cierra el modal sin asociar presupuesto ni aprobar la cotización. | ✅ Entregado |
| `frmAprobarCapex` | Formulario Reactivo (CAPEX) | Sí (CAPEX) | Agrupa los campos manuales CAPEX (`onSubmit`). | Valida que `txtPep2` y `txtGrafo` estén completos antes de abrir confirmación (`MSG-FIJ-844`). | ✅ Entregado |
| `txtPep2` | Cuadro de Texto | Sí (CAPEX) | Campo literal As-Is **`PEP2`** (`onInput`). | Ingreso manual del código Elemento PEP 2; placeholder exacto **`P-0000-00-0000-00000-000`**. | ✅ Entregado |
| `txtGrafo` | Cuadro de Texto | Sí (CAPEX) | Campo literal **`GRAFO`** (`onInput`). | Ingreso manual del código de Grafo SAP; placeholder exacto **`000000000000`** (12 ceros). | ✅ Entregado |
| `tblListaPeps` | Grilla Interna CAPEX (5 Col.) | Sí (CAPEX) | Sección inferior titulada **`LISTA DE PEPS`** con buscador `"Buscar registros..."`, selector `"15 Filas"`, Imprimir, Pantalla Completa y Descarga. | **5 columnas exactas:** `ITEMPLAN`, `PEP2`, `GRAFO`, `ÁREA`, `ACCIÓN`. Estado vacío literal: **`"Ningún dato disponible en esta tabla"`** / **`"Mostrando 0 de 0 de un total de 0 registros"`**. | ✅ Entregado |
| `btnAceptarAprobacion` | Botón de Confirmación del Modal | Sí | Rotulado **`Aceptar`** (`onClick`). | Valida los campos del modo activo (`MSG-FIJ-844`) y abre el diálogo intermedio `dlgConfirmarValidacionMayorista`. | ✅ Entregado |
| `dlgConfirmarValidacionMayorista` | Diálogo Intermedio de Confirmación | Sí | Solicita confirmación final antes de persistir la aprobación. | Título literal As-Is: **`Esta seguro de validar el itemplan?`** *(To-Be: `¿Está seguro de validar el ItemPlan?`)*. Subtítulo literal As-Is: **`Asegurese de validar la información`** *(To-Be con tilde)*. Botones `btnConfirmarSiValidar` (**`SI`**) y `btnCancelarNoValidar` (**`NO`**). | ✅ Entregado |
| `btnConfirmarSiValidar` / `btnCancelarNoValidar` | Botones de Diálogo Intermedio | Sí | **`SI`** ejecuta la transacción; **`NO`** cierra el diálogo manteniendo abierto `mdlAprobarCotizacionMayorista` (`onClick`). | Al pulsar `SI`, muestra `spnAprobandoMayorista`, asocia presupuesto al `ITEM PLAN`, retira la fila y abre `dlgResultadoValidacionMayorista`. | ✅ Entregado |
| `dlgResultadoValidacionMayorista` | Diálogo de Confirmación Exitosa | Sí | Confirma la aprobación (`MSG-FIJ-846`). | As-Is: título **`Aviso`**, mensaje **`Se valido correctamente.`**, botón `btnOkValidacionMayorista` (**`OK`**). **TO-BE:** estandarizar con `MSG-FIJ-846` incluyendo el código `ITEM PLAN` aprobado. | ✅ Entregado |

### 3.2 Modo B — Escenario **OPEX** (`LISTA DE COMBINATORIAS` con Autocompletado Bidireccional)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmAprobarOpex` | Formulario Reactivo (OPEX) | Sí (OPEX) | Agrupa los 4 campos OPEX (`onSubmit`). | Permite ingreso manual o autocompletado desde `tblListaCombinatorias`; valida completitud (`MSG-FIJ-844`). | ✅ Entregado |
| `txtLineaOpex` | Cuadro de Texto | Sí (OPEX) | Campo literal **`LÍNEA OPEX`** (ej. `SIN LINEA`) (`onInput`). | Editable manualmente o autocompletado desde la fila marcada en `LISTA DE COMBINATORIAS`. | ✅ Entregado |
| `txtCeco` | Cuadro de Texto | Sí (OPEX) | Campo literal **`CECO`** (ej. `55000641`) (`onInput`). | Editable manualmente o autocompletado desde la combinatoria seleccionada. | ✅ Entregado |
| `txtCuenta` | Cuadro de Texto | Sí (OPEX) | Campo literal **`CUENTA`** (ej. `6220104000`) (`onInput`). | Editable manualmente o autocompletado desde la combinatoria seleccionada. | ✅ Entregado |
| `txtAreaFuncional` | Cuadro de Texto | Sí (OPEX) | Campo literal As-Is **`AREA FUNCIONAL`** *(To-Be: `ÁREA FUNCIONAL`)* (ej. `90020020`) (`onInput`). | Editable manualmente o autocompletado desde la combinatoria seleccionada. | ✅ Entregado |
| `tblListaCombinatorias` | Grilla Interna OPEX (8 Col.) | Sí (OPEX) | Sección inferior titulada **`LISTA DE COMBINATORIAS`** con buscador `"Buscar registros..."`, selector `"15 Filas"`, Imprimir, Pantalla Completa, Descarga, pie `Mostrando X de Y de un total de Z registros` y paginación numérica. | **8 columnas exactas (literales As-Is):** `CECO`, `CUENTA`, `AREA FUNCIONAL`, `MONTO` (puede mostrar saldo negativo ej. `-604817.91`), `FASE` (ej. `2023`), `LINEA OPEX` (`SIN LINEA`), `ESTADO` (`ACTIVO`), `ACCIÓN`. | ✅ Entregado |
| `chkSeleccionarCombinatoria` | Casilla de Verificación de Fila (Col. `ACCIÓN`) | No | Selección excluyente por fila en `LISTA DE COMBINATORIAS` (`onChange`). | **Interacción bidireccional (`RN-FIJ-016`):** al marcar la casilla de una fila, **autocompleta automáticamente** `txtLineaOpex`, `txtCeco`, `txtCuenta` y `txtAreaFuncional`; al desmarcarla, los **4 campos vuelven a quedar vacíos**. | ✅ Entregado |
| `spnAprobandoMayorista` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback durante la aprobación y alertas `MSG-FIJ-844` / `MSG-FIJ-846`. | Bloquea doble clic. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo Gestores TDP con scope `fija:validar_cotizacion_mayorista:write` pueden aprobar cotizaciones `MAYORISTA`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Auditoría e Integridad de Trazabilidad | Registra la aprobación y la estructura presupuestal asociada conservando `FECHA ENVIO` y `USUARIO ENVIO` en el historial. | Auditoría |
| `RN-FIJ-002` | Asociación Presupuestal Directa sin Validación Automática por Subproyecto | No valida automáticamente presupuesto por subproyecto; exige `PEP 2` y `GRAFO` (CAPEX) o `LÍNEA OPEX`, `CECO`, `CUENTA` y `ÁREA FUNCIONAL` (OPEX) directamente en el modal (`MSG-FIJ-844`). | Negocio / Bloqueante |
| `RN-FIJ-016` | Autocompletado y Limpieza Bidireccional en `LISTA DE COMBINATORIAS` | Marcar una combinatoria en `ACCIÓN` (verificación) puebla los 4 campos superiores OPEX; desmarcarla limpia los 4 campos dejándolos vacíos. | UX / Reactividad |
| `RN-FIJ-019` | Regla Transversal de Solicitud de OC (Solo `MONTO MO`) | Toda solicitud de creación de OC disparada tras la aprobación considera exclusivamente `MONTO MO` (excluyendo `MAT`). | Financiero |
| `RN-FIJ-020` | Confirmación Estandarizada TO-BE con `ITEMPLAN` | Al confirmar `Aceptar`, el mensaje de éxito incluye explícitamente el código `ITEMPLAN` procesado (`MSG-FIJ-846`). | Usabilidad / TO-BE |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito (`dlgResultadoValidacionMayorista`):** `MSG-FIJ-846`  
  *Texto AS-IS corroborado:* `"Aviso — Se valido correctamente."` (botón `"OK"`).  
  *Texto oficial TO-BE:* `"Operación Exitosa: Se aprobó la cotización del ItemPlan [ITEM PLAN] con los datos presupuestales asociados."`
* **Diálogo Intermedio de Confirmación (`dlgConfirmarValidacionMayorista`):**  
  *Texto AS-IS corroborado:* `"Esta seguro de validar el itemplan?"` / `"Asegurese de validar la información"` (botones `"SI"` / `"NO"`).
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-841`: `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Mayorista."`
  * `MSG-FIJ-843`: `"Ningún dato disponible en esta tabla"`
  * `MSG-FIJ-844`: `"Debe ingresar o seleccionar los datos presupuestales requeridos para aprobar la cotización."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de modales y diálogos.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlAprobarCotizacionMayorista` — Modo CAPEX (`txtPep2`, `txtGrafo`, `tblListaPeps`, `btnAceptarAprobacion`):**
  * *Función Operativa:* Permite al Gestor TDP ingresar manualmente `PEP2` y `GRAFO` consultando la tabla inferior `LISTA DE PEPS` (5 columnas) y asociarlos directamente al `ITEM PLAN`.
  * *Evento / Acción Disparadora:* `onInput` captura `PEP2` y `GRAFO`; `onClick` en `btnAceptarAprobacion` (`Aceptar`) valida completitud y abre `dlgConfirmarValidacionMayorista` (`SI` / `NO`).
  * *Validación y Reglas Asociadas:* Bloquea envío con campos vacíos (`MSG-FIJ-844`); sin validación presupuestal automática a nivel de subproyecto (`RN-FIJ-002`).
  * *Feedback Visual al Usuario:* Placeholders guía (`P-0000-00-0000-00000-000` y `000000000000`), tabla vacía `"Ningún dato disponible en esta tabla"` cuando no hay PEPs previas, diálogo intermedio `SI`/`NO`, spinner `spnAprobandoMayorista` y confirmación `dlgResultadoValidacionMayorista` (`MSG-FIJ-846`).
* **`mdlAprobarCotizacionMayorista` — Modo OPEX (`txtLineaOpex`, `txtCeco`, `txtCuenta`, `txtAreaFuncional`, `tblListaCombinatorias`, `chkSeleccionarCombinatoria`):**
  * *Función Operativa:* Permite al Gestor TDP ingresar manualmente o seleccionar desde `LISTA DE COMBINATORIAS` (8 columnas) la combinatoria OPEX activa para asociarla al `ITEM PLAN`.
  * *Evento / Acción Disparadora:* `onChange` en `chkSeleccionarCombinatoria` alterna selección sincronizando los 4 campos superiores; `onClick` en `btnAceptarAprobacion` (`Aceptar`) abre `dlgConfirmarValidacionMayorista` (`SI` / `NO`) para persistir la aprobación.
  * *Validación y Reglas Asociadas:* Selección excluyente única en `tblListaCombinatorias`; desmarcar limpia automáticamente los 4 campos (`RN-FIJ-016`); valida los 4 campos antes de confirmar (`MSG-FIJ-844`).
  * *Feedback Visual al Usuario:* Marcado/desmarcado de casilla con llenado/limpieza instantánea de los 4 inputs superiores, contador `Mostrando X de Y de un total de Z registros`, diálogo intermedio `SI`/`NO` y confirmación `dlgResultadoValidacionMayorista` (`MSG-FIJ-846`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal amplio (`MatDialog`) titulado `APROBAR COTIZACION` (To-Be: `APROBAR COTIZACIÓN`) con cierre `X`, bloque superior de campos de imputación (2 campos en CAPEX o 4 campos en OPEX), tabla auxiliar inferior (`LISTA DE PEPS` o `LISTA DE COMBINATORIAS`) con sus propios controles de búsqueda/paginación/exportación y botón `Aceptar`, seguido de diálogo de confirmación intermedia (`SI`/`NO`) y diálogo de éxito (`OK`).
* **Manejo de Estado Reactivo:** Angular Signals para la fila seleccionada en `tblListaCombinatorias` sincronizada bidireccionalmente con `frmAprobarOpex`.
* **Flujo de Interacción:** El Gestor TDP pulsa aprobar en `HU-FIJ-043`, completa `PEP2`/`GRAFO` (CAPEX) o marca una casilla en `LISTA DE COMBINATORIAS` verificando el autocompletado (OPEX), pulsa `Aceptar`, confirma `SI` en `dlgConfirmarValidacionMayorista`, recibe `dlgResultadoValidacionMayorista` (`MSG-FIJ-846` con el código `ITEM PLAN`), pulsa `OK` y observa el retiro de la fila de la bandeja.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-308 @smoke @happy_path
Escenario: Aprobación CAPEX con ingreso manual de PEP 2 y GRAFO y aprobación OPEX con autocompletado desde LISTA DE COMBINATORIAS
  Dado que un Gestor TDP acciona "btnAprobarCotizacion" sobre una obra MAYORISTA tipo CAPEX
  Entonces "mdlAprobarCotizacionMayorista" muestra "txtPep2" (placeholder "P-0000-00-0000-00000-000"), "txtGrafo" (placeholder "000000000000") y "tblListaPeps" con 5 columnas ("ITEMPLAN", "PEP2", "GRAFO", "ÁREA", "ACCIÓN")
  Cuando digita "PEP2" y "GRAFO", pulsa "btnAceptarAprobacion" ("Aceptar") y confirma "SI" en "dlgConfirmarValidacionMayorista" ("Esta seguro de validar el itemplan?")
  Entonces el sistema asocia directamente ambos valores al "ITEM PLAN" sin exigir validación automática por subproyecto, muestra "dlgResultadoValidacionMayorista" ("MSG-FIJ-846" con código "ITEM PLAN" y botón "OK") y retira la fila de la grilla
  Y para una obra MAYORISTA tipo OPEX, al marcar la casilla "chkSeleccionarCombinatoria" de "tblListaCombinatorias" (8 columnas), se autocompletan "txtLineaOpex", "txtCeco", "txtCuenta" y "txtAreaFuncional"
  Y al pulsar "Aceptar" y confirmar "SI" asocia la combinatoria OPEX al "ITEM PLAN" mostrando "MSG-FIJ-846".

@HU-FIJ-308 @negative @validation
Escenario: Bloqueo al pulsar Aceptar con datos presupuestales CAPEX u OPEX incompletos
  Dado que el Gestor TDP abrió "mdlAprobarCotizacionMayorista"
  Cuando deja vacío "txtPep2" o "txtGrafo" (en modo CAPEX) o alguno de los 4 campos OPEX (en modo OPEX) y pulsa "btnAceptarAprobacion"
  Entonces el sistema bloquea la confirmación y despliega "MSG-FIJ-844".

@HU-FIJ-308 @negative @business_rule
Escenario: Limpieza bidireccional al desmarcar una combinatoria OPEX y bloqueo de acceso EECC
  Dado que el Gestor TDP marcó una combinatoria en "tblListaCombinatorias" autocompletando "txtLineaOpex", "txtCeco", "txtCuenta" y "txtAreaFuncional"
  Cuando vuelve a accionar "chkSeleccionarCombinatoria" para desmarcar dicha fila
  Entonces los 4 campos superiores vuelven a quedar vacíos automáticamente
  Y cualquier intento de un usuario EECC por invocar el endpoint de aprobación mayorista es rechazado con HTTP 403 ("MSG-FIJ-842").

@HU-FIJ-308 @alternative @cancel
Escenario: Cierre del modal APROBAR COTIZACION mediante X o cancelación con NO en diálogo intermedio preservando el expediente pendiente
  Dado que el Gestor TDP ingresó datos o marcó una combinatoria dentro de "mdlAprobarCotizacionMayorista"
  Cuando pulsa el control de cierre "X" ("btnCerrarAprobarModal") o pulsa "NO" ("btnCancelarNoValidar") en "dlgConfirmarValidacionMayorista"
  Entonces el sistema no asocia presupuesto ni aprueba el "ITEM PLAN", manteniéndolo en la grilla principal.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `chk`, `tbl`, `mdl`, `dlg`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-308` en estado `Draft`.
