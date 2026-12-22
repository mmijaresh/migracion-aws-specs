---
id: "HU-FIJ-305"
title: "Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO"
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
  - "RN-FIJ-002"
  - "RN-VAL-02"
legacy_reference:
  route: "/validarCotizacion"
  permission_db_id: 115
  endpoint: "controllers/cf_cotizacion/C_validar_cotizacion.php::validarCotizacion"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Critical"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-305`  
> **Flujo Origen:** `FL-FIJ-RT-VALCOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-305` (✅ Entregado)
* **Título de la Historia:** Aprobación Irreversible, Validación Presupuestal CAPEX/OPEX y Solicitud de Creación de OC Exclusivamente por MONTO MO (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Red (`VALIDAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (16 perfiles operativos TDP SSOT del módulo) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar el botón de aprobación (`btnAceptarCotizacion`) en la columna `ACCIONES`, confirmar el diálogo irreversible (`"Está seguro de Aprobar la Cotizacion?"` / `"Recuerde que una vez aceptada la cotizacion no podra revertir!"`, botones `Si, aceptar!` / `Cancel`), ejecutar la validación presupuestal automática para la fase actual (CAPEX vía `PEP` + saldo + estaciones + `MO/MAT`, u OPEX vía `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación` y `MO/MAT`), bloquear la aprobación ante PEP ausente (`"No se encontró una pep configurada, verificar."`), cuenta OPEX sin saldo (`"Cuenta OPEX sin MONTO DISPONIBLE"`) o saldo insuficiente (`MSG-FIJ-846`), y en caso conforme generar automáticamente la **solicitud de creación de Orden de Compra (OC) (`CREACION OC`, estado `PENDIENTE`) tomando exclusivamente `MONTO MO`** (excluyendo `MAT`), mostrando la confirmación estandarizada TO-BE con el código `ITEM PLAN` y retirando inmediatamente el registro de la grilla (✅ Entregado)
* **Valor / Beneficio (Para):** Asegurar control presupuestal estricto CAPEX/OPEX antes de comprometer gasto y garantizar que toda solicitud de creación de Orden de Compra se emita exclusivamente por Mano de Obra (`MONTO MO`) conforme a la normativa financiera transversal de Red Fija (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * Los 16 perfiles operativos TDP del módulo (excluyendo EECC y perfiles de auditoría de solo lectura).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validar_cotizacion_red:write`.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (Gestor TDP registrado en la auditoría de aprobación).
* **Comportamiento en Frontend (Angular 18+):** `btnAceptarCotizacion` se habilita exclusivamente bajo `*hasPermission="'fija:validar_cotizacion_red:write'"`; despliega `dlgConfirmarAprobacion` con advertencia irreversible y, según la respuesta del servidor, presenta `dlgErrorPresupuesto` o `dlgOperacionExitosa` removiendo la fila aprobada.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/cotizaciones-red/validacion/{itemplan}/aprobar` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:validar_cotizacion_red:write') and authentication.token.claims['custom:tipo_actor'] == 'TDP'")`. Ejecuta en transacción atómica: (1) valida `MONTO MO > 0` (`MSG-FIJ-843`) y no duplicidad de OC (`MSG-FIJ-844`), (2) valida presupuesto CAPEX u OPEX para la fase actual (`MSG-FIJ-847` / `MSG-FIJ-846`), (3) genera Solicitud de Creación de OC **únicamente por `MONTO MO`** (nunca `MAT`), (4) asienta `APROBACIÓN DE COTIZACIÓN` en historial preservando `USUARIO ENVIO` y `FECHA ENVIO` de la EECC.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Aprobar una cotización en `VALIDAR COTIZACION` es una decisión irreversible que valida la disponibilidad financiera del subproyecto en la fase actual contra las bandejas administrativas de presupuesto (CAPEX: asociación `proyecto`, `subproyecto`, `fase actual`, `PEP`, `estaciones`, `tipo MO/MAT` y saldo disponible; OPEX: `proyecto`, `subproyecto`, `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación` y `tipo MO/MAT`). Una vez superado este control, se dispara automáticamente la **solicitud de creación de OC únicamente por `MONTO MO`** (ej. si `MO = 200` y `MAT = 3,000`, la solicitud OC se emite por `200`; `MAT` nunca se contabiliza en creación, anulación, certificación ni edición de OC). (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP localizó el expediente (`HU-FIJ-042`) y revisó el archivo de evidencia adjunto (`HU-FIJ-304`). (✅ Entregado)
* **Paso posterior en la operación:** El ItemPlan **desaparece inmediatamente de la grilla** de `VALIDAR COTIZACION`, queda en estado `APROBADO` en `Consulta Cotización Red` (`HU-FIJ-039`) con trazabilidad en `Historial de acciones`, y la Solicitud de Creación de OC por `MONTO MO` (`TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`, con `PEP 1` asignada en CAPEX, verificable en `GESTION DE OBRA` → `LOG SOLICITUD OC`) ingresa al flujo de compras SAP. (✅ Entregado)
* **Premisas de Estado:**
  * `MONTO MO > 0.00` (`MSG-FIJ-843`) y ausencia de solicitud de creación de OC previa (`MSG-FIJ-844`).
  * Configuración presupuestal vigente y saldo disponible en CAPEX (`PEP`) u OPEX (`Cuenta OPEX` / `línea OPEX`) para la fase actual. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * Los flujos de Devolución (`HU-FIJ-306`) y Rechazo (`HU-FIJ-307`).
  * La validación manual directa de `PEP 2`/`GRAFO` o combinatorias `OPEX` específica del proyecto `MAYORISTA` (pertenece a `VALIDAR COTIZACIÓN MAYORISTA`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Diálogo de Validación Irreversible | [Mensaje de validación.png](assets/Mensaje%20de%20validaci%C3%B3n.png) | Corrobora los literales As-Is: título `"Está seguro de Aprobar la Cotizacion?"`, subtítulo `"Recuerde que una vez aceptada la cotizacion no podra revertir!"` y botones `"Si, aceptar!"` / `"Cancel"`. |
| Bloqueo Presupuestal CAPEX (Sin PEP) | [Mensaje de error capex.png](assets/Mensaje%20de%20error%20capex.png) | Corrobora los literales As-Is: título `"No se pudo aprobar la cotizacion!"`, mensaje `"No se encontró una pep configurada, verificar."` y botón `"OK"`, manteniendo el registro en grilla. |
| Bloqueo Presupuestal OPEX (Sin Saldo) | [Mensaje de error opex.png](assets/Mensaje%20de%20error%20opex.png) | Corrobora los literales As-Is para OPEX: título `"No se pudo aprobar la cotizacion!"`, mensaje `"Cuenta OPEX sin MONTO DISPONIBLE"` y botón `"OK"` (ej. sobre `26-9995679546` con `MO = 55.20`, `MAT = 13,895.59`). |
| Confirmación de Aprobación Exitosa | [Mensaje de confirmación.png](assets/Mensaje%20de%20confirmaci%C3%B3n.png) | Corrobora el diálogo de éxito As-Is: título `"Operación éxitosa."`, subtítulo `"Se actualizo correctamente!"` y botón `"OK"` (a corregir ortográficamente y enriquecer en To-Be con `ITEM PLAN` y confirmación de solicitud OC). |
| Verificación Real de Solicitud OC en `GESTION DE OBRA` | [Generación de solicitud - Gestión de obra.png](assets/Generaci%C3%B3n%20de%20solicitud%20-%20Gesti%C3%B3n%20de%20obra.png) | Corrobora en `LOG SOLICITUD OC` sobre `26-9995679546` la generación de `COD SOLICITUD = 2026-12-02141`, `TIPO SOLICITUD = CREACION OC`, `ESTADO = PENDIENTE`, `COSTO = 55.2` (exclusivamente `MONTO MO`, excluyendo `13,895.59` de `MAT`), `TIPO = CAPEX` y `PEP 1 = P-0055-26-2011-00006`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`btn`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAceptarCotizacion` | Botón de Fila (Col. `ACCIONES`) | Sí | Acción de aprobación en fila de la grilla (`onClick`). | Abre `dlgConfirmarAprobacion` para el `ITEM PLAN` seleccionado. | ✅ Entregado |
| `dlgConfirmarAprobacion` | Diálogo de Advertencia | Sí | Advierte irreversibilidad antes de validar presupuesto y emitir OC. | Título literal As-Is: **`Está seguro de Aprobar la Cotizacion?`** *(To-Be: `¿Está seguro de aprobar la Cotización?`)*. Subtítulo literal As-Is: **`Recuerde que una vez aceptada la cotizacion no podra revertir!`** *(To-Be con tildes)*. | ✅ Entregado |
| `btnConfirmarAceptar` | Botón de Confirmación | Sí | Rotulado As-Is **`Si, aceptar!`** *(To-Be: `Sí, aceptar!`)* (`onClick`). | Muestra `spnProcesandoAprobacion`, dispara validación CAPEX/OPEX y, si es conforme, emite solicitud `CREACION OC` por `MONTO MO` abriendo `dlgOperacionExitosa`; si falla presupuesto abre `dlgErrorPresupuesto`. | ✅ Entregado |
| `btnCancelarAprobacion` | Botón de Cancelación | Sí | Rotulado **`Cancel`** (`onClick`). | Cierra `dlgConfirmarAprobacion` sin validar presupuesto ni aprobar el expediente. | ✅ Entregado |
| `dlgErrorPresupuesto` | Diálogo de Advertencia Presupuestal | Condicional | Informa bloqueo por falta de PEP o saldo insuficiente CAPEX/OPEX (`MSG-FIJ-847` / `MSG-FIJ-846`). | Título literal As-Is: **`No se pudo aprobar la cotizacion!`**. Mensajes corroborados: CAPEX sin PEP -> **`No se encontró una pep configurada, verificar.`** (`MSG-FIJ-847`); OPEX sin saldo -> **`Cuenta OPEX sin MONTO DISPONIBLE`** (`MSG-FIJ-846`); CAPEX sin saldo -> **`No tiene presupuesto, verificar.`** (`MSG-FIJ-846`). Botón `btnOkErrorPresupuesto` (**`OK`**). Mantiene la fila en la grilla. | ✅ Entregado |
| `dlgOperacionExitosa` | Diálogo de Éxito | Sí | Confirma aprobación y generación de solicitud `CREACION OC` (`MSG-FIJ-848`). | As-Is: título **`Operación éxitosa.`**, mensaje **`Se actualizo correctamente!`**. **TO-BE:** corregir ortografía (`Operación Exitosa`) y mostrar explícitamente el código **`ITEM PLAN`**, la aprobación y la generación de la solicitud `CREACION OC` por `MONTO MO`, con botón `btnOkExito` (**`OK`**). | ✅ Entregado |
| `spnProcesandoAprobacion` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback durante la validación CAPEX/OPEX y alertas `MSG-FIJ-843`/`MSG-FIJ-844`. | Impide envíos duplicados. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo Gestores TDP con `fija:validar_cotizacion_red:write` pueden aprobar cotizaciones. | Seguridad / Bloqueante |
| `RN-GLO-002` | Auditoría e Integridad de Trazabilidad | Registra `APROBACIÓN DE COTIZACIÓN` en `Historial de acciones` preservando exactos `USUARIO ENVIO` y `FECHA ENVIO` de la EECC. | Auditoría |
| `RN-FIJ-001` | Salida Inmediata de Grilla al Aprobar | Confirmada la aprobación, el ItemPlan desaparece inmediatamente de `VALIDAR COTIZACION` y figura como `APROBADO` en `Consulta Cotización Red`. | Transición |
| `RN-FIJ-002` | Validación Presupuestal CAPEX / OPEX en Fase Actual | **CAPEX:** valida `proyecto`, `subproyecto`, `fase actual`, `PEP`, `estaciones` habilitadas, `tipo` (`MO`/`MAT`) y saldo disponible (`MSG-FIJ-847`: `"No se encontró una pep configurada, verificar."` si no existe PEP; `MSG-FIJ-846` si no tiene saldo). **OPEX:** valida `proyecto`, `subproyecto`, `CECO`, `cuenta`, `área funcional`, `línea OPEX`, `fase`, `estación` y `tipo` (`MO`/`MAT`) con monto disponible (`MSG-FIJ-846`: `"Cuenta OPEX sin MONTO DISPONIBLE"`). | Bloqueante / Financiero |
| `RN-VAL-02` | Generación Automática de Solicitud de Creación de OC Exclusivamente por `MONTO MO` | Emite automáticamente la Solicitud de Creación de OC tomando **exclusivamente `MONTO MO`** (ej. `100`/`200`/`300` en MO sin considerar `2,000`/`3,000`/`4,000` en MAT). El componente **`MAT` nunca se contabiliza** en creación, anulación, certificación ni edición de OC. Exige `MONTO MO > 0` (`MSG-FIJ-843`) y no duplicidad (`MSG-FIJ-844`). | Transaccional / Financiero |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-FIJ-848`  
  *Texto AS-IS corroborado:* `"Operación éxitosa. — Se actualizo correctamente!"`  
  *Estandarización TO-BE:* Corregir ortografía (`"Operación Exitosa"`) e incluir explícitamente el código `ITEM PLAN` aprobado y la confirmación de generación de la solicitud `CREACION OC` por `MONTO MO`.
* **Mensajes de Validación y Bloqueo Presupuestal:**
  * `MSG-FIJ-841`: `"Su sesión ha expirado, ingrese nuevamente!!"`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."`
  * `MSG-FIJ-843`: `"El monto de la Mano de Obra no puede Ser 0."`
  * `MSG-FIJ-844`: `"El ItemPlan ya cuenta con una solicitud de creación de OC."`
  * `MSG-FIJ-846`: `"No se pudo aprobar la cotizacion! — Cuenta OPEX sin MONTO DISPONIBLE"` (OPEX) / `"No tiene presupuesto, verificar."` (CAPEX sin saldo).
  * `MSG-FIJ-847`: `"No se pudo aprobar la cotizacion! — No se encontró una pep configurada, verificar."`
* **Texto de Diálogo de Confirmación:**
  * AS-IS corroborado: `"Está seguro de Aprobar la Cotizacion?"` / `"Recuerde que una vez aceptada la cotizacion no podra revertir!"` *(To-Be normalizado ortográficamente)*.

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de mensajes y generación de solicitud OC.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`dlgConfirmarAprobacion` (`btnConfirmarAceptar`, `btnCancelarAprobacion`):**
  * *Función Operativa:* Advierte al Gestor TDP que la aprobación no puede revertirse antes de validar presupuesto CAPEX/OPEX y emitir la Solicitud de Creación de OC.
  * *Evento / Acción Disparadora:* `onClick` en `btnAceptarCotizacion` abre el diálogo; `onClick` en `btnConfirmarAceptar` (`Sí, aceptar!`) ejecuta la transacción; `onClick` en `btnCancelarAprobacion` (`Cancel`) aborta.
  * *Validación y Reglas Asociadas:* Valida `MONTO MO > 0`, no duplicidad de OC, presupuesto CAPEX/OPEX y genera OC exclusivamente por `MONTO MO` (`RN-VAL-02`).
  * *Feedback Visual al Usuario:* Spinner `spnProcesandoAprobacion`; si falla presupuesto muestra `dlgErrorPresupuesto` (`MSG-FIJ-847` o `MSG-FIJ-846`); si tiene éxito muestra `dlgOperacionExitosa` (TO-BE con código `ITEM PLAN` y confirmación OC) y remueve inmediatamente la fila de la grilla.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Secuencia controlada de diálogos (`MatDialog`): confirmación irreversible → (a) diálogo de bloqueo presupuestal preservando fila, o (b) diálogo de éxito estandarizado retirando la fila reactivamente.
* **Manejo de Estado Reactivo:** Bloqueo de concurrencia durante `spnProcesandoAprobacion` y sincronización inmediata de la tabla en Angular Signals.
* **Flujo de Interacción:** El Gestor TDP pulsa `btnAceptarCotizacion`, confirma `Sí, aceptar!`, recibe la confirmación con el código `ITEM PLAN` y la solicitud OC generada por `MONTO MO`, pulsa `OK` y observa que el expediente salió de la bandeja.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-305 @smoke @happy_path
Escenario: Aprobación exitosa con presupuesto CAPEX/OPEX disponible y Solicitud de Creación de OC exclusivamente por MONTO MO
  Dado que un Gestor TDP visualiza un ItemPlan en "VALIDAR COTIZACION" con "MONTO MO" igual a 200.00, "MONTO MAT" igual a 3,000.00 y presupuesto CAPEX u OPEX disponible para la fase actual
  Cuando acciona "btnAceptarCotizacion", lee "¿Está seguro de aprobar la Cotización?" y pulsa "btnConfirmarAceptar" ("Sí, aceptar!")
  Entonces el sistema valida la disponibilidad presupuestal y genera automáticamente la Solicitud de Creación de OC exclusivamente por 200.00 (excluyendo totalmente los 3,000.00 de MAT)
  Y muestra "dlgOperacionExitosa" indicando el código de ItemPlan, la aprobación y la solicitud de creación de OC generada (TO-BE)
  Y el ItemPlan desaparece inmediatamente de la grilla y queda como "APROBADO" en "Consulta Cotización Red".

@HU-FIJ-305 @negative @validation
Escenario: Bloqueo de aprobación cuando MONTO MO es cero o ya existe una solicitud de creación de OC
  Dado que un ItemPlan presenta "MONTO MO" igual a 0.00
  Cuando el Gestor TDP confirma "Sí, aceptar!"
  Entonces el backend rechaza la aprobación mostrando "MSG-FIJ-843" sin generar ninguna solicitud de OC
  Y si el ItemPlan ya cuenta con solicitud de creación previa, muestra "MSG-FIJ-844".

@HU-FIJ-305 @negative @business_rule
Escenario: Bloqueo presupuestal CAPEX (sin PEP configurada) u OPEX (cuenta sin monto disponible) en fase actual
  Dado que un ItemPlan CAPEX pertenece a un subproyecto sin PEP configurada para la fase actual
  Cuando el Gestor TDP confirma "Sí, aceptar!" en "dlgConfirmarAprobacion"
  Entonces el sistema bloquea la aprobación y muestra "dlgErrorPresupuesto" con título "No se pudo aprobar la cotizacion!" y mensaje "No se encontró una pep configurada, verificar." ("MSG-FIJ-847")
  Y si corresponde a un subproyecto OPEX cuya cuenta carece de saldo disponible muestra "Cuenta OPEX sin MONTO DISPONIBLE" ("MSG-FIJ-846") manteniendo el registro en la grilla.

@HU-FIJ-305 @alternative @cancel
Escenario: Cancelación del diálogo irreversible de aprobación sin validar presupuesto ni emitir OC
  Dado que el Gestor TDP abrió "dlgConfirmarAprobacion"
  Cuando pulsa "btnCancelarAprobacion" ("Cancel")
  Entonces el diálogo se cierra sin aprobar la cotización, sin emitir solicitud de OC y manteniendo el ItemPlan en la grilla.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`btn`, `dlg`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-305` en estado `Draft`.
