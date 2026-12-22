---
id: "HU-FIJ-301"
title: "Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-COT-02"
legacy_reference:
  route: "/reCoti"
  permission_db_id: 114
  endpoint: "controllers/cf_cotizacion/C_registrar_cotizacion.php::sendToEC"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-301`  
> **Flujo Origen:** `FL-FIJ-RT-RECOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-301` (✅ Entregado)
* **Título de la Historia:** Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Registro Cotización Red (`REGISTRAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `MAYORISTA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Accionar de forma exclusiva como Gestor TDP el botón `Enviar a EECC` en la columna `ENVIAR EECC` sobre un ItemPlan en Etapa 1 (`Pre Registro`, `SIN EVIDENCIA`), confirmar la operación en el diálogo `"Esta seguro de enviar la Cotizacion a la contrata?"` (`Si, enviar!` / `Cancel`) y recibir la confirmación `Operación Exitosa` (incorporando el código `ITEMPLAN` en TO-BE) para transferir la custodia de cotización a la Empresa Colaboradora (EECC) (✅ Entregado)
* **Valor / Beneficio (Para):** Delegar formalmente la formulación presupuestal a la EECC asignada bloqueando simultáneamente la edición directa para TDP (`ENVIAR` y `ACCIÓN` muestran `EECC`), habilitando la visibilidad del expediente en la bandeja de la contrata y dejando constancia inmutable `ENVIO A EECC` en el historial (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * Los 14 perfiles TDP del módulo (`DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `MAYORISTA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`).
  * **Exclusión Mandatoria:** Los perfiles EECC nunca visualizan ni pueden invocar `Enviar a EECC`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:registro_cotizacion_red:write` (con `custom:tipo_actor == "TDP"`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor == "TDP"` y `sub` (identidad del Gestor TDP estampada en `ENVIO A EECC`).
