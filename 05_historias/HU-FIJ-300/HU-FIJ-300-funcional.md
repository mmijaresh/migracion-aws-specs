---
id: "HU-FIJ-300"
title: "Especificación Funcional: Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización"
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
  - "RN-COT-01"
  - "RN-COT-03"
  - "RN-COT-04"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-300 — Especificación Funcional: Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `REGISTRAR COTIZACION` (`/reCoti`)  
> **Flujo Origen:** [`FL-FIJ-RT-RECOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-300.md](HU-FIJ-300.md) | [HU-FIJ-300-tecnica.md](HU-FIJ-300-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Empresa Colaboradora (EECC — perfil `TERRITORIO_INGENIERIA_CONTRATAS`, tras la derivación en Etapa 2) o Gestor de Integratel (TDP — 14 perfiles autorizados, únicamente antes de derivar en Etapa 1),
* **Quiero:** Abrir desde la acción de edición de la columna `ACCIÓN` el modal titulado `Itemplan [CÓDIGO_ITEMPLAN]`, visualizar los importes `MONTO MO` y `MONTO MAT` jalados automáticamente en modo bloqueado desde las partidas registradas previamente en el ItemPlan (**regla obligatoria TO-BE** que elimina la digitación manual directa), adjuntar el archivo de evidencia mediante la zona Dropzone (con previsualización de tamaño y nombre, control de remoción antes de guardar, sin caracteres especiales y hasta `40 MB`) y pulsar `Guardar` para actualizar `MONTO MO`, `MONTO MAT` y `TOTAL`, cambiar `SITUACIÓN.` a `CON EVIDENCIA`, habilitar el control de envío en la columna `ENVIAR` y registrar obligatoriamente el evento **`COTIZADO`** en `"Historial de acciones"`,
* **Para:** Garantizar que el 100% de las cotizaciones de Red Fija se sustenten en partidas valorizadas y evidencia documental íntegra, cerrando además la brecha AS-IS de ausencia de trazabilidad histórica al guardar la cotización.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

En el funcionamiento actual (AS-IS) del módulo `REGISTRAR COTIZACION` (`/reCoti`), la mayoría de subproyectos de Planta Externa permiten digitar manualmente `MONTO MO` y `MONTO MAT` dentro del modal (por ejemplo `123` y `321`), mientras que únicamente los subproyectos adecuados por partidas muestran ambos campos bloqueados en `0.00` hasta registrar las partidas dentro del ItemPlan (ej. `26-6127361412`). Adicionalmente, en AS-IS al pulsar `Guardar` en Etapa 3 no se asienta ningún movimiento en `"Historial de acciones"`, y una vez que el ItemPlan se cotiza y se envía formalmente (`ENVIAR`), el registro desaparece de la bandeja `/reCoti`, por lo que su historial de movimientos solo puede visualizarse posteriormente desde *Consulta Cotización Red* (`/bandejaCotizacionRed`, `HU-FIJ-299`).

En el modelo objetivo (**TO-BE**), se establecen dos transformaciones funcionales obligatorias:

1. **Cotización 100% Obligatoria por Partidas (`RN-COT-03`):** Todos los subproyectos cotizan exclusivamente mediante partidas registradas previamente en el ItemPlan. El modal `Itemplan [CÓDIGO_ITEMPLAN]` muestra `MONTO MO` y `MONTO MAT` en modo solo lectura / bloqueado, jalando automáticamente los importes consolidados e impidiendo cualquier digitación manual directa.
2. **Registro Obligatorio del Evento `COTIZADO` (`RN-GLO-002`):** Al pulsar `Guardar` y transicionar `SITUACIÓN.` a `CON EVIDENCIA`, el sistema asienta obligatoriamente el evento **`COTIZADO`** en `"Historial de acciones"` (consultable en `/reCoti` mientras permanece en Etapa 3 y de forma permanente en *Consulta Cotización Red* tras su envío).

* **Paso Previo en la Operación:** La EECC (en Etapa 2 tras derivación desde `HU-FIJ-301`, o tras devolución desde *Validar Cotización Red*) — o el Gestor TDP en Etapa 1 antes de derivar — registra las partidas valorizadas dentro del ItemPlan y acciona el control de edición (`btnEditarCotizacion`) en la columna `ACCIÓN` de la grilla `REGISTRAR COTIZACION` (`HU-FIJ-040`).
* **Paso Posterior en la Operación:** Al guardar exitosamente, la fila permanece visible en `/reCoti` (Etapa 3) reflejando `MONTO MO`, `MONTO MAT` y `TOTAL` formateados a 2 decimales (ej. `123.00`, `321.00`, `444.00`), conmuta `SITUACIÓN.` a `CON EVIDENCIA` (con acceso al archivo adjunto), mantiene habilitada la acción de edición en `ACCIÓN` (permitiendo actualizar antes del despacho) y habilita el control de envío en la columna `ENVIAR` para el despacho formal hacia validación (`HU-FIJ-302`). Tras ejecutarse el envío en `HU-FIJ-302`, el registro sale de `/reCoti` y su bitácora se consulta en *Consulta Cotización Red* (`HU-FIJ-299`).
* **Dentro del Alcance:**
  * Apertura del modal `mdlRegistrarCotizacion` (`Itemplan [CÓDIGO_ITEMPLAN]`) respetando la custodia activa por rol y etapa.
  * Lectura automática en modo bloqueado de `MONTO MO` y `MONTO MAT` calculados desde las partidas vigentes del ItemPlan (`0.00` si no existen partidas registradas).
  * Zona Dropzone de carga de evidencia con previsualización de tamaño y nombre, control de remoción/reemplazo antes de guardar, validación de nombre sanitizado (`^[a-zA-Z0-9._-]+$`) y tamaño máximo `40 MB`.
  * Guardado transaccional con actualización de `MONTO MO`, `MONTO MAT`, `TOTAL` (2 decimales), cambio de `SITUACIÓN.` a `CON EVIDENCIA`, habilitación del control en `ENVIAR` y asiento obligatorio del evento `COTIZADO` en `"Historial de acciones"`.
* **Fuera del Alcance:**
  * La consulta general y exportación de la grilla de 16 columnas (`HU-FIJ-040`).
  * La derivación de custodia a EECC desde `ENVIAR EECC` (`HU-FIJ-301`).
  * El envío formal hacia *Validar Cotización Red* desde la columna `ENVIAR` (`HU-FIJ-302`).
  * La consulta del modal `"Historial de acciones"` en `/reCoti` (`HU-FIJ-303`) y el seguimiento histórico posterior al envío en *Consulta Cotización Red* (`HU-FIJ-299`).

### 2.2 Matriz de Controles del Modal y Pantalla (`mdlRegistrarCotizacion`)

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación (TO-BE) |
| :--- | :--- | :---: | :--- | :--- |
| `mdlRegistrarCotizacion` | Ventana Modal | Sí | Se abre al accionar `btnEditarCotizacion` en la columna `ACCIÓN`. | Muestra el encabezado literal `Itemplan [CÓDIGO_ITEMPLAN]` (ej. `Itemplan 26-1111313275`, sin dos puntos `:`) y el control de cierre `btnCerrarModal` (`X`). |
| `lblEncabezadoItemplan` | Etiqueta de Cabecera | Sí | Identifica la obra en edición (`Itemplan [CÓDIGO_ITEMPLAN]`). | Solo lectura; asegura que el operador verifique el código de obra antes de adjuntar evidencia. |
| `frmRegistrarCotizacion` | Formulario Reactivo | Sí | Agrupa los importes provenientes de partidas, el componente Dropzone y la acción `Guardar` (`onSubmit`). | Impide confirmar si los montos calculados suman `0.00` (`MSG-FIJ-096`) o si falta evidencia válida. |
| `txtMontoMo` | Campo Numérico Bloqueado | Sí | Muestra el importe `MONTO MO`. | **TO-BE obligatorio por partidas (`RN-COT-03`):** siempre bloqueado/solo lectura; inicia en `0.00` si no existen partidas cargadas y jala automáticamente el total MO valorizado en el ItemPlan. |
| `txtMontoMat` | Campo Numérico Bloqueado | Sí | Muestra el importe `MONTO MAT`. | **TO-BE obligatorio por partidas (`RN-COT-03`):** siempre bloqueado/solo lectura; inicia en `0.00` y jala automáticamente el total MAT valorizado en el ItemPlan. |
| `fupEvidenciaDropzone` | Zona Dropzone de Carga | Sí | Carga de archivo de evidencia (`onFileDrop` / `onFileSelect`). | Despliega tarjeta de previsualización con tamaño (ej. `3.6 MB`) y nombre truncado (ej. `Expediente d...`). Nota literal As-Is bajo la zona: `* Por favor, asegurese de que el nombre del archivo no contenga caracteres especiales..` *(en To-Be normalizar a `* Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales.`)*. Leyenda fija al pie de la vista: `Tamaño Máximo por un archivo 40 MB`. Valida patrón `^[a-zA-Z0-9._-]+$` (`MSG-FIJ-087`) y peso `<= 40 MB` (`MSG-FIJ-088`). |
| `btnRemoverArchivoDropzone` | Botón de Remoción en Dropzone | No | Control `X` sobre la tarjeta de previsualización (`onClick`). | Retira el archivo seleccionado en memoria permitiendo adjuntar otro archivo antes de pulsar `Guardar`. |
| `btnGuardarCotizacion` | Botón de Guardado | Sí | Acción principal rotulada `Guardar` (`onClick`). | Activa `spnGuardandoCotizacion`, bloquea envíos duplicados, persiste montos/evidencia, actualiza `MONTO MO`, `MONTO MAT` y `TOTAL` a 2 decimales, cambia `SITUACIÓN.` a `CON EVIDENCIA`, registra el evento `COTIZADO` en historial, cierra el modal y habilita el botón en la columna `ENVIAR` manteniendo la fila en Etapa 3. |
| `btnCerrarModal` | Botón de Cierre | Sí | Control `X` en la cabecera del modal (`onClick`). | Cierra `mdlRegistrarCotizacion` descartando cualquier archivo no guardado sin alterar `SITUACIÓN.`. |
| `spnGuardandoCotizacion` / `tstNotificacionAlerta` | Indicador de Carga y Notificación | No | Feedback durante el guardado y alertas de validación o error. | Muestra progreso de carga y despliega los mensajes oficiales `MSG-GLO-001`, `MSG-GLO-002`, `MSG-FIJ-087`, `MSG-FIJ-088`, `MSG-FIJ-096` o `MSG-FIJ-097`. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Vista Dual `/reCoti` — Permiso `114`)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `REGISTRAR COTIZACION` (Permiso `114` — *Registro de Cotizacion RED*, Padre `230`), los **15 perfiles autorizados** (1 perfil EECC + 14 perfiles TDP) se rigen por la titularidad de custodia según la etapa de la obra:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Tipo de Actor | Scope JWT Target | Responsabilidad y Atribuciones en `HU-FIJ-300` |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC (Principal Etapas 2 y 3)** | `fija:eecc_registro_cotizacion_red:write` | **Actor Principal tras Derivación:** Abre `mdlRegistrarCotizacion` únicamente sobre ItemPlans derivados a su propia contrata (`Etapa 2` y `Etapa 3`), visualiza montos bloqueados desde partidas, carga evidencia en Dropzone y ejecuta `Guardar` para pasar a `CON EVIDENCIA` y habilitar `ENVIAR`. |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:registro_cotizacion_red:write` | Puede registrar cotización directamente solo sobre ItemPlans en **Etapa 1** (aún no derivados a EECC). Tras derivar, pierde la acción de edición y solo visualiza la evidencia cargada. |
| `144` | **`TERRITORIO_INGENIERIA_PIN_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Cotización directa en Etapa 1 (antes de derivar a EECC) y supervisión de montos/evidencias en Etapa 3. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Cotización directa en Etapa 1 y verificación de evidencia cargada tras guardado de la EECC. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Soporte operativo en Etapa 1 y revisión de evidencias en Etapa 3. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión de cartera en `Pre Registro` y control de montos valorizados por partidas. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión de obras PEX en Etapa 1 y monitoreo de carga de evidencias por contrata. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Revisión de importes calculados y respaldo documental adjunto. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:registro_cotizacion_red:write` | Registro en Etapa 1 para obras PEX/HFC y seguimiento de evidencias. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Registro en Etapa 1 en jurisdicción O&M Nororiente y revisión de evidencia. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:registro_cotizacion_red:write` | Supervisión O&M sobre cotizaciones en `Pre Registro`. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:registro_cotizacion_red:write` | Registro directo en Etapa 1 en obras de planificación y transporte. |
| `113` | **`MAYORISTA_GESTOR`** | Negocio Mayorista y SISEGO | Gestor TDP | `fija:registro_cotizacion_red:write` | Gestión de cotizaciones de red en Etapa 1 para proyectos mayoristas. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:registro_cotizacion_red:write` | Soporte transversal de flujo en Etapa 1 y revisión de registros en Etapa 3. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría integral de trazabilidad del evento `COTIZADO` y soporte técnico. |

### 3.2 Matriz de Segregación de Funciones (SoD) y Custodia por Etapa

* **Custodia Exclusiva Mutuamente Excluyente (`RN-GLO-001`):**
  * **Etapa 1 (ItemPlan no derivado):** El Gestor TDP ostenta la custodia activa y dispone del control de edición en `ACCIÓN`. La EECC no visualiza el ItemPlan en su bandeja.
  * **Etapa 2 y Etapa 3 (ItemPlan derivado a EECC):** La custodia pertenece exclusivamente a la EECC asignada al ItemPlan (`TERRITORIO_INGENIERIA_CONTRATAS`). El Gestor TDP deja de visualizar el control de edición en `ACCIÓN` (mostrando texto literal `EECC`) y queda bloqueado para modificar montos o sobrescribir la evidencia cargada por la contrata.
* **Aislamiento entre Contratistas (ABAC):** Ninguna EECC puede abrir el modal ni guardar evidencias sobre un ItemPlan asignado a otra Empresa Colaboradora.
* **Segregación de Validación:** Guardar la cotización en `HU-FIJ-300` solo cambia el estado a `CON EVIDENCIA` dentro de `/reCoti`; no ejecuta envío automático ni aprobación. La aprobación, devolución o rechazo corresponde exclusivamente al Gestor TDP en *Validar Cotización Red* (`/valCoti`) tras el despacho formal (`HU-FIJ-302`).

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición Lógica y Comportamiento Funcional | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC y Custodia Activa | Solo puede abrir el modal y ejecutar `Guardar` quien posea sesión autenticada, permiso `114` vigente y custodia activa del ItemPlan (TDP únicamente en Etapa 1; EECC asignada únicamente en Etapas 2 y 3). | Seguridad / Bloqueante |
| `RN-GLO-002` | Registro Obligatorio del Evento `COTIZADO` y Trazabilidad Post-Envío (TO-BE) | Al pulsar `Guardar` y pasar a `CON EVIDENCIA`, el sistema registra obligatoriamente el evento **`COTIZADO`** en `"Historial de acciones"` con fecha, usuario y comentario. Este movimiento es visible en `/reCoti` mientras el registro permanece en Etapa 3 y de forma permanente en *Consulta Cotización Red* (`HU-FIJ-299`) una vez enviado y retirado de `/reCoti`. | Auditoría / TO-BE |
| `RN-FIJ-001` | Transición `SIN EVIDENCIA` → `CON EVIDENCIA` | Solo aplica a obras en `ESTADO PLAN = Pre Registro`. Al guardar exitosamente conmuta `SITUACIÓN.` a `CON EVIDENCIA` (habilitando acceso al documento para ambos roles), actualiza `MONTO MO`, `MONTO MAT` y `TOTAL` a 2 decimales y habilita el botón en la columna `ENVIAR` sin transferir aún a *Validar Cotización Red*. | Transición |
| `RN-COT-01` | Inicialización Bloqueada en `0.00` | Antes de cargar partidas en el ItemPlan, `MONTO MO` y `MONTO MAT` aparecen bloqueados en `0.00`, impidiendo confirmar una cotización sin valorización (`MSG-FIJ-096`). | Integridad |
| `RN-COT-03` | Cotización 100% Obligatoria por Partidas (TO-BE) | Se elimina definitivamente la digitación manual de `MONTO MO` y `MONTO MAT` para todos los subproyectos; los importes provienen exclusivamente de las partidas vigentes registradas dentro del ItemPlan y se exhiben en campos bloqueados. | Negocio / TO-BE |
| `RN-COT-04` | Sanitización de Nombre y Tope `40 MB` en Dropzone | El archivo adjunto cargado en `fupEvidenciaDropzone` debe cumplir el patrón `^[a-zA-Z0-9._-]+$` (sin espacios, tildes, eñes ni símbolos especiales, `MSG-FIJ-087`) y no superar `40 MB` (`MSG-FIJ-088`). | Validación / Bloqueante |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-GLO-001` | Seguridad | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` | Sesión expirada al abrir el modal o accionar `Guardar`. |
| `MSG-GLO-002` | Seguridad | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` | Perfil sin permiso `114`, intento sobre otra EECC o pérdida de custodia por etapa. |
| `MSG-FIJ-087` | Validación | `"Por favor, asegúrese que el nombre del archivo no contenga caracteres especiales."` | Archivo seleccionado/arrastrado en Dropzone cuyo nombre incumple `^[a-zA-Z0-9._-]+$`. |
| `MSG-FIJ-088` | Validación | `"El archivo supera el tamaño máximo permitido de 40 MB."` | Archivo seleccionado/arrastrado cuyo peso excede `40 MB`. |
| `MSG-FIJ-096` | Validación | `"La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada."` | Intento de guardado con montos en `0.00` (sin partidas registradas en el ItemPlan) o sin archivo adjunto válido. |
| `MSG-FIJ-097` | Error Técnico | `"Error Interno"` | Fallo transaccional durante la carga del archivo o persistencia de la cotización; revierte sin alterar el estado previo. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura de Modal y Validación de Custodia"]
        A(["🟢 Inicio: Operador acciona edición en columna ACCIÓN"]) --> B{"¿Sesión activa, permiso 114 y custodia vigente?"}
        B -- "No" --> C["🔴 Bloqueo de Seguridad: MSG-GLO-001 / MSG-GLO-002"]
        B -- "Sí" --> D["Abrir mdlRegistrarCotizacion: Itemplan [CÓDIGO]"]
        D --> E["Consultar partidas vigentes del ItemPlan y cargar MONTO MO / MONTO MAT bloqueados (RN-COT-03)"]
    end

    subgraph S2 ["2. Verificación de Montos por Partidas y Carga Dropzone"]
        E --> F{"¿Existen partidas registradas (TOTAL > 0.00)?"}
        F -- "No (0.00)" --> G["Mostrar 0.00 bloqueado e impedir guardado (MSG-FIJ-096)"]
        F -- "Sí" --> H["Operador arrastra o selecciona archivo en fupEvidenciaDropzone"]
        H --> I{"¿Nombre cumple ^[a-zA-Z0-9._-]+$?"}
        I -- "No" --> J["Rechazar archivo y mostrar MSG-FIJ-087"]
        I -- "Sí" --> K{"¿Tamaño <= 40 MB?"}
        K -- "No" --> L["Rechazar archivo y mostrar MSG-FIJ-088"]
        K -- "Sí" --> M["Mostrar tarjeta de previsualización (tamaño, nombre y control X de remoción)"]
    end

    subgraph S3 ["3. Decisión, Guardado Transaccional y Evento COTIZADO"]
        M --> N{"¿Acción del operador?"}
        N -- "Remueve archivo (X)" --> H
        N -- "Cierra modal sin guardar (X)" --> O(["🔴 Fin: Modal cerrado sin cambios (mantiene SIN EVIDENCIA)"])
        N -- "Pulsa Guardar" --> P["Recalcular MO/MAT en servidor, custodiar archivo y cambiar SITUACIÓN a CON EVIDENCIA"]
        P --> Q["Registrar obligatoriamente evento COTIZADO en Historial de acciones (RN-GLO-002)"]
        Q --> R["Refrescar fila Etapa 3: MONTO MO, MONTO MAT, TOTAL (2 decimales), CON EVIDENCIA y habilitar botón ENVIAR"]
        R --> S(["🔴 Fin: Listo para envío formal en HU-FIJ-302"])
    end

    C --> T(["🔴 Fin: Operación Denegada"])
    J --> H
    L --> H
    G --> O
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Apertura del Modal (`mdlRegistrarCotizacion`):** Presenta el encabezado `Itemplan [CÓDIGO_ITEMPLAN]` junto al control de cierre `X`, una fila superior con los campos `MONTO MO` y `MONTO MAT` en estado bloqueado (solo lectura), el área central Dropzone para arrastrar o seleccionar el archivo de evidencia, la nota normalizada `* Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales.`, la leyenda al pie `Tamaño Máximo por un archivo 40 MB` y el botón de guardado `Guardar`.
* **Estado Sin Partidas Registradas:** `txtMontoMo` y `txtMontoMat` permanecen bloqueados mostrando `0.00` con aviso preventivo indicando que deben registrarse previamente las partidas del ItemPlan antes de guardar la cotización (`RN-COT-03`, `MSG-FIJ-096`).
* **Estado Archivo Cargado en Dropzone:** Exhibe la tarjeta de previsualización con el tamaño del archivo (ej. `3.6 MB`), su nombre (ej. `Expediente d...`) y el botón `X` (`btnRemoverArchivoDropzone`) para descartarlo y seleccionar otro antes de confirmar.
* **Estado Validación Fallida en Dropzone:** Al detectar caracteres especiales (`MSG-FIJ-087`) o tamaño mayor a `40 MB` (`MSG-FIJ-088`), descarta el archivo de inmediato y despliega la alerta `tstNotificacionAlerta` sin habilitar el guardado.
* **Estado Guardando (`spnGuardandoCotizacion`):** Deshabilita el botón `Guardar` y los controles de cierre mientras se transmite la evidencia y se registra la transacción, previniendo doble envío.
* **Estado Post-Guardado en Grilla (Etapa 3):** El modal se cierra automáticamente y la fila del ItemPlan permanece en `REGISTRAR COTIZACION` exhibiendo `MONTO MO`, `MONTO MAT` y `TOTAL` con 2 decimales (ej. `123.00`, `321.00`, `444.00`), `SITUACIÓN. = CON EVIDENCIA`, la acción de edición aún activa en `ACCIÓN` y el botón de envío habilitado en la columna `ENVIAR`.

---

## 7. Escenarios Operativos de Referencia

1. **Cotización Estándar por Partidas de EECC (Etapa 2 → Etapa 3):** La EECC `TECHTRONIC` registra las partidas de Mano de Obra y Materiales dentro del ItemPlan `26-6127361412`, abre `mdlRegistrarCotizacion` desde la columna `ACCIÓN`, verifica el encabezado `Itemplan 26-6127361412` y los importes jalados en modo bloqueado, arrastra `cotizacion_26_6127361412.pdf` (`3.6 MB`) en Dropzone y pulsa `Guardar`. La fila actualiza `MONTO MO`, `MONTO MAT` y `TOTAL` a 2 decimales, pasa a `CON EVIDENCIA`, habilita el control de la columna `ENVIAR` y asienta el evento `COTIZADO` en `"Historial de acciones"`.
2. **Reemplazo de Evidencia Antes de Guardar:** Durante la carga, la EECC advierte que adjuntó un borrador preliminar, acciona el control `X` (`btnRemoverArchivoDropzone`) sobre la tarjeta de previsualización, carga el archivo definitivo sanitizado y confirma con `Guardar`.
3. **Intento de Cotización sin Partidas Previas:** Una EECC abre el modal de un ItemPlan recién derivado sin partidas cargadas; ambos campos `MONTO MO` y `MONTO MAT` aparecen bloqueados en `0.00` sin permitir digitación manual, bloqueando el guardado (`MSG-FIJ-096`) hasta que registre las partidas correspondientes.
4. **Revisión de Trazabilidad del Evento `COTIZADO`:** Mientras la fila continúa en Etapa 3 en `/reCoti`, tanto la EECC como el Gestor TDP consultan `"Historial de acciones"` y confirman el asiento `COTIZADO`. Una vez ejecutado el envío formal en `HU-FIJ-302`, el ItemPlan sale de `/reCoti` y dicho evento permanece auditable en *Consulta Cotización Red* (`HU-FIJ-299`).

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-300 @cotizacion @registrar_cotizacion
Característica: Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO
  Como Empresa Colaboradora (EECC) en Etapa 2 o Gestor de Integratel (TDP) en Etapa 1
  Quiero registrar la cotización leyendo montos bloqueados desde partidas, adjuntar evidencia válida en Dropzone y guardar
  Para respaldar económicamente el ItemPlan, habilitar su envío a validación y dejar trazabilidad del evento COTIZADO

  @smoke @happy_path
  Escenario: Registro de cotización por partidas (TO-BE), carga Dropzone válida y asiento de evento COTIZADO
    Dado que la EECC registró las partidas en el ItemPlan "26-6127361412" (Etapa 2) y abre "mdlRegistrarCotizacion"
    Entonces "lblEncabezadoItemplan" muestra "Itemplan 26-6127361412" y "txtMontoMo" y "txtMontoMat" exhiben los montos calculados en modo bloqueado (sin digitación manual)
    Cuando carga en "fupEvidenciaDropzone" un archivo "cotizacion_26_6127361412.pdf" de 3.6 MB (con previsualización y opción "btnRemoverArchivoDropzone") y pulsa "btnGuardarCotizacion" ("Guardar")
    Entonces la fila permanece en Etapa 3 actualizando "MONTO MO", "MONTO MAT" y "TOTAL" a 2 decimales, cambia "SITUACIÓN." a "CON EVIDENCIA" y habilita el botón en la columna "ENVIAR"
    Y el sistema registra obligatoriamente el evento "COTIZADO" en la bitácora (visible en "/reCoti" mientras no se envíe, y en "Consulta Cotización Red" una vez enviado y retirado de "/reCoti").

  @negative @validation
  Escenario: Bloqueo en Dropzone por caracteres especiales en nombre o tamaño superior a 40 MB
    Dado que la EECC tiene abierto "mdlRegistrarCotizacion"
    Cuando intenta subir el archivo "cotización_ñ_#.pdf" en "fupEvidenciaDropzone"
    Entonces el sistema rechaza la carga y muestra "MSG-FIJ-087"
    Cuando intenta subir un archivo "evidencia_grande.zip" de 45 MB
    Entonces el sistema rechaza la carga y muestra "MSG-FIJ-088".

  @negative @business_rule
  Escenario: Prohibición de digitación manual de montos y bloqueo si el ItemPlan no tiene partidas cargadas
    Dado que un ItemPlan aún no cuenta con partidas registradas
    Cuando la EECC abre "mdlRegistrarCotizacion"
    Entonces "txtMontoMo" y "txtMontoMat" permanecen bloqueados en "0.00" sin permitir escritura manual
    Y al intentar guardar el sistema bloquea la operación con "MSG-FIJ-096" exigiendo montos válidos provenientes de partidas.

  @negative @security
  Escenario: Bloqueo de guardado por pérdida de custodia tras derivación o intento de otra EECC
    Dado que el ItemPlan "26-1111313275" fue derivado a la contrata "TECHTRONIC" (Etapa 2)
    Cuando un Gestor TDP o un usuario de otra contrata intenta guardar la cotización sobre dicho ItemPlan
    Entonces el sistema deniega la operación y despliega "MSG-GLO-002".

  @alternative @cancel
  Escenario: Remoción de archivo en Dropzone y cierre del modal sin guardar preservando estado SIN EVIDENCIA
    Dado que la EECC abrió "mdlRegistrarCotizacion" y seleccionó un archivo temporal en Dropzone
    Cuando acciona "btnRemoverArchivoDropzone" ("X") para retirar el archivo o pulsa "btnCerrarModal" ("X") sin pulsar "Guardar"
    Entonces el archivo se descarta y el modal se cierra sin subir evidencias ni modificar "SITUACIÓN." ("SIN EVIDENCIA").
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal de Registro de Cotización (`Itemplan 26-1111313275`)
![Modal de Registro de Cotización - REGISTRAR COTIZACION](assets/Modal%20Cotizaci%C3%B3n.png)

### 9.2 Estado Post-Guardado en Etapa 3 (Habilitación en `ENVIAR`, Montos a 2 Decimales y Leyenda `40 MB`)
![Resultado Post-Guardado en Etapa 3 - Botón Enviar Cotización](assets/Boton%20enviar%20cotizaci%C3%B3n.png)

* **Hallazgos Corroborados en las 2 Capturas:**
  * Encabezado literal del modal `Itemplan 26-1111313275` (sin dos puntos `:`) con control de cierre `X`, campos `MONTO MO` y `MONTO MAT` (digitables en AS-IS; bloqueados y alimentados obligatoriamente desde partidas en TO-BE).
  * Zona Dropzone mostrando la tarjeta de previsualización del archivo cargado (`3.6 MB`, `Expediente d...`) con control `X` para remoción previa al guardado, nota literal As-Is `* Por favor, asegurese de que el nombre del archivo no contenga caracteres especiales..` (normalizada ortográficamente en TO-BE) y botón de acción `Guardar`.
  * Resultado tras pulsar `Guardar`: fila `26-1111313275` en Etapa 3 con control de envío habilitado en `ENVIAR`, control de edición aún disponible en `ACCIÓN`, valores formateados a 2 decimales (`MONTO MO = 123.00`, `MONTO MAT = 321.00`, `TOTAL = 444.00`), contador `Mostrando 1 de 1 de un total de 1 registros` y leyenda fija al pie `Tamaño Máximo por un archivo 40 MB`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y perfilamiento RBAC/ABAC) y `HU-FIJ-040` (Consulta de Vista Dual y Grilla de 16 Columnas en `REGISTRAR COTIZACION`).
