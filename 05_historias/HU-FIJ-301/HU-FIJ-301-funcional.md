---
id: "HU-FIJ-301"
title: "Especificación Funcional: Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-RECOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-040"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-COT-02"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-301 — Especificación Funcional: Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP) en Registrar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `REGISTRAR COTIZACION` (`/reCoti`)  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-301.md](HU-FIJ-301.md) | [HU-FIJ-301-tecnica.md](HU-FIJ-301-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `REGISTRAR COTIZACION`,
* **Quiero:** Accionar de forma exclusiva el botón `Enviar a EECC` en la columna `ENVIAR EECC` sobre un ItemPlan en Etapa 1 (`Pre Registro`, `SIN EVIDENCIA` y aún no derivado), confirmar la operación en el diálogo `"Esta seguro de enviar la Cotizacion a la contrata?"` (`Si, enviar!` / `Cancel`) y recibir el diálogo de confirmación `Operación Exitosa` (incorporando explícitamente el código `ITEMPLAN` en el modelo TO-BE) para transferir la custodia de cotización a la Empresa Colaboradora (EECC) asignada,
* **Para:** Delegar formalmente la formulación presupuestal a la EECC asignada bloqueando simultáneamente la edición directa para TDP (`ENVIAR` y `ACCIÓN` muestran `EECC`), habilitando de inmediato la visibilidad del expediente en la bandeja de la contrata y dejando constancia inmutable `ENVIO A EECC` en `"Historial de acciones"`.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Cuando nace un ItemPlan en estado `Pre Registro` (Etapa 1), inicialmente aparece únicamente en la vista del Gestor de Integratel (TDP) dentro de la bandeja `REGISTRAR COTIZACION` (`HU-FIJ-040`). En esta etapa el expediente permanece oculto para la Empresa Colaboradora (EECC) y el Gestor TDP dispone tanto del control de edición en `ACCIÓN` (para cotizar directamente) como del botón `Enviar a EECC` en la columna `ENVIAR EECC`.

Si el Gestor TDP decide delegar la elaboración del presupuesto y carga de evidencias a la contratista asignada, acciona `Enviar a EECC` y confirma en el diálogo de advertencia operativa. Esta confirmación transfiere formalmente la custodia de Etapa 1 a Etapa 2:

* **Efecto Inmediato en Vista TDP:** Desaparece el control de la columna `ENVIAR EECC` y desaparece el control interactivo de edición en `ACCIÓN`; ambas columnas `ENVIAR` y `ACCIÓN` pasan a exhibir el texto literal **`EECC`**, manteniendo el expediente en modo de seguimiento (`ESTADO PLAN = Pre Registro`). En filas que ya se encuentran en situación `APROBADO`, la celda `ENVIAR EECC` permanece vacía y sin acción disponible.
* **Efecto Inmediato en Vista EECC:** El ItemPlan se vuelve automáticamente visible en la bandeja `REGISTRAR COTIZACION` de la Empresa Colaboradora asignada, habilitando el control de edición en `ACCIÓN` para que la contrata registre su cotización por partidas y adjunte la evidencia (`HU-FIJ-300`).
* **Efecto en Trazabilidad:** Se asienta de manera inmutable en `"Historial de acciones"` (`HU-FIJ-303`) el movimiento **`ENVIO A EECC`** con el usuario Gestor TDP, la marca temporal y el comentario literal `"Se cambio la cotizacion a EECC."`.
* **Mejora Obligatoria TO-BE en Confirmación Final:** En el sistema actual (AS-IS) el diálogo `Operación Exitosa` muestra únicamente `"Se actualizo correctamente!"`. En el modelo objetivo (**TO-BE**), la confirmación debe incluir explícitamente el código del ItemPlan afectado (`"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."`), asegurando claridad operativa y uniformidad con el resto de módulos de HubLean.