* **Comportamiento en Frontend (Angular 18+):** `btnEnviarEecc` solo se renderiza bajo `*hasPermission="'fija:registro_cotizacion_red:write'"` para actores TDP cuando el registro aún está en Etapa 1 (no derivado).
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/cotizaciones-red/{itemplan}/derivar-eecc` protegido con `@PreAuthorize("hasAuthority('SCOPE_fija:registro_cotizacion_red:write') and authentication.token.claims['custom:tipo_actor'] == 'TDP'")`. Verifica que el ItemPlan esté en `Pre Registro` y no derivado previamente; retorna HTTP `401` (`MSG-GLO-001`) y HTTP `403` (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando nace un ItemPlan en `Pre Registro` (Etapa 1), inicialmente solo aparece en la vista del Gestor TDP. Si el gestor decide que la cotización sea elaborada por la Empresa Colaboradora asignada, ejecuta la derivación `Enviar a EECC`, lo que transfiere la custodia (Etapa 1 → Etapa 2): para TDP desaparecen el botón `ENVIAR EECC` y el control de edición en `ACCIÓN` (mostrando el texto `EECC` en `ENVIAR` y `ACCIÓN`), mientras el ItemPlan se vuelve visible y editable para la EECC. En filas en estado `APROBADO`, la celda `ENVIAR EECC` permanece vacía. (✅ Entregado)
* **Paso previo en la operación:** El Gestor TDP localiza el ItemPlan en Etapa 1 (`Pre Registro`, `SITUACIÓN. = SIN EVIDENCIA`) dentro de la grilla de 16 columnas de `REGISTRAR COTIZACION` (`HU-FIJ-040`). (✅ Entregado)
* **Paso posterior en la operación:** El ItemPlan aparece automáticamente en la vista EECC de `REGISTRAR COTIZACION` (`HU-FIJ-040`) habilitando el registro de cotización por partidas y evidencia (`HU-FIJ-300`), y queda asentado en `"Historial de acciones"` (`HU-FIJ-303`) como `ENVIO A EECC` (`"Se cambio la cotizacion a EECC."`). (✅ Entregado)
* **Premisas de Estado:** El ItemPlan debe encontrarse en Etapa 1 (`Pre Registro`, `SIN EVIDENCIA`, aún no derivado a la EECC). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * El registro de montos/partidas y carga Dropzone (`HU-FIJ-300`).
  * El envío formal de la EECC hacia *Validar Cotización Red* (`HU-FIJ-302`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Vista TDP — Botón `ENVIAR EECC` en Etapa 1 | [Vista TDP - Enviar EECC.png](assets/Vista%20TDP%20-%20Enviar%20EECC.png) | Corrobora que la acción en la columna `ENVIAR EECC` se habilita exclusivamente en Vista TDP sobre filas en `SITUACIÓN. = SIN EVIDENCIA` no derivadas, permaneciendo vacía en filas `APROBADO`. |
| Vista TDP — Estado Post-Derivación (`EECC`) | [Vista TDP - Enviado a la EECC.png](assets/Vista%20TDP%20-%20Enviado%20a%20la%20EECC.png) | Corrobora que tras derivar el ItemPlan a la contrata (Etapa 2), en Vista TDP tanto `ENVIAR` como `ACCIÓN` muestran el texto literal `EECC` (sin control de edición), con `ESTADO PLAN = Pre Registro`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`lbl`, `btn`, `dlg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnEnviarEecc` | Botón de Fila (Col. `ENVIAR EECC`) | Sí | Tooltip literal **`Enviar a EECC`** (`onClick`). Exclusivo TDP en Etapa 1. | Despliega `dlgConfirmarDerivacionEecc`. Desaparece de la fila una vez confirmada la derivación. | ✅ Entregado |
| `dlgConfirmarDerivacionEecc` | Diálogo de Confirmación | Sí | Advierte el traspaso de custodia y bloqueo temporal para TDP (`MSG-FIJ-094`). | Título literal: **`Esta seguro de enviar la Cotizacion a la contrata?`**. Subtítulo literal: **`Recuerde que luego tendra que esperar que la contrata cargue la informacion!`**. | ✅ Entregado |
| `btnConfirmarEnviarEecc` | Botón de Confirmación | Sí | Rotulado **`Si, enviar!`** (`onClick`). | Muestra `spnDerivandoEecc`, transfiere custodia a EECC, registra `ENVIO A EECC` en historial y abre `dlgDerivacionExitosa`. | ✅ Entregado |
| `btnCancelarDerivacion` | Botón de Cancelación | Sí | Rotulado **`Cancel`** (`onClick`). | Cierra `dlgConfirmarDerivacionEecc` sin derivar ni modificar el ItemPlan. | ✅ Entregado |
| `dlgDerivacionExitosa` | Diálogo de Éxito | Sí | Confirma el traspaso exitoso de custodia (`MSG-FIJ-095`). | Título literal: **`Operación Exitosa`**. Mensaje AS-IS: **`Se actualizo correctamente!`** — **Estandarización TO-BE:** incluir explícitamente el código `ITEMPLAN` (`"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."`). | ✅ Entregado |
| `btnOkDerivacion` | Botón de Cierre Éxito | Sí | Rotulado **`OK`** (`onClick`). | Cierra `dlgDerivacionExitosa` y refresca la fila en grilla mostrando **`EECC`** en `ENVIAR` y `ACCIÓN` y removiendo `btnEnviarEecc`. | ✅ Entregado |
| `spnDerivandoEecc` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback durante la derivación y alertas de error (`MSG-FIJ-097`). | Bloquea doble clic durante la operación. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Exclusividad TDP de Derivación | Solo perfiles TDP (`custom:tipo_actor == "TDP"`) pueden accionar `Enviar a EECC`; toda invocación desde EECC se bloquea con HTTP `403`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Asiento de Evento `ENVIO A EECC` | Persiste en `"Historial de acciones"` el movimiento `ENVIO A EECC` con usuario Gestor TDP, fecha/hora y comentario literal `"Se cambio la cotizacion a EECC."`. | Auditoría |
| `RN-FIJ-001` | Precondición Etapa 1 (`Pre Registro` no Derivado) | Impide re-derivar un ItemPlan que ya se encuentre bajo custodia EECC, en estado `APROBADO` o fuera de `Pre Registro`. | Transición |
| `RN-COT-02` | Bloqueo TDP y Habilitación EECC tras Derivación | Tras confirmar `Si, enviar!`, TDP visualiza `EECC` en `ENVIAR` y `ACCIÓN` (sin control de edición), desaparece `ENVIAR EECC`, y el ItemPlan se habilita inmediatamente en la vista de la EECC asignada. | Transición / SoD |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Confirmación (Modal):** `MSG-FIJ-094`  
  *Texto oficial:* `"Esta seguro de enviar la Cotizacion a la contrata? Recuerde que luego tendra que esperar que la contrata cargue la informacion!"`
* **Mensaje de Éxito:** `MSG-FIJ-095`  
  *Texto oficial:* `"Se actualizo correctamente!"` *(Estandarización TO-BE: `"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."`)*
* **Mensajes de Seguridad y Error:**
  * `MSG-GLO-001`: `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."`
  * `MSG-GLO-002`: `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."`
  * `MSG-FIJ-097`: `"Error Interno"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de estados.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnEnviarEecc` y `dlgConfirmarDerivacionEecc` (`btnConfirmarEnviarEecc`, `btnCancelarDerivacion`):**
  * *Función Operativa:* Ejecuta con doble confirmación Poka-Yoke la transferencia de custodia de un ItemPlan en Etapa 1 desde el Gestor TDP hacia la EECC asignada.
  * *Evento / Acción Disparadora:* `onClick` en `btnEnviarEecc` abre el diálogo; `onClick` en `btnConfirmarEnviarEecc` (`Si, enviar!`) dispara el cambio transaccional; `onClick` en `btnCancelarDerivacion` (`Cancel`) aborta.
  * *Validación y Reglas Asociadas:* Solo disponible para TDP en Etapa 1 (`RN-COT-02`).
  * *Feedback Visual al Usuario:* Spinner `spnDerivandoEecc` y transición a `dlgDerivacionExitosa`.
