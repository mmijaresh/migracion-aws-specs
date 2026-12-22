---
id: "HU-FIJ-306"
title: "Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-042"
  - "HU-FIJ-304"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-01"
legacy_reference:
  route: "/validarCotizacion"
  permission_db_id: 115
  endpoint: "controllers/cf_cotizacion/C_validar_cotizacion.php::validarCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-306`  
> **Flujo Origen:** `FL-FIJ-RT-VALCOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-306` (✅ Entregado)
* **Título de la Historia:** Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Red (`VALIDAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (16 perfiles operativos TDP SSOT del módulo) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar el botón de devolución (`btnDevolverCotizacion`) en la columna `ACCIONES`, ingresar obligatoriamente el motivo en el modal **`Motivo de devolución`** (`"Ingrese el motivo de la devolución para continuar"`), confirmar con **`Sí, devolver!`** visualizando el indicador de espera **`ESPERE POR FAVOR...`** y la confirmación `Operación Exitosa` (estandarizada en TO-BE con el código `ITEM PLAN` y la acción de devolución) para retornar la cotización a `REGISTRAR COTIZACIÓN` como un rollback controlado hacia la EECC (✅ Entregado)
* **Valor / Beneficio (Para):** Devolver ágilmente cotizaciones con observaciones técnicas o económicas sin cancelar la obra, dejando constancia auditable del motivo bajo estado **`DEVUELTO`** en el `Historial de acciones` de `Consulta Cotización Red` para que la EECC las subsane y reenvíe (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * Los 16 perfiles operativos TDP del módulo (sin acceso para EECC ni auditoría de solo lectura).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validar_cotizacion_red:write`.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (Gestor TDP registrado en `DEVOLUCION DE COTIZACION`).
* **Comportamiento en Frontend (Angular 18+):** `btnDevolverCotizacion` se habilita bajo `*hasPermission="'fija:validar_cotizacion_red:write'"`. `frmMotivoDevolucion` valida que `txtMotivoDevolucion` contenga texto obligatorio (`MSG-FIJ-845`) antes de mostrar `spnEsperePorFavor` (`ESPERE POR FAVOR...`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/devolver` protegido con `@PreAuthorize` (`custom:tipo_actor == 'TDP'`). Valida motivo no vacío (`MSG-FIJ-845`), ejecuta rollback devolviendo la obra a `REGISTRAR COTIZACIÓN` (custodia EECC) y asienta `DEVOLUCION DE COTIZACION` + estado **`DEVUELTO`** con el motivo en `Historial de acciones` sin contaminar la regla TO-BE de `USUARIO COTIZACION` cuando la EECC reenvíe.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando el Gestor TDP detecta observaciones subsanables en la evidencia o los montos remitidos por la EECC, la acción **Devolver cotización** funciona como un **rollback controlado**: retira el expediente de `VALIDAR COTIZACION`, lo devuelve a `REGISTRAR COTIZACIÓN` para que la EECC lo vuelva a cotizar/subsanar y registra estado **`DEVUELTO`** junto con el motivo ingresado en el `Historial de acciones` de `Consulta Cotización Red`. (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP revisó la fila (`HU-FIJ-042`) y el archivo adjunto (`HU-FIJ-304`) detectando observaciones que requieren corrección de la EECC. (✅ Entregado)
* **Paso posterior en la operación:** La fila desaparece inmediatamente de `VALIDAR COTIZACION`, la EECC visualiza nuevamente el ItemPlan en `REGISTRAR COTIZACION` (`HU-FIJ-040`), consulta el motivo de devolución en `Historial de acciones` (`HU-FIJ-303` / `HU-FIJ-299`), actualiza su cotización (`HU-FIJ-300`) y la reenvía (`HU-FIJ-302`). (✅ Entregado)
* **Premisas de Estado:** Expediente pendiente en `VALIDAR COTIZACION` y texto no vacío obligatorio en `Motivo de devolución` (`RN-VAL-01`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La aprobación con control CAPEX/OPEX y Solicitud OC (`HU-FIJ-305`) y el rechazo (`HU-FIJ-307`).
  * La corrección y reenvío posterior ejecutados por la EECC en `REGISTRAR COTIZACION` (`HU-FIJ-300` / `HU-FIJ-302`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal `Motivo de devolucion` | [Motivo de devolución.png](assets/Motivo%20de%20devoluci%C3%B3n.png) | Corrobora los literales As-Is: título `"Motivo de devolucion"`, subtítulo `"Ingrese el motivo de la devolucion para continuar."`, área de texto editable (`pruebas dev`) y botones `"Si, devolver!"` / `"Cancel"` sobre `25-1112420249`. |
| Confirmación y Retiro de Fila | [Mensaje de confirmación.png](assets/Mensaje%20de%20confirmaci%C3%B3n.png) | Corrobora el diálogo de éxito As-Is (`"Operación éxitosa."` / `"Se actualizo correctamente!"` / botón `"OK"`) y el retiro inmediato de la fila `25-1112420249` de la grilla de fondo tras la devolución. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `btn`, `mdl`, `dlg`, `spn`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnDevolverCotizacion` | Botón de Fila (Col. `ACCIONES`) | Sí | Botón de devolución en la fila (`onClick`). | Abre `mdlMotivoDevolucion` inicializando `frmMotivoDevolucion`. | ✅ Entregado |
| `mdlMotivoDevolucion` | Modal de Devolución | Sí | Captura obligatoria del sustento de devolución. | Título literal As-Is: **`Motivo de devolucion`** *(To-Be: `Motivo de devolución`)*. Subtítulo literal As-Is: **`Ingrese el motivo de la devolucion para continuar.`** *(To-Be con tilde)*. | ✅ Entregado |
| `frmMotivoDevolucion` | Formulario Reactivo | Sí | Valida que el motivo no sea vacío ni solo espacios (`onSubmit`). | Bloquea confirmación desplegando `MSG-FIJ-845` si falta texto. | ✅ Entregado |
| `txtMotivoDevolucion` | Área de Texto (`textarea`) | Sí | Campo obligatorio para digitar el motivo (`onInput` / `onBlur`, ej. `pruebas dev`). | Obligatorio (`Validators.required`, máx. 500 caracteres). | ✅ Entregado |
| `btnConfirmarDevolver` | Botón de Confirmación | Sí | Rotulado As-Is **`Si, devolver!`** *(To-Be: `Sí, devolver!`)* (`onClick`). | Valida `txtMotivoDevolucion`, muestra `spnEsperePorFavor`, ejecuta rollback a `REGISTRAR COTIZACION`, registra `DEVUELTO` en historial, retira la fila de la grilla y abre `dlgDevolucionExitosa`. | ✅ Entregado |
| `btnCancelarDevolucion` | Botón de Cancelación | Sí | Rotulado **`Cancel`** (`onClick`). | Descarta lo escrito y cierra `mdlMotivoDevolucion` sin alterar el expediente. | ✅ Entregado |
| `spnEsperePorFavor` | Pantalla Intermedia de Carga | Sí | Texto literal **`ESPERE POR FAVOR...`**. | Bloquea interacción mientras el backend procesa la devolución. | ✅ Entregado |
| `dlgDevolucionExitosa` | Diálogo de Éxito | Sí | Confirma el rollback exitoso (`MSG-FIJ-848`). | As-Is: título **`Operación éxitosa.`**, mensaje **`Se actualizo correctamente!`**. **TO-BE:** corregir ortografía (`Operación Exitosa`) e incluir código `ITEM PLAN` y acción de devolución; botón `btnOkDevolucion` (**`OK`**). | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa motivo obligatorio (`MSG-FIJ-845`) o errores de sesión/acceso (`MSG-FIJ-841`, `MSG-FIJ-842`). | Feedback inmediato en pantalla. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo Gestores TDP con scope `fija:validar_cotizacion_red:write` pueden devolver cotizaciones. | Seguridad / Bloqueante |
| `RN-GLO-002` | Registro en `Historial de acciones` como `DEVUELTO` | Persiste `DEVOLUCION DE COTIZACION`, fecha/hora, Gestor TDP y motivo exacto visibles en `Consulta Cotización Red`. | Auditoría |
| `RN-FIJ-001` | Salida de `/valCoti` y Retorno a `/reCoti` | Retira el ItemPlan de `VALIDAR COTIZACION` y lo devuelve a custodia EECC en `REGISTRAR COTIZACIÓN` sin cancelar la obra. | Transición |
| `RN-VAL-01` | Obligatoriedad de Motivo de Devolución | Impide confirmar `Sí, devolver!` si `txtMotivoDevolucion` está vacío (`MSG-FIJ-845`). | Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-FIJ-848`  
  *Texto AS-IS corroborado:* `"Operación éxitosa. — Se actualizo correctamente!"`  
  *Estandarización TO-BE:* Corregir ortografía (`"Operación Exitosa"`) e incluir código `ITEM PLAN` devuelto y referencia al retorno hacia `REGISTRAR COTIZACION`.
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-841`: `"Su sesión ha expirado, ingrese nuevamente!!"`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."`
  * `MSG-FIJ-845`: `"Debe ingresar un motivo."`
* **Pantalla de Carga:** `"ESPERE POR FAVOR..."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de textos y retiro de fila.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlMotivoDevolucion` (`txtMotivoDevolucion`, `btnConfirmarDevolver`, `btnCancelarDevolucion`, `spnEsperePorFavor`, `dlgDevolucionExitosa`):**
  * *Función Operativa:* Recoge el motivo obligatorio de devolución y ejecuta el rollback hacia `REGISTRAR COTIZACIÓN` mostrando el indicador `ESPERE POR FAVOR...` y la confirmación final.
  * *Evento / Acción Disparadora:* `onClick` en `btnDevolverCotizacion` abre el modal; `onClick` en `btnConfirmarDevolver` (`Sí, devolver!`) valida texto obligatorio y ejecuta la devolución; `onClick` en `btnCancelarDevolucion` (`Cancel`) aborta.
  * *Validación y Reglas Asociadas:* Valida motivo no vacío (`MSG-FIJ-845`) y solo permite operación a perfiles TDP (`RN-GLO-001`).
  * *Feedback Visual al Usuario:* Indicador intermedio `ESPERE POR FAVOR...`, diálogo `Operación Exitosa` (TO-BE con código `ITEM PLAN`) y retiro inmediato de la fila al pulsar `OK`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modal `MatDialog` con título `Motivo de devolución`, subtítulo normativo, `textarea` validado con contador de caracteres, botones `Sí, devolver!` y `Cancel`, overlay `ESPERE POR FAVOR...` y confirmación final `OK`.
* **Manejo de Estado Reactivo:** `FormGroup` con `Validators.required` y remoción reactiva de la fila en Angular Signals tras completar el rollback.
* **Flujo de Interacción:** El Gestor TDP pulsa `btnDevolverCotizacion`, digita el motivo, pulsa `Sí, devolver!`, aguarda `ESPERE POR FAVOR...`, visualiza `Operación Exitosa` (con `ITEM PLAN`) y pulsa `OK`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-306 @smoke @happy_path
Escenario: Devolución exitosa como rollback a REGISTRAR COTIZACIÓN con registro DEVUELTO en historial
  Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION"
  Cuando acciona "btnDevolverCotizacion", ingresa un motivo en "txtMotivoDevolucion" y pulsa "btnConfirmarDevolver" ("Sí, devolver!")
  Entonces se muestra el indicador "ESPERE POR FAVOR..." y posteriormente "dlgDevolucionExitosa" ("Operación Exitosa") indicando el código de ItemPlan y la devolución (TO-BE)
  Y al pulsar "OK" la fila desaparece de "VALIDAR COTIZACION", retorna a "REGISTRAR COTIZACIÓN" para subsanación de la EECC y queda registrada como "DEVUELTO" con el motivo en "Historial de acciones" de "Consulta Cotización Red".

@HU-FIJ-306 @negative @validation
Escenario: Bloqueo de devolución cuando el motivo se deja vacío
  Dado que el Gestor TDP abrió "mdlMotivoDevolucion"
  Cuando deja vacío "txtMotivoDevolucion" y pulsa "btnConfirmarDevolver" ("Sí, devolver!")
  Entonces el sistema bloquea la transacción y despliega "MSG-FIJ-845": "Debe ingresar un motivo."

@HU-FIJ-306 @negative @business_rule
Escenario: Bloqueo de devolución ante intento de invocación por usuario EECC
  Dado que un usuario EECC intenta invocar el endpoint de devolución de validación
  Cuando el backend verifica "custom:tipo_actor"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842".

@HU-FIJ-306 @alternative @cancel
Escenario: Cancelación del modal Motivo de devolución preservando el expediente en validación
  Dado que el Gestor TDP digitó un texto parcial en "txtMotivoDevolucion"
  Cuando pulsa "btnCancelarDevolucion" ("Cancel")
  Entonces el modal se cierra sin ejecutar rollback y mantiene la cotización pendiente en "VALIDAR COTIZACION".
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `btn`, `mdl`, `dlg`, `spn`, `frm`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-306` en estado `Draft`.