* **Paso Previo en la Operación:** El Gestor TDP consulta y localiza el ItemPlan en Etapa 1 (`ESTADO PLAN = Pre Registro`, `SITUACIÓN. = SIN EVIDENCIA`, aún no derivado) dentro de la grilla de 16 columnas de `REGISTRAR COTIZACION` (`HU-FIJ-040`).
* **Paso Posterior en la Operación:** El ItemPlan aparece automáticamente en la vista EECC de `REGISTRAR COTIZACION` (`HU-FIJ-040`) habilitando el registro de cotización obligatoria por partidas y carga de evidencia (`HU-FIJ-300`), y su derivación puede auditarse desde el modal `"Historial de acciones"` (`HU-FIJ-303`).
* **Premisas de Estado:** El ItemPlan debe existir y encontrarse en Etapa 1 (`Pre Registro`, `SIN EVIDENCIA` y bajo custodia vigente de TDP).
* **Dentro del Alcance:**
  * Disponibilidad exclusiva del control `btnEnviarEecc` en la columna `ENVIAR EECC` para Gestores TDP sobre expedientes en Etapa 1.
  * Flujo de doble confirmación modal (`dlgConfirmarDerivacionEecc` con `Si, enviar!` / `Cancel`) y diálogo de éxito estandarizado TO-BE (`dlgDerivacionExitosa` con código `ITEMPLAN` y botón `OK`).
  * Bloqueo inmediato de edición en Vista TDP (`EECC` en `ENVIAR` y `ACCIÓN`), remoción de `btnEnviarEecc`, habilitación automática en Vista EECC y asiento `ENVIO A EECC` en historial.
  * Actualización reactiva in-place de la fila en la grilla preservando los filtros activos de `HU-FIJ-040`.
* **Fuera del Alcance:**
  * La consulta general, filtros multicriterio y exportación de la grilla de 16 columnas (`HU-FIJ-040`).
  * El registro de cotización por partidas y carga de evidencia en Dropzone (`HU-FIJ-300`).
  * El envío formal de la cotización desde la EECC hacia *Validar Cotización Red* (`HU-FIJ-302`).
  * La visualización del modal `"Historial de acciones"` (`HU-FIJ-303`).