* **`dlgDerivacionExitosa` (`btnOkDerivacion`):**
  * *Función Operativa:* Informa al Gestor TDP que la derivación se procesó satisfactoriamente, identificando en TO-BE el código del `ITEMPLAN` actualizado.
  * *Evento / Acción Disparadora:* `onClick` en `btnOkDerivacion` (`OK`) cierra el diálogo y actualiza la fila en la grilla.
  * *Validación y Reglas Asociadas:* Sincroniza inmediatamente la fila para reemplazar el control de edición por `EECC` y ocultar `btnEnviarEecc`.
  * *Feedback Visual al Usuario:* Confirmación `Operación Exitosa` con código `ITEMPLAN` y refresco inmediato de la fila.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Secuencia de 2 diálogos modales (`MatDialog`): confirmación con advertencia clara (`Si, enviar!` / `Cancel`) seguida de diálogo de éxito (`Operación Exitosa` + código `ITEMPLAN` + `OK`).
* **Manejo de Estado Reactivo:** Actualización reactiva in-place de la fila en Angular Signals tras pulsar `OK` sin perder los filtros activos de `HU-FIJ-040`.
* **Flujo de Interacción:** El Gestor TDP pulsa `Enviar a EECC`, lee la advertencia, confirma `Si, enviar!`, verifica `Operación Exitosa` con el código `ITEMPLAN`, pulsa `OK` y confirma que `ENVIAR` y `ACCIÓN` muestran `EECC`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-301 @smoke @happy_path
Escenario: Derivación exitosa de ItemPlan a la EECC con confirmación estandarizada TO-BE
  Dado que un Gestor TDP con scope "fija:registro_cotizacion_red:write" visualiza el ItemPlan "26-1384871482" en Etapa 1 ("SIN EVIDENCIA")
  Cuando acciona "btnEnviarEecc" ("Enviar a EECC")
  Entonces se abre "dlgConfirmarDerivacionEecc" con el título "Esta seguro de enviar la Cotizacion a la contrata?" y subtítulo "Recuerde que luego tendra que esperar que la contrata cargue la informacion!"
  Cuando pulsa "btnConfirmarEnviarEecc" ("Si, enviar!")
  Entonces se muestra "dlgDerivacionExitosa" ("Operación Exitosa") incluyendo el código "26-1384871482" (TO-BE)
  Y al pulsar "OK" las columnas "ENVIAR" y "ACCIÓN" muestran texto "EECC", desaparece "btnEnviarEecc"
  Y el ItemPlan queda visible en la vista EECC registrando "ENVIO A EECC" ("Se cambio la cotizacion a EECC.") en el historial.

@HU-FIJ-301 @negative @validation
Escenario: Rechazo de derivación duplicada sobre un ItemPlan ya transferido a EECC
  Dado que el ItemPlan "26-1384871482" ya se encuentra en Etapa 2 bajo custodia EECC
  Cuando se intenta invocar nuevamente la derivación a EECC
  Entonces el backend rechaza la solicitud manteniendo la custodia vigente sin duplicar registros en historial.

@HU-FIJ-301 @negative @business_rule
Escenario: Bloqueo de derivación a EECC ante intento de invocación por usuario EECC
  Dado que un usuario con "custom:tipo_actor" igual a "EECC" intenta invocar el endpoint de derivación a EECC
  Cuando el servidor valida el token OAuth2
  Entonces rechaza la petición con HTTP 403 Forbidden y retorna "MSG-GLO-002".

@HU-FIJ-301 @alternative @cancel
Escenario: Cancelación del diálogo de derivación preservando la Etapa 1 para TDP
  Dado que el Gestor TDP abrió "dlgConfirmarDerivacionEecc" sobre "26-1384871482"
  Cuando pulsa "btnCancelarDerivacion" ("Cancel")
  Entonces el diálogo se cierra sin derivar el expediente
  Y el ItemPlan permanece en Etapa 1 con el control de edición en "ACCIÓN" y el botón "btnEnviarEecc" activos.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`lbl`, `btn`, `dlg`, `spn`, `tst`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-301` en estado `Draft`.
