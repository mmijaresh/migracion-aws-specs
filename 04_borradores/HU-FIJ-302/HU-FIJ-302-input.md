---
id: "HU-FIJ-302"
title: "Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
  - "HU-FIJ-300"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-05"
legacy_reference:
  route: "/reCoti"
  permission_db_id: 114
  endpoint: "controllers/cf_cotizacion/C_registrar_cotizacion.php::sendCoti"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Critical"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-302`  
> **Flujo Origen:** `FL-FIJ-RT-RECOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-302` (✅ Entregado)
* **Título de la Historia:** Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Registro Cotización Red (`REGISTRAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar desde la columna `ENVIAR` el botón habilitado en Etapa 3 (`CON EVIDENCIA`), confirmar el despacho (`Sí, enviar`) para remitir formalmente la cotización al Gestor de Integratel (TDP) en el módulo `Validar Cotización Red` (o `Validar Cotización Mayorista` si el proyecto es `MAYORISTA`), retirar el ItemPlan de la bandeja `/reCoti` (pasando su seguimiento histórico exclusivamente a `Consulta Cotización Red`), registrar `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) en la bitácora y propagar exactamente el **usuario EECC** y la **fecha** de envío hacia `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red` (✅ Entregado)
* **Valor / Beneficio (Para):** Formalizar el cierre de la formulación económica de la EECC e iniciar la revisión vinculante en `Validar Cotización Red` asegurando trazabilidad íntegra y consistente de la autoría EECC en todo el ciclo de cotización (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Empresa Colaboradora (EECC):** `TERRITORIO_INGENIERIA_CONTRATAS` (titular del envío en Etapa 3 → Etapa 4).
  * *(Excepción Etapa 1 sin derivación: Gestor TDP cuando cotizó directamente sin derivar a EECC).*
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:eecc_registro_cotizacion_red:write` (EECC) o `fija:registro_cotizacion_red:write` (TDP solo si cotizó directamente en Etapa 1).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor`, `custom:eecc_id` (coincidente con la contrata asignada) y `sub` (usuario EECC propagado como `USUARIO COTIZACION` / `USUARIO ENVIO`).
* **Comportamiento en Frontend (Angular 18+):** `btnEnviarValidacion` en la columna `ENVIAR` se habilita **únicamente** cuando `SITUACIÓN. == "CON EVIDENCIA"` y `TOTAL > 0.00` (manteniendo aún la edición en `ACCIÓN` antes del despacho). Tras confirmar `Sí, enviar`, el registro es retirado de la bandeja `/reCoti` para su atención en validación.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/cotizaciones-red/{itemplan}/enviar-validacion` protegido con `@PreAuthorize`, valida estado `CON EVIDENCIA` y `TOTAL > 0` (`MSG-FIJ-096`), enruta la obra hacia `Validar Cotización Red` (o `Validar Cotización Mayorista` si el proyecto es `MAYORISTA`), registra `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) y **propaga exactamente el usuario autenticado EECC y la fecha de envío** hacia `USUARIO COTIZACION` / `FECHA COTIZACION` (`Consulta Cotización Red`) y `USUARIO ENVIO` / `FECHA ENVIO` (`Validar Cotización Red`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Guardar montos y archivo de evidencia (`HU-FIJ-300`) deja el expediente en Etapa 3 (`CON EVIDENCIA` / `COTIZADO`), todavía bajo control de la EECC con `btnEnviarValidacion` habilitado en `ENVIAR` y edición activa en `ACCIÓN`. El envío formal desde la columna `ENVIAR` ejecuta la transición crítica a Etapa 4 (`PDT. VALIDAR`), transfiriendo el expediente hacia `Validar Cotización Red` (o `Validar Cotización Mayorista`) y **retirando el ItemPlan de la bandeja `/reCoti`**, por lo que la trazabilidad del movimiento `ENVIO DE COTIZACION` y el seguimiento posterior se visualizan exclusivamente desde `Consulta Cotización Red` (`HU-FIJ-039` y `HU-FIJ-299`), garantizando en TO-BE que el usuario EECC y fecha exactos de este hito sean los exhibidos en `USUARIO COTIZACION` y `FECHA COTIZACION`. (✅ Entregado)
* **Paso previo en la operación:** La EECC registró las partidas/montos y cargó el archivo de evidencia en `HU-FIJ-300`, situando el ItemPlan en Etapa 3 (`CON EVIDENCIA`, `TOTAL > 0`, ej. `26-1111313275` con `MONTO MO = 123.00`, `MONTO MAT = 321.00`, `TOTAL = 444.00`). (✅ Entregado)
* **Paso posterior en la operación:** El ItemPlan sale de `/reCoti`, ingresa automáticamente a `Validar Cotización Red` (o `Validar Cotización Mayorista` cuando el proyecto es `MAYORISTA`) para que el Gestor TDP lo apruebe, devuelva o rechace, y aparece en estado `PDT. VALIDAR` en `Consulta Cotización Red` (`HU-FIJ-039`) con `USUARIO COTIZACION` = usuario EECC remitente, `FECHA COTIZACION` actualizada y movimiento `ENVIO DE COTIZACION` visible en `Historial de acciones` (`HU-FIJ-299`). (✅ Entregado)
* **Premisas de Estado:**
  * `SITUACIÓN. == CON EVIDENCIA` y `TOTAL > 0.00` (`RN-COT-05`).
  * Archivo de evidencia persistido correctamente. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * El registro de partidas/montos y carga Dropzone (`HU-FIJ-300`).
  * La derivación a EECC (`HU-FIJ-301`), la consulta del historial dentro de `/reCoti` (`HU-FIJ-303`) y las acciones de aprobación/devolución/rechazo en *Validar Cotización Red*. (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Botón de Envío en Columna `ENVIAR` (Etapa 3) | [Boton enviar cotización.png](assets/Boton%20enviar%20cotizaci%C3%B3n.png) | Corrobora la habilitación del disparador `btnEnviarValidacion` en la columna `ENVIAR` sobre la fila `26-1111313275` (`TECHTRONIC`, `MONTO MO = 123.00`, `MONTO MAT = 321.00`, `TOTAL = 444.00`, `Pre Registro`) tras guardar la cotización, manteniendo aún la acción de edición en `ACCIÓN` antes del despacho definitivo. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`btn`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnEnviarValidacion` | Botón de Fila (Col. `ENVIAR`) | Sí | Habilitado exclusivamente para EECC en Etapa 3 (`CON EVIDENCIA`) (`onClick`). | Verifica `CON EVIDENCIA` y `TOTAL > 0` (`MSG-FIJ-096`); abre `dlgConfirmarEnvioValidacion`. | ✅ Entregado |
| `dlgConfirmarEnvioValidacion` | Diálogo de Confirmación | Sí | Solicita confirmación explícita antes de remitir a `Validar Cotización Red`. | Expone botones `btnConfirmarEnvioVal` (**`Sí, enviar`**) y `btnCancelarEnvioVal` (`Cancel`). | ✅ Entregado |
| `btnConfirmarEnvioVal` | Botón de Confirmación | Sí | Rotulado **`Sí, enviar`** (`onClick`). | Muestra `spnEnviandoValidacion`, remite la cotización a `Validar Cotización Red`, asienta `ENVIO DE COTIZACION`, propaga usuario EECC/fecha a `Consulta Cotización Red` y muestra `MSG-FIJ-098` (incluyendo código `ITEMPLAN` en TO-BE). | ✅ Entregado |
| `btnCancelarEnvioVal` | Botón de Cancelación | Sí | Rotulado `Cancel` (`onClick`). | Cierra `dlgConfirmarEnvioValidacion` manteniendo el expediente en Etapa 3 (`CON EVIDENCIA`). | ✅ Entregado |
| `spnEnviandoValidacion` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de envío y alertas de bloqueo o éxito. | Despliega `MSG-FIJ-096`, `MSG-FIJ-097` o `MSG-FIJ-098`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC y Pertenencia EECC | Valida scope `fija:eecc_registro_cotizacion_red:write` y coincidencia de `custom:eecc_id` con la contrata adjudicada. | Seguridad / ABAC |
| `RN-GLO-002` | Registro de `ENVIO DE COTIZACION` y Propagación de Autoría TO-BE | Inserta `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) en la bitácora (consultable en `Consulta Cotización Red`, `HU-FIJ-299`, al retirarse la fila de `/reCoti`) y propaga **exactamente el usuario EECC y fecha de este envío** a `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red` (incluso tras reenvíos luego de devoluciones). | Auditoría / TO-BE |
| `RN-FIJ-001` | Transición Etapa 3 → Etapa 4 (`PDT. VALIDAR`) y Retiro de `/reCoti` | Tras confirmar el envío, el ItemPlan desaparece de la grilla de `/reCoti` (para ambos roles en AS-IS) y pasa a `PDT. VALIDAR`, transfiriéndose a la bandeja de validación TDP. | Transición |
| `RN-FIJ-002` | Enrutamiento a Bandeja de Validación TDP | Transfiere la custodia de validación exclusivamente al Gestor TDP en `Validar Cotización Red` (o `Validar Cotización Mayorista` si el proyecto es `MAYORISTA`). | Integración / SoD |
| `RN-COT-05` | Requisitos Previos de Despacho (`CON EVIDENCIA` y `TOTAL > 0`) | Bloquea el envío si falta evidencia cargada o si el importe total es menor o igual a `0.00` (`MSG-FIJ-096`). | Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-FIJ-098`  
  *Texto oficial:* `"La cotización fue enviada exitosamente a la bandeja de validación de Integratel."` *(Estandarización TO-BE: incluye código `ITEMPLAN` procesado).*
* **Mensajes de Validación y Bloqueo:**
  * `MSG-GLO-001`: `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."`
  * `MSG-GLO-002`: `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."`
  * `MSG-FIJ-096`: `"La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada."`
  * `MSG-FIJ-097`: `"Error Interno"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; la evidencia visual As-Is de referencia queda vinculada de forma relativa en la Sección 2.1 únicamente para respaldo de contraste del disparador en Etapa 3.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnEnviarValidacion` y `dlgConfirmarEnvioValidacion` (`btnConfirmarEnvioVal`, `btnCancelarEnvioVal`):**
  * *Función Operativa:* Ejecuta el despacho formal de la cotización desde la EECC hacia la bandeja de validación del Gestor TDP.
  * *Evento / Acción Disparadora:* `onClick` en `btnEnviarValidacion` (solo habilitado en `CON EVIDENCIA`) abre el diálogo; `onClick` en `btnConfirmarEnvioVal` (`Sí, enviar`) ejecuta la transición a Etapa 4; `onClick` en `btnCancelarEnvioVal` descarta.
  * *Validación y Reglas Asociadas:* Valida en cliente y servidor `SITUACIÓN. == CON EVIDENCIA` y `TOTAL > 0` (`MSG-FIJ-096`) y propaga exactamente el usuario EECC y fecha del envío hacia `Consulta Cotización Red` (`RN-GLO-002`).
  * *Feedback Visual al Usuario:* Spinner `spnEnviandoValidacion`, notificación `MSG-FIJ-098` y retiro inmediato de la fila de `/reCoti` al transferirse a validación (quedando su trazabilidad disponible en `Consulta Cotización Red`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) con texto confirmatorio de envío a validación, botones `Sí, enviar` y `Cancel`, y actualización reactiva retirando la fila enviada de la tabla padre (`HU-FIJ-040`).
* **Manejo de Estado Reactivo:** Angular Signals con bloqueo transaccional contra doble clic durante `spnEnviandoValidacion`.
* **Flujo de Interacción:** Tras guardar la cotización en `HU-FIJ-300`, la EECC pulsa `btnEnviarValidacion`, confirma `Sí, enviar`, recibe `MSG-FIJ-098` y el ItemPlan sale de `/reCoti` quedando en `Validar Cotización Red` y auditable en `Consulta Cotización Red`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-302 @smoke @happy_path
Escenario: Envío formal exitoso de la EECC a Validar Cotización Red con propagación exacta de autoría
  Dado que un usuario de la EECC visualiza el ItemPlan "26-1111313275" en Etapa 3 ("CON EVIDENCIA") con "TOTAL" mayor a 0.00
  Cuando pulsa "btnEnviarValidacion" en la columna "ENVIAR" y confirma "Sí, enviar" en "dlgConfirmarEnvioValidacion"
  Entonces el sistema muestra "MSG-FIJ-098" y retira el ItemPlan de la bandeja "/reCoti" transfiriéndolo hacia "Validar Cotización Red"
  Y registra "ENVIO DE COTIZACION" ("Se envio la cotizacion para revision.") propagando exactamente el usuario EECC y fecha a "USUARIO COTIZACION" y "FECHA COTIZACION" en "Consulta Cotización Red" (donde queda disponible su historial).

@HU-FIJ-302 @negative @validation
Escenario: Bloqueo de envío cuando la cotización carece de evidencia o presenta total en cero
  Dado que un ItemPlan permanece en "SIN EVIDENCIA" o con "TOTAL" igual a 0.00
  Cuando se intenta invocar el envío a validación
  Entonces el sistema bloquea la operación y retorna el mensaje "MSG-FIJ-096".

@HU-FIJ-302 @negative @business_rule
Escenario: Bloqueo de envío cruzado por un usuario perteneciente a otra Empresa Colaboradora
  Dado que un usuario EECC intenta despachar a validación un ItemPlan asignado a otra empresa colaboradora
  Cuando el backend verifica "custom:eecc_id"
  Entonces rechaza la solicitud con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-302 @alternative @cancel
Escenario: Cancelación del diálogo de envío preservando la Etapa 3 (CON EVIDENCIA)
  Dado que la EECC abrió "dlgConfirmarEnvioValidacion" sobre un ItemPlan en "CON EVIDENCIA"
  Cuando pulsa "btnCancelarEnvioVal" ("Cancel")
  Entonces el diálogo se cierra sin transferir el expediente a validación
  Y mantiene "SITUACIÓN" en "CON EVIDENCIA" con el botón de edición y envío aún disponibles.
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
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-302` en estado `Draft`.