### 2.2 Matriz de Controles de Pantalla y Diálogos

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Regla de Validación (TO-BE) |
| :--- | :--- | :---: | :--- | :--- |
| `btnEnviarEecc` | Botón de Fila (Columna `ENVIAR EECC`) | Sí | Tooltip literal **`Enviar a EECC`** (`onClick`). Exclusivo para Gestor TDP en Etapa 1 (`Pre Registro`, `SIN EVIDENCIA`, no derivado). | Despliega `dlgConfirmarDerivacionEecc`. Permanece ausente en filas `APROBADO`, en filas ya derivadas y en toda sesión de usuario EECC. Desaparece de la fila tras confirmarse la derivación. |
| `dlgConfirmarDerivacionEecc` | Diálogo Modal de Confirmación | Sí | Advierte el traspaso de custodia y el bloqueo temporal de edición para TDP (`MSG-FIJ-094`). | Título literal: **`Esta seguro de enviar la Cotizacion a la contrata?`**. Subtítulo literal: **`Recuerde que luego tendra que esperar que la contrata cargue la informacion!`**. Expone únicamente `btnConfirmarEnviarEecc` y `btnCancelarDerivacion`. |
| `btnConfirmarEnviarEecc` | Botón de Confirmación | Sí | Rotulado **`Si, enviar!`** (`onClick`). | Activa `spnDerivandoEecc`, bloquea clics repetidos, ejecuta la transferencia de custodia hacia la EECC, registra el evento `ENVIO A EECC` en el historial y abre `dlgDerivacionExitosa`. |
| `btnCancelarDerivacion` | Botón de Cancelación | Sí | Rotulado **`Cancel`** (`onClick`). | Cierra `dlgConfirmarDerivacionEecc` abortando la operación sin derivar ni alterar el ItemPlan. |
| `dlgDerivacionExitosa` | Diálogo Modal de Éxito | Sí | Confirma el traspaso satisfactorio de custodia (`MSG-FIJ-095`). | Título literal: **`Operación Exitosa`**. Mensaje AS-IS: **`Se actualizo correctamente!`**. **Estandarización TO-BE:** **`"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."`**. |
| `btnOkDerivacion` | Botón de Cierre de Éxito | Sí | Rotulado **`OK`** (`onClick`). | Cierra `dlgDerivacionExitosa` y refresca reactivamente la fila en la grilla sin perder los filtros vigentes, mostrando **`EECC`** en `ENVIAR` y `ACCIÓN` y removiendo `btnEnviarEecc`. |
| `spnDerivandoEecc` | Indicador de Carga | No | Retroalimentación visual durante el procesamiento de la derivación. | Deshabilita `btnConfirmarEnviarEecc` y `btnCancelarDerivacion` mientras se procesa la transacción para impedir doble envío. |
| `tstNotificacionAlerta` | Notificación de Alerta | No | Informa excepciones de sesión, autorización, conflicto de estado o error interno. | Despliega los mensajes oficiales `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-001` o `MSG-FIJ-097` preservando el estado previo de la grilla. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Gestor TDP — Permiso `114`)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `REGISTRAR COTIZACION` (Permiso `114` — *Registro de Cotizacion RED*), la operación de derivación `Enviar a EECC` está autorizada **exclusivamente para los 14 perfiles de Integratel (TDP)**:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Tipo de Actor | Scope de Autorización | Responsabilidad y Atribuciones en `HU-FIJ-301` |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:registro_cotizacion_red:write` | Ejecuta derivación `Enviar a EECC` en Etapa 1 para proyectos de apagados y despliegue. |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Deriva expedientes de Planta Interna en `Pre Registro` hacia la contrata asignada. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Deriva cotizaciones territoriales a la EECC y monitorea el bloqueo `EECC` en grilla. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Brinda soporte operativo en derivación a EECC de expedientes en Etapa 1. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisa cartera en `Pre Registro` y autoriza derivaciones a Empresas Colaboradoras. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestiona obras de Planta Externa y transfiere custodia de cotización a la EECC. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Deriva expedientes PEX pendientes de formulación presupuestal por contrata. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Deriva cotizaciones PEX/HFC en Etapa 1 hacia la Empresa Colaboradora asignada. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Deriva a EECC cotizaciones de mantenimiento en jurisdicción O&M Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisa y deriva expedientes O&M en `Pre Registro` hacia las contratistas. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:registro_cotizacion_red:write` | Delega la formulación de cotizaciones de planificación y transporte a la EECC. |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | Gestor TDP | `fija:registro_cotizacion_red:write` | Deriva expedientes mayoristas en Etapa 1 para cotización de la contratista. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:registro_cotizacion_red:write` | Ejecuta soporte transversal de derivación a EECC en obras en Etapa 1. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría integral y soporte técnico sobre transferencias de custodia a EECC. |

### 3.2 Matriz de Segregación de Funciones (SoD) y Exclusiones

* **Exclusividad Absoluta TDP (`RN-GLO-001`):** El perfil **`TERRITORIO_INGENIERIA_CONTRATAS` (ID `127` — Empresa Colaboradora / EECC)** está **terminantemente excluido** de ejecutar derivaciones. La columna `ENVIAR EECC` no habilita `btnEnviarEecc` en sesiones EECC y cualquier intento directo de invocación es rechazado con `MSG-GLO-002`.
* **Transferencia Mutuamente Excluyente de Custodia (`RN-COT-02`):**
  * **Antes de derivar (Etapa 1):** Solo el Gestor TDP visualiza el ItemPlan y puede cotizarlo o derivarlo.
  * **Después de derivar (Etapa 2):** La custodia de formulación pasa de forma exclusiva a la EECC asignada (`TERRITORIO_INGENIERIA_CONTRATAS`). El Gestor TDP pierde la capacidad de edición directa (`ENVIAR` y `ACCIÓN` muestran `EECC`) para evitar conflictos de modificación simultánea entre operadora y contratista.
* **No Re-Derivación ni Alteración de Expedientes Aprobados (`RN-FIJ-001`):** Un expediente ya transferido a la EECC, en situación `APROBADO` o fuera de `Pre Registro` no admite nuevas derivaciones.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición Lógica y Comportamiento Funcional | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Exclusividad TDP de Derivación | Solo perfiles TDP autorizados con sesión activa pueden visualizar y accionar `Enviar a EECC`; toda invocación desde un actor EECC o sin privilegios se bloquea de forma inmediata (`MSG-GLO-002`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Asiento Inmutable de Evento `ENVIO A EECC` | Cada derivación confirmada persiste en `"Historial de acciones"` el movimiento `ENVIO A EECC` indicando el nombre del Gestor TDP, la fecha/hora exacta y el comentario literal `"Se cambio la cotizacion a EECC."`. | Auditoría |
| `RN-FIJ-001` | Precondición Etapa 1 (`Pre Registro` no Derivado) | Impide derivar o re-derivar un ItemPlan inexistente, ya transferido a EECC (Etapa 2 o superior), en situación `APROBADO` o en un estado de plan distinto a `Pre Registro` (`MSG-FIJ-001`). | Transición / Bloqueante |
| `RN-COT-02` | Bloqueo TDP y Habilitación EECC tras Derivación | Tras confirmar `Si, enviar!`, el sistema transfiere la custodia de Etapa 1 a Etapa 2: en Vista TDP desaparece `btnEnviarEecc` y las columnas `ENVIAR` y `ACCIÓN` muestran el texto literal `EECC` (sin control de edición), mientras el ItemPlan queda inmediatamente disponible y editable en la vista de la EECC asignada. | Transición / SoD |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-094` | Confirmación | `"Esta seguro de enviar la Cotizacion a la contrata? Recuerde que luego tendra que esperar que la contrata cargue la informacion!"` | Al pulsar `btnEnviarEecc` sobre un ItemPlan en Etapa 1 (`dlgConfirmarDerivacionEecc`). |
| `MSG-FIJ-095` | Éxito | `"Se actualizo correctamente!"` *(Estandarización TO-BE: `"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."`)* | Al confirmarse exitosamente la derivación tras pulsar `Si, enviar!` (`dlgDerivacionExitosa`). |
| `MSG-GLO-001` | Seguridad | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` | Al intentar derivar con una sesión expirada. |
| `MSG-GLO-002` | Seguridad | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` | Al intentar ejecutar la derivación desde un perfil EECC o sin privilegios TDP autorizados. |
| `MSG-FIJ-001` | Validación / Conflicto | `"El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción."` | Cuando el ItemPlan no existe, ya fue derivado previamente a EECC, se encuentra en `APROBADO` o fuera de `Pre Registro`. |
| `MSG-FIJ-097` | Error Técnico | `"Error Interno"` | Ante un fallo inesperado durante la transacción; el sistema revierte la operación manteniendo Etapa 1 intacta. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Validación de Acceso y Selección en Etapa 1 (Vista TDP)"]
        A(["🟢 Inicio: Gestor TDP localiza ItemPlan en Pre Registro y SIN EVIDENCIA"]) --> B{"¿Sesión activa y perfil TDP autorizado?"}
        B -- "No" --> C["🔴 Bloqueo de Seguridad: MSG-GLO-001 / MSG-GLO-002"]
        B -- "Sí" --> D["Accionar control Enviar a EECC (btnEnviarEecc) en columna ENVIAR EECC"]
    end

    subgraph S2 ["2. Confirmación Poka-Yoke de Traspaso de Custodia"]
        D --> E["Abrir dlgConfirmarDerivacionEecc (MSG-FIJ-094)"]
        E --> F{"¿Decisión del Gestor TDP?"}
        F -- "Cancel (btnCancelarDerivacion)" --> G["Cerrar diálogo y preservar ItemPlan en Etapa 1 bajo custodia TDP"]
        F -- "Si, enviar! (btnConfirmarEnviarEecc)" --> H["Mostrar spnDerivandoEecc y verificar Etapa 1 vigente (RN-FIJ-001)"]
    end

    subgraph S3 ["3. Conmutación de Custodia, Auditoría y Refresco Reactivo"]
        H --> I{"¿ItemPlan vigente en Etapa 1 (Pre Registro y no derivado)?"}
        I -- "No (ya derivado / APROBADO / estado inválido)" --> J["Rechazar derivación y mostrar MSG-FIJ-001 sin duplicar historial"]
        I -- "Sí" --> K["Transferir custodia Etapa 1 -> Etapa 2 (EECC) y asentar ENVIO A EECC en historial (RN-GLO-002)"]
        K --> L["Mostrar dlgDerivacionExitosa: Operación Exitosa con código ITEMPLAN (MSG-FIJ-095 TO-BE)"]
        L --> M["Gestor pulsa OK (btnOkDerivacion)"]
        M --> N["Refrescar fila in-place en Vista TDP: ENVIAR y ACCIÓN muestran EECC; ocultar btnEnviarEecc"]
        N --> O(["🔴 Fin: Expediente habilitado en Vista EECC para HU-FIJ-300"])
    end

    C --> P(["🔴 Fin: Operación Bloqueada"])
    G --> Q(["🔴 Fin: Derivación Cancelada"])
    J --> P
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Pre-Derivación (Etapa 1 en Vista TDP):** La fila del ItemPlan en `ESTADO PLAN = Pre Registro` y `SITUACIÓN. = SIN EVIDENCIA` muestra la columna `ENVIAR` vacía, el control de edición habilitado en `ACCIÓN` y el control `btnEnviarEecc` (tooltip `Enviar a EECC`) activo en la columna `ENVIAR EECC`. En filas `APROBADO`, la celda `ENVIAR EECC` aparece vacía.
* **Estado Diálogo de Confirmación (`dlgConfirmarDerivacionEecc`):** Ventana modal centrada con foco de accesibilidad atrapado mostrando el título `"Esta seguro de enviar la Cotizacion a la contrata?"`, la advertencia `"Recuerde que luego tendra que esperar que la contrata cargue la informacion!"`, y los botones `Si, enviar!` (`btnConfirmarEnviarEecc`) y `Cancel` (`btnCancelarDerivacion`).
* **Estado Procesando:** Al confirmar `Si, enviar!`, se despliega `spnDerivandoEecc` y se deshabilitan los controles del modal para evitar envíos duplicados por doble clic.
* **Estado Confirmación de Éxito (`dlgDerivacionExitosa`):** Ventana modal con título `Operación Exitosa`, mensaje estandarizado TO-BE `"Se actualizó correctamente el ItemPlan [CÓDIGO_ITEMPLAN]."` y botón único `OK` (`btnOkDerivacion`).
* **Estado Post-Derivación (Etapa 2 en Vista TDP):** Tras pulsar `OK`, la fila se actualiza reactivamente in-place (sin perder los filtros de `HU-FIJ-040` ni la paginación vigente): las columnas `ENVIAR` y `ACCIÓN` muestran el texto literal `EECC` (sin control de edición), `btnEnviarEecc` desaparece y la fila mantiene `ESTADO PLAN = Pre Registro` y `SITUACIÓN. = SIN EVIDENCIA`.
* **Estado Excepción / Bloqueo:** Ante sesión caducada (`MSG-GLO-001`), intento no autorizado (`MSG-GLO-002`), conflicto por derivación concurrente (`MSG-FIJ-001`) o error interno (`MSG-FIJ-097`), se muestra `tstNotificacionAlerta` sin corromper la vista.

