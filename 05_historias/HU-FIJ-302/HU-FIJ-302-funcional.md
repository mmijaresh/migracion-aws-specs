---
id: "HU-FIJ-302"
title: "Especificación Funcional: Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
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
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-302 — Especificación Funcional: Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC en Registrar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `REGISTRAR COTIZACION` (`/reCoti`)  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-302.md](HU-FIJ-302.md) | [HU-FIJ-302-tecnica.md](HU-FIJ-302-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC — `TERRITORIO_INGENIERIA_CONTRATAS`) con custodia vigente en Etapa 3 *(o Gestor de Integratel TDP únicamente en la excepción de Etapa 1 cuando cotizó directamente sin derivar a la contrata)*,
* **Quiero:** Accionar desde la columna `ENVIAR` el disparador habilitado en Etapa 3 (`CON EVIDENCIA`), confirmar el despacho (`Sí, enviar`) para remitir formalmente la cotización al Gestor de Integratel (TDP) en el módulo `Validar Cotización Red` (o `Validar Cotización Mayorista` si el proyecto corresponde a `MAYORISTA`), retirar el ItemPlan de la bandeja `/reCoti` (pasando su seguimiento histórico exclusivamente a `Consulta Cotización Red`), asentar el movimiento `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) en la bitácora y propagar con exactitud el **usuario EECC** y la **fecha** de envío hacia `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red`,
* **Para:** Formalizar el cierre de la formulación económica de la EECC e iniciar la revisión vinculante por parte del Gestor de Integratel (TDP), asegurando trazabilidad íntegra y consistente de la autoría EECC durante todo el ciclo de vida de la cotización.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Una vez que la Empresa Colaboradora (EECC) registra las partidas valorizadas y adjunta el archivo de evidencia (`HU-FIJ-300`), el expediente pasa a **Etapa 3 (`CON EVIDENCIA` / `COTIZADO`)**. En esta etapa la obra continúa bajo control de la EECC en la bandeja `REGISTRAR COTIZACION` (`/reCoti`), manteniendo habilitado tanto el control de edición en la columna `ACCIÓN` (por si requiere ajustar evidencias o partidas antes de cerrar) como el disparador de envío formal `btnEnviarValidacion` en la columna `ENVIAR`.

Al accionar `btnEnviarValidacion` y confirmar explícitamente **`Sí, enviar`** en el diálogo de confirmación, se ejecuta la transición crítica de **Etapa 3 → Etapa 4 (`PDT. VALIDAR`)**, transfiriendo el expediente hacia **`Validar Cotización Red`** (o hacia **`Validar Cotización Mayorista`** cuando el proyecto pertenece a `MAYORISTA`) y **retirando el ItemPlan de la bandeja `/reCoti`**. A partir de ese instante, la trazabilidad del movimiento `ENVIO DE COTIZACION` y el seguimiento posterior del expediente se consultan exclusivamente desde **`Consulta Cotización Red`** (`HU-FIJ-039` y `HU-FIJ-299`), garantizando en el modelo objetivo (TO-BE) que el **usuario EECC** y la **fecha** exactos de este envío sean los valores exhibidos en `USUARIO COTIZACION` y `FECHA COTIZACION` (incluso tras sucesivos reenvíos luego de devoluciones) y en `USUARIO ENVIO` y `FECHA ENVIO` dentro de la bandeja de validación.

* **Paso Previo en la Operación:** La EECC completó el registro de partidas/montos y la carga de evidencia en `HU-FIJ-300`, situando el ItemPlan en Etapa 3 (`ESTADO PLAN = Pre Registro`, `SITUACIÓN. = CON EVIDENCIA`, `TOTAL > 0.00`, ej. ItemPlan `26-1111313275` de `TECHTRONIC` con `MONTO MO = 123.00`, `MONTO MAT = 321.00`, `TOTAL = 444.00`).
* **Paso Posterior en la Operación:** El ItemPlan sale de `/reCoti`, ingresa automáticamente a `Validar Cotización Red` (o `Validar Cotización Mayorista` si el proyecto es `MAYORISTA`) para que el Gestor TDP lo apruebe, devuelva o rechace, y aparece en estado `PDT. VALIDAR` en `Consulta Cotización Red` (`HU-FIJ-039`) reflejando `USUARIO COTIZACION` = usuario EECC remitente, `FECHA COTIZACION` actualizada y el asiento `ENVIO DE COTIZACION` en `Historial de acciones` (`HU-FIJ-299`).
* **Premisas de Estado:**
  * `SITUACIÓN. == CON EVIDENCIA` y `TOTAL > 0.00` (`RN-COT-05`).
  * Archivo de evidencia cargado y confirmado previamente (`HU-FIJ-300`).
  * Custodia operativa vigente del actor autenticado sobre el ItemPlan.
* **Dentro del Alcance:**
  * Habilitación condicional del control `btnEnviarValidacion` en la columna `ENVIAR` exclusivamente en Etapa 3 (`CON EVIDENCIA` y `TOTAL > 0.00`).
  * Diálogo modal de confirmación preventiva `dlgConfirmarEnvioValidacion` con acciones `Sí, enviar` y `Cancel`.
  * Despacho vinculante con transición Etapa 3 → Etapa 4 (`PDT. VALIDAR`), retiro reactivo de la fila en `/reCoti` y enrutamiento automático a `Validar Cotización Red` o `Validar Cotización Mayorista`.
  * Asiento inmutable `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) y propagación exacta de autoría EECC y fecha hacia `Consulta Cotización Red` y la bandeja de validación.
  * Estandarización TO-BE del mensaje de éxito `MSG-FIJ-098` incorporando el código `ITEMPLAN` procesado.
