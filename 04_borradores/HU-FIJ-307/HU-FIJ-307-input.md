---
id: "HU-FIJ-307"
title: "Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada en Validar Cotización Red"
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
  - "RN-VAL-03"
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

> **Identificador:** `HU-FIJ-307`  
> **Flujo Origen:** `FL-FIJ-RT-VALCOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-307` (✅ Entregado)
* **Título de la Historia:** Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada en Validar Cotización Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Red (`VALIDAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (16 perfiles operativos TDP SSOT del módulo) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar el botón de rechazo (`btnRechazarCotizacion`) en la columna `ACCIONES`, ingresar obligatoriamente el sustento en el modal **`Motivo de rechazo`** (`"Ingrese el motivo del rechazo para continuar"`), confirmar con **`Sí, rechazar!`** y visualizar la confirmación `Operación Exitosa` (estandarizada en TO-BE con el código `ITEM PLAN` y la acción de rechazo) para retirar el expediente de `VALIDAR COTIZACION` y reflejarlo como rechazado en el historial de `Consulta Cotización Red` (✅ Entregado)
* **Valor / Beneficio (Para):** Desestimar formalmente cotizaciones inviables registrando el sustento auditable del rechazo y saneando la cola pendiente de validación (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * Los 16 perfiles operativos TDP del módulo (sin acceso para EECC ni auditoría de solo lectura).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validar_cotizacion_red:write`.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (Gestor TDP registrado en `RECHAZO DE COTIZACION`).
* **Comportamiento en Frontend (Angular 18+):** `btnRechazarCotizacion` habilitado bajo `*hasPermission="'fija:validar_cotizacion_red:write'"`. `frmMotivoRechazo` bloquea confirmación si `txtMotivoRechazo` está vacío (`MSG-FIJ-845`).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/rechazar` protegido con `@PreAuthorize` (`custom:tipo_actor == 'TDP'`). Valida motivo no vacío (`MSG-FIJ-845`), actualiza el expediente como rechazado (`CANCELAR COTIZACION` en consulta), asienta `RECHAZO DE COTIZACION` con el motivo en `Historial de acciones` y retira el registro de la bandeja activa.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** A diferencia de la devolución (`HU-FIJ-306`, que opera como rollback hacia `REGISTRAR COTIZACIÓN`), la acción **Rechazar cotización** cierra definitivamente el trámite de cotización por inviabilidad técnica, económica o operativa, retirando el expediente de `VALIDAR COTIZACION` y registrando el motivo ingresado en el historial de `Consulta Cotización Red` bajo situación `CANCELAR COTIZACION` (`RECHAZO DE COTIZACION`). (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP revisó el expediente (`HU-FIJ-042`) y su evidencia (`HU-FIJ-304`) determinando su rechazo definitivo. (✅ Entregado)
* **Paso posterior en la operación:** El expediente se retira inmediatamente de `VALIDAR COTIZACION` y queda auditable como rechazado (`CANCELAR COTIZACION`) con el motivo exacto en `Consulta Cotización Red` (`HU-FIJ-039` / `HU-FIJ-299`). (✅ Entregado)
* **Premisas de Estado:** Expediente pendiente en `VALIDAR COTIZACION` y texto no vacío obligatorio en `Motivo de rechazo` (`RN-VAL-03`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La aprobación con control CAPEX/OPEX y Solicitud OC (`HU-FIJ-305`) y la devolución como rollback (`HU-FIJ-306`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal `Motivo de rechazo` | [Motivo de rechazo.png](assets/Motivo%20de%20rechazo.png) | Corrobora los literales As-Is: título `"Motivo de rechazo"`, subtítulo `"Ingrese el motivo del rechazo para continuar."`, área de texto editable (`pruebas dev`) y botones `"Si, rechazar!"` / `"Cancel"` sobre `25-1365196657`. |
| Confirmación y Retiro de Fila | [Mensaje de confirmación.png](assets/Mensaje%20de%20confirmaci%C3%B3n.png) | Corrobora el diálogo de éxito As-Is (`"Operación éxitosa."` / `"Se actualizo correctamente!"` / botón `"OK"`) y el retiro inmediato de la fila `25-1365196657` de la grilla de fondo tras el rechazo. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `btn`, `mdl`, `dlg`, `spn`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnRechazarCotizacion` | Botón de Fila (Col. `ACCIONES`) | Sí | Botón de rechazo en la fila (`onClick`). | Abre `mdlMotivoRechazo` inicializando `frmMotivoRechazo`. | ✅ Entregado |
| `mdlMotivoRechazo` | Modal de Rechazo | Sí | Captura obligatoria de la justificación de rechazo. | Título literal: **`Motivo de rechazo`**. Subtítulo literal: **`Ingrese el motivo del rechazo para continuar.`**. | ✅ Entregado |
| `frmMotivoRechazo` | Formulario Reactivo | Sí | Valida motivo obligatorio antes de enviar (`onSubmit`). | Bloquea confirmación con `MSG-FIJ-845` si el texto está vacío. | ✅ Entregado |
| `txtMotivoRechazo` | Área de Texto (`textarea`) | Sí | Campo obligatorio para digitar el motivo del rechazo (`onInput` / `onBlur`, ej. `pruebas dev`). | Obligatorio (`Validators.required`, máx. 500 caracteres). | ✅ Entregado |
| `btnConfirmarRechazar` | Botón de Confirmación | Sí | Rotulado As-Is **`Si, rechazar!`** *(To-Be: `Sí, rechazar!`)* (`onClick`). | Valida `txtMotivoRechazo`, muestra `spnProcesandoRechazo`, registra el rechazo en servidor, retira la fila de la grilla y abre `dlgRechazoExitoso`. | ✅ Entregado |
| `btnCancelarRechazo` | Botón de Cancelación | Sí | Rotulado **`Cancel`** (`onClick`). | Descarta lo digitado y cierra `mdlMotivoRechazo` sin rechazar el expediente. | ✅ Entregado |
| `dlgRechazoExitoso` | Diálogo de Éxito | Sí | Confirma el rechazo exitoso (`MSG-FIJ-848`). | As-Is: título **`Operación éxitosa.`**, mensaje **`Se actualizo correctamente!`**. **TO-BE:** corregir ortografía (`Operación Exitosa`) e incluir código `ITEM PLAN` y acción de rechazo; botón `btnOkRechazo` (**`OK`**). | ✅ Entregado |
| `spnProcesandoRechazo` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga y alertas `MSG-FIJ-845`, `MSG-FIJ-841`, `MSG-FIJ-842`. | Evita envíos duplicados. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo Gestores TDP con `fija:validar_cotizacion_red:write` pueden rechazar cotizaciones. | Seguridad / Bloqueante |
| `RN-GLO-002` | Asiento Inmutable de `RECHAZO DE COTIZACION` | Registra en `Historial de acciones` fecha/hora, Gestor TDP y motivo exacto del rechazo visibles en `Consulta Cotización Red`. | Auditoría |
| `RN-FIJ-001` | Retiro Definitivo de Bandeja de Validación | Retira inmediatamente el ItemPlan de `VALIDAR COTIZACION` reflejándolo como `CANCELAR COTIZACION` en `Consulta Cotización Red`. | Transición |
| `RN-VAL-03` | Justificación Obligatoria en Rechazo | Bloquea `Sí, rechazar!` si `txtMotivoRechazo` está vacío (`MSG-FIJ-845`). | Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-FIJ-848`  
  *Texto AS-IS corroborado:* `"Operación éxitosa. — Se actualizo correctamente!"`  
  *Estandarización TO-BE:* Corregir ortografía (`"Operación Exitosa"`) e incluir explícitamente el código `ITEM PLAN` rechazado y la acción ejecutada.
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-841`: `"Su sesión ha expirado, ingrese nuevamente!!"`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."`
  * `MSG-FIJ-845`: `"Debe ingresar un motivo."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de textos y retiro de fila.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlMotivoRechazo` (`txtMotivoRechazo`, `btnConfirmarRechazar`, `btnCancelarRechazo`, `dlgRechazoExitoso`):**
  * *Función Operativa:* Captura obligatoriamente la justificación técnica/económica y ejecuta el rechazo definitivo de la cotización.
  * *Evento / Acción Disparadora:* `onClick` en `btnRechazarCotizacion` abre el modal; `onClick` en `btnConfirmarRechazar` (`Sí, rechazar!`) valida motivo y persiste el rechazo; `onClick` en `btnCancelarRechazo` (`Cancel`) aborta.
  * *Validación y Reglas Asociadas:* Valida texto no vacío (`MSG-FIJ-845`) y autorización exclusiva TDP (`RN-GLO-001`).
  * *Feedback Visual al Usuario:* Spinner `spnProcesandoRechazo`, confirmación `Operación Exitosa` (TO-BE con código `ITEM PLAN`) y retiro inmediato de la fila al pulsar `OK`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modal `MatDialog` titulado `Motivo de rechazo` con subtítulo normativo, área de texto validada y botones `Sí, rechazar!` / `Cancel`, seguido de confirmación `Operación Exitosa` (`OK`).
* **Manejo de Estado Reactivo:** `FormGroup` con `Validators.required` y actualización reactiva de la grilla en Angular Signals.
* **Flujo de Interacción:** El Gestor TDP pulsa `btnRechazarCotizacion`, registra la justificación en `txtMotivoRechazo`, pulsa `Sí, rechazar!`, verifica `Operación Exitosa` (con el código `ITEM PLAN`) y pulsa `OK`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-307 @smoke @happy_path
Escenario: Rechazo exitoso de cotización con motivo obligatorio y confirmación estandarizada TO-BE
  Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION"
  Cuando acciona "btnRechazarCotizacion", ingresa la justificación en "txtMotivoRechazo" y pulsa "btnConfirmarRechazar" ("Sí, rechazar!")
  Entonces se muestra "dlgRechazoExitoso" ("Operación Exitosa") indicando el código de ItemPlan y la acción de rechazo (TO-BE)
  Y al pulsar "OK" el expediente se retira de "VALIDAR COTIZACION" y queda reflejado como rechazado ("CANCELAR COTIZACION" / "RECHAZO DE COTIZACION") con el motivo en "Consulta Cotización Red".

@HU-FIJ-307 @negative @validation
Escenario: Bloqueo de rechazo cuando el campo de motivo se deja vacío
  Dado que el Gestor TDP abrió "mdlMotivoRechazo"
  Cuando deja vacío "txtMotivoRechazo" y pulsa "btnConfirmarRechazar" ("Sí, rechazar!")
  Entonces el sistema bloquea la transacción y despliega "MSG-FIJ-845": "Debe ingresar un motivo."

@HU-FIJ-307 @negative @business_rule
Escenario: Bloqueo de rechazo ante intento de invocación por usuario EECC
  Dado que un usuario EECC intenta invocar el endpoint de rechazo de validación
  Cuando el backend verifica "custom:tipo_actor"
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-FIJ-842".

@HU-FIJ-307 @alternative @cancel
Escenario: Cancelación del modal Motivo de rechazo preservando el expediente en validación
  Dado que el Gestor TDP digitó un texto parcial en "txtMotivoRechazo"
  Cuando pulsa "btnCancelarRechazo" ("Cancel")
  Entonces el modal se cierra sin rechazar la cotización y mantiene la fila pendiente en "VALIDAR COTIZACION".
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
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-307` en estado `Draft`.