---

## 7. Escenarios Operativos de Referencia

1. **Derivación Exitosa por Gestor TDP:** Un Gestor TDP (`TERRITORIO_INGENIERIA_GESTOR`) consulta en `REGISTRAR COTIZACION` el ItemPlan `26-1384871482` (`Pre Registro`, `SIN EVIDENCIA`), pulsa `Enviar a EECC`, lee la advertencia de espera de carga de la contrata, confirma `Si, enviar!`, recibe `Operación Exitosa` indicando `"Se actualizó correctamente el ItemPlan 26-1384871482."`, pulsa `OK` y verifica que `ENVIAR` y `ACCIÓN` muestran `EECC` mientras el botón en `ENVIAR EECC` desapareció. Minutos después, la EECC asignada ingresa a `/reCoti` y encuentra el expediente listo para cotizar en `HU-FIJ-300`.
2. **Arrepentimiento / Cancelación Antes de Derivar:** El Gestor TDP pulsa `Enviar a EECC` por error sobre un ItemPlan que desea cotizar directamente; al leer el diálogo de advertencia pulsa `Cancel`, el modal se cierra sin ejecutar cambios y el control de edición en `ACCIÓN` junto con `btnEnviarEecc` permanecen disponibles.
3. **Derivación Concurrente Bloqueada:** Dos Gestores TDP visualizan el mismo ItemPlan en Etapa 1; el primero confirma `Si, enviar!` exitosamente. Cuando el segundo intenta confirmar segundos después, el sistema detecta que el expediente ya pasó a Etapa 2 bajo custodia EECC, rechaza la segunda solicitud informando `MSG-FIJ-001` y evita duplicar el asiento `ENVIO A EECC` en el historial.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-301 @cotizacion @derivacion_eecc
Característica: Derivación Manual de Custodia a EECC con Confirmación Estandarizada (Solo TDP)
  Como Gestor de Integratel (TDP) autorizado en REGISTRAR COTIZACION
  Quiero derivar un ItemPlan en Etapa 1 a la Empresa Colaboradora asignada mediante doble confirmación
  Para delegar formalmente la formulación presupuestal bloqueando la edición TDP y registrando auditoría inmutable

  @smoke @happy_path
  Escenario: Derivación exitosa de ItemPlan a la EECC con confirmación estandarizada TO-BE
    Dado que un Gestor TDP con scope "fija:registro_cotizacion_red:write" y "custom:tipo_actor" igual a "TDP" visualiza el ItemPlan "26-1384871482" en Etapa 1 ("Pre Registro" y "SIN EVIDENCIA")
    Cuando acciona "btnEnviarEecc" ("Enviar a EECC")
    Entonces se abre "dlgConfirmarDerivacionEecc" con el título "Esta seguro de enviar la Cotizacion a la contrata?" y subtítulo "Recuerde que luego tendra que esperar que la contrata cargue la informacion!"
    Cuando pulsa "btnConfirmarEnviarEecc" ("Si, enviar!")
    Entonces se muestra "dlgDerivacionExitosa" ("Operación Exitosa") con el mensaje "Se actualizó correctamente el ItemPlan 26-1384871482."
    Y al pulsar "btnOkDerivacion" ("OK") las columnas "ENVIAR" y "ACCIÓN" muestran texto literal "EECC", desaparece "btnEnviarEecc" y se conservan los filtros activos
    Y el ItemPlan queda visible y editable en la vista EECC registrando "ENVIO A EECC" con comentario "Se cambio la cotizacion a EECC." en "Historial de acciones".

  @negative @validation
  Escenario: Rechazo de derivación duplicada sobre un ItemPlan ya transferido a EECC
    Dado que el ItemPlan "26-1384871482" ya se encuentra en Etapa 2 bajo custodia EECC
    Cuando un Gestor TDP intenta invocar nuevamente la derivación a EECC
    Entonces el sistema rechaza la solicitud informando "MSG-FIJ-001"
    Y preserva la custodia vigente en Etapa 2 sin duplicar registros en "Historial de acciones".

  @negative @validation
  Escenario: Ausencia de derivación en filas en situación APROBADO o fuera de Pre Registro
    Dado que un Gestor TDP visualiza un ItemPlan en situación "APROBADO" dentro de la grilla
    Entonces la celda de la columna "ENVIAR EECC" permanece vacía sin renderizar "btnEnviarEecc"
    Y si se intenta invocar la derivación directamente sobre dicho ItemPlan el sistema rechaza la operación con "MSG-FIJ-001".

  @negative @business_rule
  Escenario: Bloqueo de derivación a EECC ante intento de invocación por usuario EECC
    Dado que un usuario EECC ("TERRITORIO_INGENIERIA_CONTRATAS") con "custom:tipo_actor" igual a "EECC" accede al módulo o intenta invocar la derivación a EECC
    Entonces el control "btnEnviarEecc" no se renderiza en su interfaz
    Y cualquier invocación directa al servicio es rechazada retornando "MSG-GLO-002".

  @alternative @cancel
  Escenario: Cancelación del diálogo de derivación preservando la Etapa 1 para TDP
    Dado que el Gestor TDP abrió "dlgConfirmarDerivacionEecc" sobre el ItemPlan "26-1384871482"
    Cuando pulsa "btnCancelarDerivacion" ("Cancel")
    Entonces el diálogo se cierra sin transferir la custodia ni registrar eventos en el historial
    Y el ItemPlan permanece en Etapa 1 con el control de edición en "ACCIÓN" y el botón "btnEnviarEecc" activos.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Vista TDP — Control `ENVIAR EECC` Habilitado en Etapa 1 (`SIN EVIDENCIA`) y Vacío en `APROBADO`