* **Historias Relacionadas del Ciclo `/reCoti`:** `HU-FIJ-301` (Derivación Manual de Custodia a EECC), `HU-FIJ-302` (Envío Formal a *Validar Cotización Red* y Propagación Exacta de Autoría EECC), `HU-FIJ-303` (Auditoría Cronológica en Modal `Historial de acciones`), `HU-FIJ-299` (*Consulta Cotización Red* — trazabilidad posterior al envío).
* **Flujo Origen y Subflujo Relacionado:** [cotizacion-registro_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md) y [subflujo_02_imputacion_costos_carga_evidencias.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Regla obligatoria TO-BE de cotización 100% por partidas (`RN-COT-03`) y asiento obligatorio del evento `COTIZADO` (`RN-GLO-002`) especificados con precisión.
- [x] Matriz de 15 perfiles autorizados (1 EECC + 14 TDP) y reglas de segregación/custodia por etapas documentadas en la Sección 3.
- [x] Redacción estrictamente en vocabulario funcional y de negocio, preservando la frontera con el diseño de persistencia o implementación y omitiendo detalles estéticos de interfaz.
- [x] Cero rutas absolutas; las 2 evidencias visuales están copiadas en `assets/` y enlazadas de forma 100% relativa.

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Modo Limpio) de la especificación funcional `HU-FIJ-300` basada en `HU-FIJ-300-input.md`, flujo `FL-FIJ-RT-RECOTI` y las 2 evidencias corroboradas (`Modal Cotización.png`, `Boton enviar cotización.png`). |