* **Fuera del Alcance:**
  * La consulta multicriterio y grilla de 16 columnas de `/reCoti` (`HU-FIJ-040`).
  * El registro de partidas/montos y la carga Dropzone de evidencia (`HU-FIJ-300`).
  * La derivación manual de custodia desde Gestor TDP hacia EECC (`HU-FIJ-301`).
  * La consulta del modal `Historial de acciones` dentro de `/reCoti` (`HU-FIJ-303`).
  * Las acciones de aprobación, devolución o rechazo ejecutadas por el Gestor TDP en *Validar Cotización Red* (`HU-FIJ-304` a `HU-FIJ-307`) o *Validar Cotización Mayorista* (`HU-FIJ-308`).

### 2.2 Matriz de Controles y Comportamiento de Pantalla (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
| :--- | :--- | :---: | :--- | :--- |
| `btnEnviarValidacion` | Botón de Fila (Col. `ENVIAR`) | Sí | Habilitado exclusivamente para la EECC en Etapa 3 (`CON EVIDENCIA`) —o Gestor TDP en excepción de Etapa 1 cotizada sin derivación— (`onClick`). | Verifica `SITUACIÓN. == CON EVIDENCIA` y `TOTAL > 0.00` (`MSG-FIJ-096`); abre `dlgConfirmarEnvioValidacion`. Mientras no se confirme el despacho, el control de edición en `ACCIÓN` permanece activo. |
| `dlgConfirmarEnvioValidacion` | Diálogo de Confirmación | Sí | Solicita confirmación explícita previa a la transferencia vinculante hacia `Validar Cotización Red` (o `Validar Cotización Mayorista`). | Advierte que tras el envío el expediente pasará a revisión de Integratel; expone `btnConfirmarEnvioVal` (**`Sí, enviar`**) y `btnCancelarEnvioVal` (`Cancel`). |
| `btnConfirmarEnvioVal` | Botón de Confirmación | Sí | Rotulado **`Sí, enviar`** (`onClick`). | Activa `spnEnviandoValidacion`, bloquea doble clic, despacha el expediente a la bandeja de validación destino, asienta `ENVIO DE COTIZACION`, propaga usuario EECC/fecha a `Consulta Cotización Red`, retira la fila de `/reCoti` y despliega `MSG-FIJ-098` con el código `ITEMPLAN`. |
| `btnCancelarEnvioVal` | Botón de Cancelación | Sí | Rotulado `Cancel` (`onClick`). | Cierra `dlgConfirmarEnvioValidacion` sin ejecutar cambios, preservando el expediente en Etapa 3 (`CON EVIDENCIA`) con edición y envío disponibles. |
| `spnEnviandoValidacion` | Indicador de Carga | No | Feedback operativo durante la confirmación del despacho. | Mantiene deshabilitados los controles del diálogo mientras concluye la transacción remota. |
| `tstNotificacionAlerta` | Notificación Flotante | No | Feedback de éxito, validación bloqueante o error de operación. | Despliega `MSG-FIJ-098` (éxito con código `ITEMPLAN`), `MSG-FIJ-096` (precondición no cumplida), `MSG-GLO-001` / `MSG-GLO-002` (seguridad) o `MSG-FIJ-097` (error interno). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (SSOT — Permiso DB `114` en `/reCoti`)

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Rol / Tipo de Actor | Scope OAuth2 Target | Responsabilidad y Atribuciones en el Despacho |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC (Titular Principal)** | `fija:eecc_registro_cotizacion_red:write` | **Actor Principal en Etapa 3 → Etapa 4:** Despacha formalmente las cotizaciones de su propia empresa colaboradora que se encuentren en `CON EVIDENCIA` y `TOTAL > 0.00` hacia la bandeja de validación TDP, quedando registrado como autor exacto en `USUARIO COTIZACION` y `USUARIO ENVIO`. |
| `104`, `144`, `145`, `126`, `132`, `124`, `150`, `151`, `115`, `121`, `146`, `113`, `106` | **Gestores, Soporte y Jefaturas Integratel (13 perfiles TDP)** | Despliegue, Territorio PEX/PIN, O&M, Planificación, Mayorista, Soporte | **Gestor TDP (Excepción Etapa 1)** | `fija:registro_cotizacion_red:write` | **Excepción Operativa:** Únicamente habilitado para despachar a validación si cotizó directamente el ItemPlan en Etapa 1 sin haberlo derivado previamente a la EECC. Tras la derivación a EECC, no puede enviar en nombre de la contrata. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | **Soporte TI / Auditoría** | `fija:admin:soporte` | Auditoría integral de trazabilidad de envíos, verificación de propagación de autoría y soporte técnico controlado. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Titularidad Exclusiva del Envío en Etapa 3 (`RN-GLO-001`, `RN-FIJ-002`):** Cuando el expediente fue derivado a la Empresa Colaboradora (Etapa 2 → Etapa 3), únicamente un usuario autenticado de la contrata asignada (`TERRITORIO_INGENIERIA_CONTRATAS`) puede accionar `btnEnviarValidacion` y despachar la propuesta. El Gestor TDP no puede ejecutar el envío sobre expedientes bajo custodia EECC.
* **Separación Estricta Formulación vs. Validación (`RN-FIJ-002`):** El despacho desde `REGISTRAR COTIZACION` cierra definitivamente la captura económica y transfiere la custodia al módulo `Validar Cotización Red` (o `Validar Cotización Mayorista`). Ningún usuario EECC tiene atribuciones para aprobar, devolver o rechazar su propia cotización.
* **Aislamiento Estricto entre Empresas Colaboradoras (`RN-GLO-001`):** Una EECC no puede invocar el despacho sobre ItemPlans adjudicados a otra contratista; cualquier intento cruzado es rechazado con bloqueo perimetral (`MSG-GLO-002`).
* **Integridad de Autoría (`RN-GLO-002`):** El identificador de usuario remitente y la marca temporal del envío son determinados de forma automática e inmutable a partir de la sesión autenticada, prohibiendo cualquier alteración manual en los campos de seguimiento de `Consulta Cotización Red` y `Validar Cotización Red`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC y Pertenencia EECC | Exige sesión vigente, scope `fija:eecc_registro_cotizacion_red:write` (o `fija:registro_cotizacion_red:write` solo en excepción Etapa 1 TDP sin derivación), segmento `FIJA` y coincidencia estricta entre la contrata del usuario autenticado y la EECC adjudicada al ItemPlan. | Seguridad / ABAC |
| `RN-GLO-002` | Registro de `ENVIO DE COTIZACION` y Propagación de Autoría TO-BE | Asienta `ENVIO DE COTIZACION` (`"Se envio la cotizacion para revision."`) en la bitácora (consultable en `Consulta Cotización Red`, `HU-FIJ-299`, al retirarse la fila de `/reCoti`) y propaga **exactamente el usuario EECC y la fecha de este envío** hacia `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red` (incluso tras reenvíos posteriores a devoluciones) y hacia `USUARIO ENVIO` y `FECHA ENVIO` en validación. | Auditoría / TO-BE |
| `RN-FIJ-001` | Transición Etapa 3 → Etapa 4 (`PDT. VALIDAR`) y Retiro de `/reCoti` | Al confirmarse el envío, el ItemPlan transiciona de Etapa 3 (`CON EVIDENCIA`) a Etapa 4 (`PDT. VALIDAR`), se retira de la bandeja `/reCoti` quedando bloqueado contra edición y despliega `MSG-FIJ-098` (con el código `ITEMPLAN` en TO-BE). | Transición |
| `RN-FIJ-002` | Enrutamiento a Bandeja de Validación TDP | Transfiere la custodia de validación exclusivamente al Gestor TDP en `Validar Cotización Red`, o en `Validar Cotización Mayorista` cuando el proyecto corresponde a `MAYORISTA`. | Integración / SoD |
| `RN-COT-05` | Requisitos Previos de Despacho (`CON EVIDENCIA` y `TOTAL > 0`) | Bloquea preventivamente y en servidor el despacho si falta archivo de evidencia cargado, si la situación no es `CON EVIDENCIA` o si el importe `TOTAL` es menor o igual a `0.00` (`MSG-FIJ-096`). | Bloqueante |