![Vista TDP - Botón ENVIAR EECC en Etapa 1](assets/Vista%20TDP%20-%20Enviar%20EECC.png)

### 9.2 Vista TDP — Estado Post-Derivación (`ENVIAR` y `ACCIÓN` con Etiqueta Literal `EECC`)
![Vista TDP - Estado Post-Derivación EECC](assets/Vista%20TDP%20-%20Enviado%20a%20la%20EECC.png)

* **Hallazgos Corroborados en las 2 Capturas Reales:**
  * En la captura `Vista TDP - Enviar EECC.png` se confirma que el control en la columna `ENVIAR EECC` se muestra exclusivamente en filas en `ESTADO PLAN = Pre Registro` con `SITUACIÓN. = SIN EVIDENCIA` aún no derivadas (ej. proyectos `ORDINARIO - OPEX`, `OPEX DESPLIEGUE`, `EMERGENCIA ROBO - OPEX`), permaneciendo completamente vacío en las filas con `SITUACIÓN. = APROBADO` (ej. registros con `TOTAL = 3,250.00`).
  * En la captura `Vista TDP - Enviado a la EECC.png` se confirma que, tras derivar el ItemPlan a la Empresa Colaboradora (ej. `20-4311100023`, `20-4320200009` a `20-4320200016` asignados a `COBRA` en `ESTADO PLAN = Pre Registro`), las columnas `ENVIAR` y `ACCIÓN` en Vista TDP exhiben el texto literal **`EECC`** sin control interactivo de edición.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y perfilamiento RBAC), `HU-FIJ-040` (Consulta de Vista Dual con 4 Filtros y Grilla de 16 Columnas en `REGISTRAR COTIZACION`).
* **Historias Relacionadas del Ciclo `/reCoti`:** `HU-FIJ-300` (Registro de Cotización Obligatoria por Partidas y Carga Dropzone), `HU-FIJ-302` (Envío Formal a *Validar Cotización Red* y Propagación de Autoría EECC), `HU-FIJ-303` (Auditoría Cronológica en Modal `"Historial de acciones"`).
* **Flujo Origen y Subflujo Atómico:** [cotizacion-registro_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md) y [subflujo_03_derivacion_custodia_contrata.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Exclusividad TDP (14 perfiles autorizados) y exclusión mandatoria de EECC (`RN-GLO-001`, `RN-COT-02`) documentadas en Sección 3.
- [x] Flujo modal completo (`btnEnviarEecc` → `dlgConfirmarDerivacionEecc` → `dlgDerivacionExitosa` TO-BE con código `ITEMPLAN`) especificado con nomenclatura Java/.NET y sin detalles estéticos ni de color.
- [x] Redacción 100% en vocabulario funcional y de negocio, libre de detalles de persistencia, implementación o código fuente.
- [x] Cero rutas absolutas; las 2 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-301` basada en `HU-FIJ-301-input.md`, flujo `FL-FIJ-RT-RECOTI` y las 2 evidencias corroboradas (`Vista TDP - Enviar EECC.png`, `Vista TDP - Enviado a la EECC.png`). |