### 4.2 Catálogo Oficial de Mensajes (SSOT Desduplicada)

| Código Mensaje | Tipo / Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-098` | Éxito | `"La cotización fue enviada exitosamente a la bandeja de validación de Integratel."` *(Estandarización TO-BE: incluye explícitamente el código `ITEMPLAN` procesado).* | Confirmación exitosa del despacho formal en `dlgConfirmarEnvioValidacion` (`Sí, enviar`). |
| `MSG-GLO-001` | Seguridad | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` | Expiración de sesión al accionar `btnEnviarValidacion` o confirmar `Sí, enviar`. |
| `MSG-GLO-002` | Seguridad | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` | Usuario sin permiso autorizado o intento de envío de un ItemPlan asignado a otra EECC. |
| `MSG-FIJ-096` | Bloqueante | `"La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada."` | Intento de envío cuando `SITUACIÓN.` es distinta de `CON EVIDENCIA`, falta evidencia adjunta o `TOTAL <= 0.00`. |
| `MSG-FIJ-097` | Error | `"Error Interno"` | Fallo técnico durante la confirmación del despacho; mantiene el expediente sin cambios en Etapa 3. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación de Etapa 3 y Confirmación Preventiva"]
        A(["🟢 Inicio: EECC visualiza ItemPlan en /reCoti"]) --> B{"¿SITUACIÓN es CON EVIDENCIA y TOTAL mayor a 0.00?"}
        B -- "No" --> C["Control btnEnviarValidacion no disponible / Bloqueo MSG-FIJ-096"]
        C --> Z1(["🔴 Fin: Despacho Bloqueado"])
        B -- "Sí" --> D["Acciona btnEnviarValidacion en columna ENVIAR"]
        D --> E["Despliega diálogo dlgConfirmarEnvioValidacion (Sí, enviar / Cancel)"]
        E --> F{"¿Usuario confirma Sí, enviar?"}
        F -- "Cancel" --> G["Cierra diálogo manteniendo Etapa 3 (CON EVIDENCIA) y edición activa"]
        G --> Z2(["🔴 Fin: Envío Cancelado"])
    end

    subgraph S2 ["2. Validación de Seguridad, Enrutamiento y Propagación de Autoría"]
        F -- "Sí, enviar" --> H["Activa spnEnviandoValidacion y valida sesión, scope y pertenencia EECC"]
        H --> I{"¿Sesión activa y custodia autorizada?"}
        I -- "No (Expirada)" --> J["Notifica MSG-GLO-001"]
        I -- "No (Sin privilegios / Otra EECC)" --> K["Rechaza operación y notifica MSG-GLO-002"]
        I -- "Sí" --> L["Transiciona a Etapa 4 (PDT. VALIDAR) y asienta ENVIO DE COTIZACION"]
        L --> M["Propaga usuario EECC y fecha exactos a USUARIO/FECHA COTIZACION y USUARIO/FECHA ENVIO"]
        M --> N{"¿El proyecto corresponde a MAYORISTA?"}
        N -- "Sí" --> O["Enruta expediente a Validar Cotización Mayorista"]
        N -- "No" --> P["Enruta expediente a Validar Cotización Red"]
        O --> Q["Retira fila de /reCoti y despliega MSG-FIJ-098 con código ITEMPLAN"]
        P --> Q
        Q --> Z3(["🔴 Fin: Expediente en Validación TDP y auditable en Consulta Cotización Red"])
    end

    J --> Z1
    K --> Z1
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial en Etapa 3 (`CON EVIDENCIA`):** La fila del ItemPlan en la grilla de `REGISTRAR COTIZACION` exhibe los importes consolidados (`MONTO MO`, `MONTO MAT`, `TOTAL > 0.00`), `ESTADO PLAN = Pre Registro`, el control de edición aún disponible en `ACCIÓN` y el control `btnEnviarValidacion` habilitado en la columna `ENVIAR`.
* **Estado de Confirmación Modal (`dlgConfirmarEnvioValidacion`):** Al accionar `btnEnviarValidacion`, se presenta un diálogo modal solicitando confirmación expresa para remitir la cotización a validación de Integratel, exponiendo los botones `btnConfirmarEnvioVal` (`Sí, enviar`) y `btnCancelarEnvioVal` (`Cancel`).
* **Estado Enviando (`spnEnviandoValidacion`):** Tras pulsar `Sí, enviar`, el diálogo activa el indicador de carga y bloquea cualquier clic adicional evitando envíos duplicados.
* **Estado Despacho Exitoso (`MSG-FIJ-098`):** Se cierra el diálogo, se despliega `tstNotificacionAlerta` con `MSG-FIJ-098` indicando el código `ITEMPLAN` remitido, y la fila es retirada inmediatamente de la grilla de `/reCoti` sin recargar la página ni perder los filtros vigentes.
* **Estado de Error o Bloqueo:** Ante fallas de precondición (`MSG-FIJ-096`), seguridad (`MSG-GLO-001` / `MSG-GLO-002`) o error técnico (`MSG-FIJ-097`), el sistema muestra la notificación correspondiente y conserva la fila en Etapa 3 sin pérdida de información.

---

## 7. Escenarios Operativos de Referencia

1. **Despacho Estándar de Cotización PEXT por EECC:** Un operador de `TECHTRONIC` visualiza el ItemPlan `26-1111313275` (`DESPLIEGUE PEXT 2026` / `LI07386_COMANDANTE_ESPINAR`, `MONTO MO = 123.00`, `MONTO MAT = 321.00`, `TOTAL = 444.00`, `Pre Registro`) en Etapa 3 (`CON EVIDENCIA`). Pulsa `btnEnviarValidacion`, confirma `Sí, enviar`, recibe `MSG-FIJ-098` con el código `26-1111313275` y observa el retiro inmediato de la fila en `/reCoti`. El Gestor TDP recibe el expediente en `Validar Cotización Red` y en `Consulta Cotización Red` figuran exactamente el usuario de `TECHTRONIC` y la fecha/hora del envío.
2. **Despacho de Cotización de Proyecto Mayorista:** Una EECC envía formalmente un ItemPlan asociado al proyecto `MAYORISTA` en Etapa 3 (`CON EVIDENCIA`). El sistema ejecuta el mismo protocolo de auditoría y propagación de autoría, pero enruta automáticamente el expediente hacia la bandeja **`Validar Cotización Mayorista`**.
3. **Reenvío Posterior a una Devolución TDP:** Si un Gestor TDP devolvió previamente una cotización desde validación para corrección, la EECC actualiza partidas y evidencia (`HU-FIJ-300`) y vuelve a accionar `btnEnviarValidacion` → `Sí, enviar`. El sistema registra un nuevo movimiento `ENVIO DE COTIZACION` y actualiza `USUARIO COTIZACION` y `FECHA COTIZACION` en `Consulta Cotización Red` con el usuario EECC y marca temporal del último reenvío.
4. **Cancelación Preventiva del Despacho:** La EECC abre `dlgConfirmarEnvioValidacion`, detecta que necesita ajustar una partida antes de cerrar y pulsa `Cancel`. El diálogo se cierra manteniendo el ItemPlan en Etapa 3 (`CON EVIDENCIA`) con la acción de edición y el botón de envío disponibles.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-302 @cotizacion @registro_cotizacion_red
Característica: Envío Formal de Cotización a Validar Cotización Red y Propagación Exacta de Autoría EECC
  Como Empresa Colaboradora (EECC) en custodia de un ItemPlan en Etapa 3
  Quiero despachar formalmente la cotización desde la columna ENVIAR confirmando "Sí, enviar"
  Para transferirlo a validación TDP y propagar con exactitud el usuario y fecha de envío a Consulta Cotización Red

  @smoke @happy_path
  Escenario: Envío formal exitoso de la EECC a Validar Cotización Red con propagación exacta de autoría
    Dado que un usuario de la EECC visualiza el ItemPlan "26-1111313275" en Etapa 3 ("CON EVIDENCIA") con "TOTAL" mayor a 0.00
    Cuando pulsa "btnEnviarValidacion" en la columna "ENVIAR" y confirma "Sí, enviar" en "dlgConfirmarEnvioValidacion"
    Entonces el sistema muestra "MSG-FIJ-098" incluyendo el código "26-1111313275" y retira el ItemPlan de la bandeja "/reCoti" transfiriéndolo hacia "Validar Cotización Red"
    Y registra "ENVIO DE COTIZACION" ("Se envio la cotizacion para revision.") propagando exactamente el usuario EECC y fecha a "USUARIO COTIZACION" y "FECHA COTIZACION" en "Consulta Cotización Red" (donde queda disponible su historial).

  @happy_path @mayorista
  Escenario: Enrutamiento automático hacia Validar Cotización Mayorista para proyectos MAYORISTA
    Dado que un usuario de la EECC visualiza un ItemPlan del proyecto "MAYORISTA" en Etapa 3 ("CON EVIDENCIA") con "TOTAL" mayor a 0.00
    Cuando pulsa "btnEnviarValidacion" y confirma "Sí, enviar" en "dlgConfirmarEnvioValidacion"
    Entonces el sistema transfiere el expediente hacia "Validar Cotización Mayorista", lo retira de "/reCoti" y propaga usuario EECC y fecha de envío a "Consulta Cotización Red".

  @negative @validation
  Escenario: Bloqueo de envío cuando la cotización carece de evidencia o presenta total en cero
    Dado que un ItemPlan permanece en "SIN EVIDENCIA" o con "TOTAL" igual a 0.00
    Cuando se intenta invocar el envío a validación
    Entonces el sistema bloquea la operación y retorna el mensaje "MSG-FIJ-096".

  @negative @business_rule
  Escenario: Bloqueo de envío cruzado por un usuario perteneciente a otra Empresa Colaboradora
    Dado que un usuario EECC intenta despachar a validación un ItemPlan asignado a otra empresa colaboradora
    Cuando el servicio de validación de acceso verifica la pertenencia de la empresa colaboradora
    Entonces rechaza la solicitud con acceso denegado y retorna "MSG-GLO-002".

  @alternative @cancel
  Escenario: Cancelación del diálogo de envío preservando la Etapa 3 (CON EVIDENCIA)
    Dado que la EECC abrió "dlgConfirmarEnvioValidacion" sobre un ItemPlan en "CON EVIDENCIA"
    Cuando pulsa "btnCancelarEnvioVal" ("Cancel")
    Entonces el diálogo se cierra sin transferir el expediente a validación
    Y mantiene "SITUACIÓN" en "CON EVIDENCIA" con el botón de edición y envío aún disponibles.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Botón de Envío en Columna `ENVIAR` en Etapa 3 (`CON EVIDENCIA`)
![Botón de Envío en Columna ENVIAR - Etapa 3](assets/Boton%20enviar%20cotizaci%C3%B3n.png)

* **Hallazgos Corroborados en la Evidencia:**
  * Pantalla `REGISTRAR COTIZACION` mostrando el ItemPlan `26-1111313275` (`PROYECTO = DESPLIEGUE PEXT 2026`, `SUB PROYECTO = LI07386_COMANDANTE_ESPINAR`, `EECC = TECHTRONIC`, `JEFATURA = LIMA`, `REGION = LIMA`, `ESTADO PLAN = Pre Registro`).
  * Importes persistidos tras el paso previo (`HU-FIJ-300`): `MONTO MO = 123.00`, `MONTO MAT = 321.00`, `TOTAL = 444.00`.
  * Habilitación simultánea del disparador `btnEnviarValidacion` en la columna `ENVIAR` y del control de edición en la columna `ACCIÓN` antes de confirmar el despacho definitivo hacia validación.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:**
  * `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC).
  * `HU-FIJ-040` (Consulta de Vista Dual y Grilla de 16 Columnas en `/reCoti`).
  * `HU-FIJ-300` (Registro de Cotización Obligatoria por Partidas TO-BE, Carga Dropzone y paso a Etapa 3 `CON EVIDENCIA`).
* **Historias Relacionadas y Consumidoras:**
  * `HU-FIJ-301` (Derivación manual de custodia TDP → EECC en `/reCoti`).
  * `HU-FIJ-303` (Auditoría en Modal `Historial de acciones` dentro de `/reCoti`).
  * `HU-FIJ-039` y `HU-FIJ-299` (`Consulta Cotización Red`: visualización del estado `PDT. VALIDAR`, `USUARIO COTIZACION`, `FECHA COTIZACION` e historial con `ENVIO DE COTIZACION`).
  * `HU-FIJ-042` / `HU-FIJ-304` a `HU-FIJ-307` (`Validar Cotización Red`) y `HU-FIJ-043` / `HU-FIJ-308` (`Validar Cotización Mayorista`).
* **Flujo Origen y Flujos Downstream:**
  * [cotizacion-registro_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)
  * [subflujo_04_despacho_bandeja_validacion.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md)
  * [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)
  * [cotizacion-consulta_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md)
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Titularidad EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) y excepción Etapa 1 TDP + Segregación de Funciones (SoD) documentadas en Sección 3.
- [x] Precondiciones bloqueantes (`CON EVIDENCIA` y `TOTAL > 0.00`), diálogo confirmatorio (`Sí, enviar` / `Cancel`), retiro de `/reCoti`, enrutamiento dual (`Validar Cotización Red` / `Validar Cotización Mayorista`) y propagación exacta de autoría EECC documentados.
- [x] Mensajes oficiales SSOT (`MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-096`, `MSG-FIJ-097`, `MSG-FIJ-098`) alineados con estandarización TO-BE.
- [x] Cero referencias a estructuras físicas de base de datos, SQL, código fuente o detalles estéticos/colores de interfaz.
- [x] Cero rutas absolutas; evidencia visual enlazada de forma estrictamente relativa (`assets/Boton%20enviar%20cotizaci%C3%B3n.png`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial de la especificación funcional `HU-FIJ-302` basada en `HU-FIJ-302-input.md`, flujo `FL-FIJ-RT-RECOTI` (`subflujo_04_despacho_bandeja_validacion.md`) y la evidencia corroborada (`Boton enviar cotización.png`). |
