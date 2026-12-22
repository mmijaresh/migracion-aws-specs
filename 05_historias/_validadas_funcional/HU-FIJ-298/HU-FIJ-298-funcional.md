---
id: "HU-FIJ-298"
title: "Especificación Funcional: Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-037"
  - "HU-FIJ-297"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-018"
  - "RN-FIJ-026"
status: "Validado_Funcional"
priority: "Critical"
last_updated: "2026-12-22"
---

# HU-FIJ-298 — Especificación Funcional: Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `CONFIRMAR COTIZACIÓN` (`/getBandejaValidCotizacion`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-298.md](HU-FIJ-298.md) | [HU-FIJ-298-tecnica.md](HU-FIJ-298-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP — operador exclusivo de validación de cotizaciones Sisegos),
* **Quiero:** Ejecutar desde la columna `ACCIÓN` de `CONFIRMAR COTIZACIÓN` uno de los dos dictámenes excluyentes sobre un Sisego en estado `PDT CONFIRMACIÓN`: (1) **Confirmar / Aprobar** mediante el diálogo `"¿Está seguro de realizar esta acción?"` / `"Al aceptar se enviará la cotización a sisego web."` para remitir la cotización a **Web Smart** (`sisego web`) y actualizar el expediente a `PDT APROBACIÓN` (`Aprobado en Bandeja de Confirmación` + `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`), o (2) **Rechazar** mediante el diálogo `"Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."` ingresando una **`Observación`** obligatoria para ejecutar un **rollback** controlado hacia `PDT COTIZACIÓN` en la *Bandeja Cotización Individual* (`HU-FIJ-033`),
* **Para:** Asegurar que solo cotizaciones previamente auditadas y aprobadas por Integratel se transmitan a **Web Smart** con atomicidad transaccional, y permitir que toda cotización observada retorne ágilmente a la Empresa Colaboradora (EECC) con el sustento exacto sin truncar ni cancelar definitivamente el flujo de la obra.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Esta capacidad materializa la compuerta vinculante de validación interna de Integratel previa a la plataforma externa **Web Smart** (`sisego web`). Una vez que el Gestor de Integratel (TDP) localizó el expediente en la grilla `CONFIRMAR COTIZACIÓN` (`HU-FIJ-037`) y auditó los 29 campos de solo lectura del modal `DETALLE COTIZACIÓN` junto con los 3 sustentos descargados en `.zip` (`HU-FIJ-297`), debe emitir uno de dos dictámenes mutuamente excluyentes:

* **Confirmar / Aprobar (Envío a Web Smart):** Transmite la cotización aprobada hacia **Web Smart** (`sisego web`), actualiza el registro al estado **`PDT APROBACIÓN`** con `BAND. CONFIRMACIÓN = Aprobado en Bandeja de Confirmación`, estampa `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`, y retira la fila de la cola de `CONFIRMAR COTIZACIÓN`. El expediente queda visible en `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`) a la espera del dictamen externo final de Web Smart (`Aprobado` con generación de `ItemPlan`, o `Rechazado`). Si ocurre un fallo de comunicación o tiempo de espera agotado con Web Smart, el sistema revierte completamente la operación conservando el expediente intacto en **`PDT CONFIRMACIÓN`** (`RN-FIJ-018`).
* **Rechazar (Rollback Controlado a `PDT COTIZACIÓN`):** No trunca ni cancela definitivamente el flujo de la obra. Exige el ingreso obligatorio de una **`Observación`** sustentatoria (`RN-FIJ-026`), devuelve el expediente al estado **`PDT COTIZACIÓN`** en `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`) marcando `BAND. CONFIRMACIÓN = Rechazado en Bandeja de Confirmación`, reactiva la capacidad de edición para la EECC y expone usuario, fecha y `Observación` del Gestor TDP en la columna `ACCIÓN` de dicha bandeja, retirando la fila de la cola de `CONFIRMAR COTIZACIÓN`.

* **Comportamiento Funcional Corroborado en Pantalla Real:**
  * **Diálogo de confirmación hacia Web Smart:** Presenta el título literal `"¿Está seguro de realizar esta acción?"`, el texto `"Al aceptar se enviará la cotización a sisego web."` y los botones `"Aceptar"` y `"Cerrar"`.
  * **Diálogo de rechazo con observación obligatoria:** Presenta el título literal `"¿Está seguro de realizar esta acción?"`, el texto As-Is `"Al aceptar volverá al estado PDTE COTIZACIÓN, si está seguro, ingrese la observación y acepte."` *(normalizado en To-Be a `PDT COTIZACIÓN`)*, el campo editable **`Observación`** (ej. `pruebas dev`) y los botones `"Aceptar"` y `"Cerrar"`.
  * **Diálogo de resultado exitoso (`mdlResultadoDictamen`):** Tras completar aprobación o rechazo, muestra confirmación explícita con botón `"OK"` (en As-Is `"Se aprobó correctamente"` / `"correcto"` o `"Se rechazó correctamente"` / `"correcto"`; en To-Be estandarizado con `MSG-FIJ-796` / `MSG-FIJ-797` e identificación del código `CL` procesado) y actualiza automáticamente la grilla retirando la fila atendida.
  * **Mejora operativa To-Be en recarga de grilla:** En las capturas As-Is, tras ejecutar un dictamen la etiqueta del selector de paginación alterna de `"15 Registros"` a `"15 Filas"` al refrescar la tabla; en la consola To-Be se preservan de manera consistente los criterios de filtro, el selector de paginación vigente y la etiqueta estandarizada sin reiniciar la vista completa.
* **Premisas de Estado:**
  * El Sisego debe encontrarse vigente en estado **`PDT CONFIRMACIÓN`** al momento de emitir el dictamen.
  * Para rechazar es mandatorio registrar texto válido (no vacío ni únicamente espacios) en **`Observación`** (`RN-FIJ-026`).
* **Dentro del Alcance:**
  * Control de acceso exclusivo Integratel TDP (`SOD-FIJ-001`) sobre los controles y acciones de confirmación y rechazo.
  * Diálogo `mdlConfirmarEnvioWebSmart`, transmisión síncrona hacia Web Smart, manejo atómico de error/reversión (`MSG-FIJ-795`) y actualización de estado a `PDT APROBACIÓN`.
  * Diálogo `mdlRechazarCotizacion`, validación obligatoria del campo `Observación` (`MSG-FIJ-794`) y rollback controlado a `PDT COTIZACIÓN` preservando el sustento para la EECC.
  * Diálogo de resultado `mdlResultadoDictamen` (`MSG-FIJ-796` / `MSG-FIJ-797`) con botón `"OK"` y remoción reactiva de la fila en la grilla de `CONFIRMAR COTIZACIÓN`.
* **Fuera del Alcance:**
  * La carga inicial automática, filtros superiores, paginación y exportación Excel/CSV de la bandeja (cubierta en `HU-FIJ-037`).
  * La lectura de los 29 campos de `DETALLE COTIZACIÓN` y descarga `.zip` de sustentos (cubierta en `HU-FIJ-297`).
  * La recepción asíncrona del dictamen final emitido posteriormente por Web Smart (`Aprobado` con generación de `ItemPlan` o `Rechazado`).

### 2.2 Matriz de Controles Operativos y Diálogos UI

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `btnConfirmarAprobar` | Control de Fila (Col. `ACCIÓN`) | Sí | Acción de confirmación/aprobación sobre la fila seleccionada (`onClick`). | Habilitado exclusivamente para Gestores TDP autorizados; abre `mdlConfirmarEnvioWebSmart` pasando el `CÓDIGO` (`CL`) seleccionado. |
| `mdlConfirmarEnvioWebSmart` | Ventana Modal de Confirmación | Sí | Solicita confirmación explícita antes de enviar la cotización hacia Web Smart. | Muestra título literal **`"¿Está seguro de realizar esta acción?"`** y mensaje literal **`"Al aceptar se enviará la cotización a sisego web."`** con botones `"Aceptar"` y `"Cerrar"`. |
| `btnAceptarConfirmacion` | Botón Confirmatorio | Sí | Rotulado **`"Aceptar"`** (`onClick`). | Bloquea dobles clics activando `spnProcesandoDictamen`, ejecuta el envío síncrono a Web Smart y, ante éxito, cierra el diálogo de confirmación, abre `mdlResultadoDictamen` (`MSG-FIJ-796`) y retira la fila de la grilla. |
| `btnCerrarConfirmacion` | Botón de Descarte | Sí | Rotulado **`"Cerrar"`** (`onClick` / tecla `Escape`). | Cierra `mdlConfirmarEnvioWebSmart` sin transmitir a Web Smart ni alterar el estado `PDT CONFIRMACIÓN`. |
| `btnRechazar` | Control de Fila (Col. `ACCIÓN`) | Sí | Acción de rechazo/rollback sobre la fila seleccionada (`onClick`). | Habilitado exclusivamente para Gestores TDP autorizados; abre `mdlRechazarCotizacion` inicializando limpio el formulario `frmRechazoCotizacion`. |
| `mdlRechazarCotizacion` | Ventana Modal de Rechazo | Sí | Captura la observación obligatoria para devolver el expediente a `PDT COTIZACIÓN`. | Muestra título literal **`"¿Está seguro de realizar esta acción?"`** y mensaje **`"Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."`** *(As-Is: `PDTE COTIZACIÓN`)*. |
| `frmRechazoCotizacion` | Formulario Reactivo | Sí | Agrupa `txtObservacionRechazo` y controla la validez antes de emitir el rechazo (`onSubmit`). | Impide el envío si la observación está vacía o compuesta únicamente por espacios en blanco. |
| `txtObservacionRechazo` | Área de Texto Editable | Sí | Campo literal **`Observación`** (`onInput` / `onBlur`, ej. `pruebas dev`). | Obligatorio (`RN-FIJ-026`, texto no vacío tras eliminar espacios extremos). Si se intenta confirmar vacío, bloquea la operación y despliega `MSG-FIJ-794`. |
| `btnAceptarRechazo` | Botón Confirmatorio | Sí | Rotulado **`"Aceptar"`** (`onClick`). | Valida `txtObservacionRechazo`, activa `spnProcesandoDictamen`, ejecuta el rollback a `PDT COTIZACIÓN`, cierra el modal de rechazo, despliega `mdlResultadoDictamen` (`MSG-FIJ-797`) y remueve la fila de la cola. |
| `btnCerrarRechazo` | Botón de Descarte | Sí | Rotulado **`"Cerrar"`** (`onClick` / tecla `Escape`). | Descarta cualquier texto digitado en `txtObservacionRechazo` y cierra `mdlRechazarCotizacion` preservando `PDT CONFIRMACIÓN`. |
| `mdlResultadoDictamen` | Ventana Modal de Resultado | Sí | Informa el cierre exitoso del dictamen (aprobación hacia Web Smart o rollback por rechazo). | Presenta el mensaje oficial `MSG-FIJ-796` o `MSG-FIJ-797` con el código `CL` procesado *(en As-Is: `"Se aprobó correctamente"` o `"Se rechazó correctamente"` con subtítulo `"correcto"`)* y botón `"OK"`. |
| `btnOkResultadoDictamen` | Botón de Cierre de Resultado | Sí | Rotulado **`"OK"`** (`onClick`). | Cierra `mdlResultadoDictamen` devolviendo el foco a la grilla ya actualizada. |
| `spnProcesandoDictamen` | Indicador de Progreso | No | Retroalimentación de espera durante la transmisión a Web Smart o el rollback. | Deshabilita los botones de acción del diálogo mientras el servidor concluye la operación. |
| `tstNotificacionAlerta` | Notificación de Sistema | No | Informa expiración de sesión, bloqueo SoD, validación de observación o error externo. | Presenta los textos oficiales `MSG-FIJ-791`, `MSG-FIJ-792`, `MSG-FIJ-794` o `MSG-FIJ-795`. |

### 2.3 Matriz de Transiciones de Estado y Efecto en Bandejas

| Estado Origen | Dictamen Ejecutado | Estado Destino | Efecto en `CONFIRMAR COTIZACIÓN` (`HU-FIJ-037`) | Efecto en `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`) | Integración Externa |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`PDT CONFIRMACIÓN`** | **Confirmar / Aprobar** (`"Aceptar"`) — Éxito | **`PDT APROBACIÓN`** | Muestra `mdlResultadoDictamen` (`MSG-FIJ-796`) y retira la fila de la cola pendiente. | `BAND. CONFIRMACIÓN` = **`Aprobado en Bandeja de Confirmación`**; actualiza `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`; sin botón de edición. | Transmite trama de cotización a **Web Smart** (`sisego web`). |
| **`PDT CONFIRMACIÓN`** | **Confirmar / Aprobar** (`"Aceptar"`) — Fallo Web Smart | **`PDT CONFIRMACIÓN`** *(Sin cambio)* | Revierte transacción local, muestra `MSG-FIJ-795` y conserva intacta la fila en la cola. | Sin alteraciones; el registro continúa en `PDT CONFIRMACIÓN`. | Intento fallido o timeout; sin desincronización entre sistemas. |
| **`PDT CONFIRMACIÓN`** | **Rechazar** con `Observación` (`"Aceptar"`) | **`PDT COTIZACIÓN`** *(Rollback)* | Muestra `mdlResultadoDictamen` (`MSG-FIJ-797`) y retira la fila de la cola pendiente. | `BAND. CONFIRMACIÓN` = **`Rechazado en Bandeja de Confirmación`**; reactiva la edición para la EECC (`HU-FIJ-034`) y exhibe usuario, fecha y `Observación` del Gestor TDP en `ACCIÓN`. | Sin envío a Web Smart (permanece en ciclo interno para recotización EECC). |
| **`PDT CONFIRMACIÓN`** | **Cancelar / Cerrar** (`"Cerrar"`) | **`PDT CONFIRMACIÓN`** *(Sin cambio)* | Cierra el diálogo sin cambios y conserva filtros, paginación y fila activa. | Sin alteraciones. | Ninguna invocación externa. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 7 Perfiles SSOT)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `CONFIRMAR COTIZACIÓN` (Permiso oficial `187` — *Bandeja Validación Cotización Sisegos*, agrupado bajo *Cotización*), los únicos 7 perfiles autorizados pertenecen a Integratel (TDP):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope JWT Target | Responsabilidad y Atribuciones en el Dictamen |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | **Gestor TDP (Principal)** | `fija:cotizacion_sisego:validate` | **Operador Principal:** Emite el dictamen vinculante de confirmación hacia Web Smart o rechazo con observación obligatoria como rollback a `PDT COTIZACIÓN`. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Aprueba el envío a Web Smart o devuelve con observaciones las cotizaciones zonales en `PDT CONFIRMACIÓN`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Soporte operativo en la confirmación hacia Web Smart y seguimiento de devoluciones a EECC. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Validación ejecutiva y emisión de dictamen para cotizaciones críticas o de alto importe. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:cotizacion_sisego:validate` | Dictamen técnico-operativo sobre propuestas de Planta Externa / HFC vinculadas a Sisegos. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:cotizacion_sisego:validate` | Soporte transversal del flujo de validación y resolución operativa ante fallos de envío a Web Smart. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Soporte TI (TDP) | `fija:admin:soporte` | Auditoría integral de dictámenes, trazabilidad de envíos y soporte de incidencias con Web Smart. |

### 3.2 Matriz de Segregación de Funciones (SoD — `SOD-FIJ-001`)

* **Exclusividad Absoluta de Integratel TDP (`RN-GLO-002` / `SOD-FIJ-001`):** Ningún perfil de Empresa Colaboradora (EECC), incluyendo `TERRITORIO_INGENIERIA_CONTRATAS`, puede confirmar hacia Web Smart ni rechazar cotizaciones en `CONFIRMAR COTIZACIÓN`. Esto impide conflictos de interés y auto-aprobaciones sobre propuestas formuladas por la propia contrata en `HU-FIJ-034`.
* **No Repudio y Trazabilidad de Autoría (`RN-GLO-001`):** Cada dictamen (confirmación o rechazo) registra de forma inmutable la identidad del Gestor TDP autenticado, la fecha/hora exacta y la observación sustentatoria (en caso de rechazo), propagándose hacia `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`).
* **Bloqueo Perimetral:** Cualquier intento de invocación por un perfil EECC o un usuario sin permiso autorizado recibe el bloqueo inmediato `MSG-FIJ-792`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC y Auditoría de Dictamen | Exige sesión activa y autorización de Gestor TDP (`fija:cotizacion_sisego:validate` o `fija:admin:soporte`), registrando inmutablemente el usuario responsable, fecha/hora y acción ejecutada. | Seguridad / Auditoría |
| `RN-GLO-002` | Segregación de Funciones (`SOD-FIJ-001`) | Operación restringida exclusivamente a perfiles TDP; prohíbe todo acceso o ejecución de dictamen por parte de usuarios EECC. | Seguridad / SoD |
| `RN-FIJ-001` | Transiciones de Estado (`PDT APROBACIÓN` vs. Rollback `PDT COTIZACIÓN`) | Solo opera sobre registros vigentes en `PDT CONFIRMACIÓN`. Confirmar transiciona a `PDT APROBACIÓN` (`Aprobado en Bandeja de Confirmación` + `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`); rechazar realiza rollback a `PDT COTIZACIÓN` (`Rechazado en Bandeja de Confirmación`) sin cancelar la obra. | Transición |
| `RN-FIJ-002` | Compuerta Obligatoria Previa a Web Smart | Toda cotización individual debe superar esta confirmación vinculante del Gestor TDP antes de quedar formalmente transmitida hacia Web Smart (`sisego web`). | Negocio / Bloqueante |
| `RN-FIJ-013` | Transmisión Síncrona hacia Web Smart | Al confirmar `"Aceptar"` en `mdlConfirmarEnvioWebSmart`, el sistema envía la cotización validada hacia **Web Smart** (`sisego web`). | Integración |
| `RN-FIJ-018` | Atomicidad / Reversión ante Fallo de Web Smart | Si Web Smart responde con error o expira el tiempo de espera, el sistema revierte íntegramente la operación local preservando `PDT CONFIRMACIÓN` y notificando `MSG-FIJ-795`. | Integridad / Bloqueante |
| `RN-FIJ-026` | Observación Obligatoria en Rollback por Rechazo | No se permite confirmar un rechazo sin texto válido en `Observación` (`MSG-FIJ-794`); la observación guardada se exhibe junto con usuario y fecha del Gestor TDP en la columna `ACCIÓN` de `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`). | Bloqueante / Auditoría |

### 4.2 Catálogo Oficial de Mensajes y Textos Literales

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-791` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para continuar."` | Expiración de sesión al intentar confirmar o rechazar una cotización. |
| `MSG-FIJ-792` | Seguridad | `"Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos."` | Intento de acceso o ejecución de dictamen por usuario EECC (`SOD-FIJ-001`) o sin permiso autorizado. |
| `MSG-FIJ-794` | Validación | `"Debe ingresar una observación obligatoria para rechazar y devolver la cotización a PDT COTIZACIÓN."` | Intento de pulsar `"Aceptar"` en `mdlRechazarCotizacion` con el campo `Observación` vacío o solo espacios. |
| `MSG-FIJ-795` | Error de Integración | `"Error al enviar la cotización a sisego web (Web Smart). La operación no se completó."` | Error técnico o tiempo de espera agotado al transmitir la cotización hacia Web Smart, gatillando reversión local. |
| `MSG-FIJ-796` | Éxito | `"Cotización confirmada y enviada exitosamente a sisego web."` | Confirmación exitosa en `mdlResultadoDictamen` con botón `"OK"` *(As-Is: `"Se aprobó correctamente"` / `"correcto"`)*. |
| `MSG-FIJ-797` | Éxito | `"Cotización rechazada: el registro retornó al estado PDT COTIZACIÓN con la observación registrada."` | Rollback exitoso en `mdlResultadoDictamen` con botón `"OK"` *(As-Is: `"Se rechazó correctamente"` / `"correcto"`)*. |

* **Textos Literales de Diálogos de Confirmación:**
  * Diálogo de confirmación Web Smart (`mdlConfirmarEnvioWebSmart`): título **`"¿Está seguro de realizar esta acción?"`** / mensaje **`"Al aceptar se enviará la cotización a sisego web."`** / botones **`"Aceptar"`** y **`"Cerrar"`**.
  * Diálogo de rechazo como rollback (`mdlRechazarCotizacion`): título **`"¿Está seguro de realizar esta acción?"`** / mensaje As-Is **`"Al aceptar volverá al estado PDTE COTIZACIÓN, si está seguro, ingrese la observación y acepte."`** *(To-Be normalizado: **`"Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."`**)* / campo **`Observación`** / botones **`"Aceptar"`** y **`"Cerrar"`**.

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Validación de Acceso Exclusivo TDP y Selección de Dictamen"]
        A(["🟢 Inicio: Gestor TDP selecciona fila PDT CONFIRMACIÓN"]) --> B{"¿Sesión activa y perfil TDP (SOD-FIJ-001)?"}
        B -- "Sesión caducada" --> C["🔴 Redirigir a Login: MSG-FIJ-791"]
        B -- "Perfil EECC / Sin permiso" --> D["🔴 Bloqueo de Acceso: MSG-FIJ-792"]
        B -- "Sí (Gestor TDP)" --> E{"¿Dictamen elegido en columna ACCIÓN?"}
    end

    subgraph S2 ["2. Flujo de Confirmación hacia Web Smart"]
        E -- "Confirmar / Aprobar" --> F["Abrir mdlConfirmarEnvioWebSmart: 'Al aceptar se enviará la cotización a sisego web.'"]
        F -- "Cerrar" --> Cancel1["Cerrar modal conservando PDT CONFIRMACIÓN"]
        F -- "Aceptar" --> G["Activar spnProcesandoDictamen y enviar trama a Web Smart"]
        G --> H{"¿Web Smart confirmó recepción?"}
        H -- "Error / Timeout" --> I["Rollback atómico: mantener PDT CONFIRMACIÓN y mostrar MSG-FIJ-795"]
        H -- "Éxito" --> J["Pasar a PDT APROBACIÓN + Aprobado en Bandeja de Confirmación + FECHA/USUARIO ENVIO"]
        J --> K["Mostrar mdlResultadoDictamen (MSG-FIJ-796 + OK) y retirar fila"]
    end

    subgraph S3 ["3. Flujo de Rechazo como Rollback a PDT COTIZACIÓN"]
        E -- "Rechazar" --> L["Abrir mdlRechazarCotizacion: 'Al aceptar volverá al estado PDT COTIZACIÓN...'"]
        L -- "Cerrar" --> Cancel2["Descartar texto y cerrar modal conservando PDT CONFIRMACIÓN"]
        L -- "Aceptar" --> M{"¿Campo Observación completo y no vacío?"}
        M -- "Vacío / Espacios" --> N["Bloquear envío y mostrar alerta MSG-FIJ-794"]
        N --> L
        M -- "Válido" --> O["Ejecutar rollback a PDT COTIZACIÓN + Rechazado en Bandeja de Confirmación (usuario, fecha, observación)"]
        O --> P["Mostrar mdlResultadoDictamen (MSG-FIJ-797 + OK) y retirar fila"]
    end

    K --> FinOk(["🟢 Fin: Cotización enviada a Web Smart"])
    P --> FinRej(["🔴 Fin: Retornada a COTIZACIÓN INDIVIDUAL para recotización EECC"])
    Cancel1 --> FinHold(["🟢 Fin: Expediente permanece en PDT CONFIRMACIÓN"])
    Cancel2 --> FinHold
    I --> FinHold
    C --> FinAuth(["🔴 Fin: Sesión Expirada"])
    D --> FinSod(["🔴 Fin: Acceso Denegado SoD"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Diálogo de Confirmación (`mdlConfirmarEnvioWebSmart`):** Diálogo modal centrado superpuesto a la grilla `CONFIRMAR COTIZACIÓN` con encabezado `"¿Está seguro de realizar esta acción?"`, mensaje normativo `"Al aceptar se enviará la cotización a sisego web."` y pie con los botones `"Aceptar"` (`btnAceptarConfirmacion`) y `"Cerrar"` (`btnCerrarConfirmacion`).
* **Estado Diálogo de Rechazo (`mdlRechazarCotizacion`):** Diálogo modal centrado con encabezado `"¿Está seguro de realizar esta acción?"`, texto normativo `"Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."`, campo de texto multilínea obligatorio rotulado `"Observación"` (`txtObservacionRechazo`) con validación reactiva inmediata y pie con los botones `"Aceptar"` (`btnAceptarRechazo`) y `"Cerrar"` (`btnCerrarRechazo`).
* **Estado Validación de Observación Vacía:** Al intentar accionar `"Aceptar"` sin texto válido en `txtObservacionRechazo`, el modal permanece abierto, enfoca el campo de observación y presenta el mensaje de validación `MSG-FIJ-794` sin emitir ninguna solicitud al servidor.
* **Estado Procesando Dictamen:** Durante la comunicación síncrona con Web Smart o el registro del rollback, el sistema despliega `spnProcesandoDictamen` y deshabilita los botones del diálogo impidiendo envíos duplicados.
* **Estado Resultado Exitoso (`mdlResultadoDictamen`):** Al completarse la operación, se cierra el diálogo de confirmación/rechazo, se presenta el diálogo de resultado con `MSG-FIJ-796` (aprobación) o `MSG-FIJ-797` (rechazo) e identificación del código `CL`, junto con el botón `"OK"` (`btnOkResultadoDictamen`), mientras la tabla padre remueve la fila procesada conservando los filtros y paginación vigentes.
* **Estado Error de Comunicación con Web Smart:** Si la plataforma externa falla o excede el tiempo de espera, se desactiva `spnProcesandoDictamen`, se despliega `tstNotificacionAlerta` con `MSG-FIJ-795` y la fila permanece intacta en la grilla en estado `PDT CONFIRMACIÓN` para su reintento posterior.

---

## 7. Escenarios Operativos de Referencia

1. **Confirmación Exitosa hacia Web Smart:** Tras auditar los 29 campos y el paquete `.zip` (`HU-FIJ-297`) del expediente `CL-487726` (`EMPRESAS`, `TECHTRONIC`, `PDT CONFIRMACIÓN`), el Gestor TDP (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`) acciona `btnConfirmarAprobar`, verifica el texto `"Al aceptar se enviará la cotización a sisego web."` y pulsa `"Aceptar"`. El sistema transmite la cotización a Web Smart, actualiza el registro a `PDT APROBACIÓN` (`Aprobado en Bandeja de Confirmación` con fecha y usuario de envío), muestra el diálogo de éxito (`MSG-FIJ-796`) con botón `"OK"` y retira la fila de la cola de confirmación.
2. **Rechazo con Observación Obligatoria y Rollback a la EECC:** Al detectar un metrado inconsistente en la cotización `CL-487726`, el Gestor TDP acciona `btnRechazar`, lee el aviso de retorno a `PDT COTIZACIÓN`, registra la observación sustentatoria (ej. `"Ajustar metrado de tendido aéreo según KMZ revisado"`) y pulsa `"Aceptar"`. El sistema devuelve el expediente a `PDT COTIZACIÓN` en `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033`) con `Rechazado en Bandeja de Confirmación` y la observación visible para la EECC, despliega el diálogo de éxito (`MSG-FIJ-797`) con botón `"OK"` y retira la fila de `CONFIRMAR COTIZACIÓN`.
3. **Contingencia por Indisponibilidad de Web Smart:** El Gestor TDP confirma el envío de `CL-441180`, pero Web Smart no responde dentro del umbral permitido. El sistema ejecuta reversión atómica, notifica `MSG-FIJ-795` y mantiene `CL-441180` visible en `PDT CONFIRMACIÓN` sin pérdida de datos ni desincronización.
4. **Intento de Rechazo Sin Sustento o Cancelación Voluntaria:** Si el Gestor TDP omite la observación y pulsa `"Aceptar"`, el formulario impide el envío desplegando `MSG-FIJ-794`; si decide desistir y pulsa `"Cerrar"`, el diálogo se cierra descartando cualquier texto sin modificar el expediente.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-298 @cotizacion @confirmar_cotizacion @dictamen
Característica: Dictamen de Confirmación hacia Web Smart y Rechazo como Rollback a PDT COTIZACIÓN en Confirmar Cotización
  Como Gestor de Integratel (TDP) autorizado
  Quiero confirmar el envío de cotizaciones hacia Web Smart o rechazarlas con observación obligatoria hacia PDT COTIZACIÓN
  Para asegurar la transmisión atómica solo de propuestas validadas y facilitar la recotización controlada de la EECC

  @smoke @happy_path
  Escenario: Confirmación exitosa de cotización y envío síncrono hacia Web Smart
    Dado que el Gestor TDP con scope "fija:cotizacion_sisego:validate" visualiza la cotización "CL-441180" en estado "PDT CONFIRMACIÓN"
    Cuando pulsa "btnConfirmarAprobar", visualiza "¿Está seguro de realizar esta acción?" y "Al aceptar se enviará la cotización a sisego web." y pulsa "btnAceptarConfirmacion" ("Aceptar")
    Entonces el sistema transmite la cotización a Web Smart ("sisego web") exitosamente
    Y actualiza el estado a "PDT APROBACIÓN", marca "BAND. CONFIRMACIÓN" como "Aprobado en Bandeja de Confirmación" y actualiza "FECHA ENVIO COTIZACIÓN" y "USUARIO ENVIO COTIZACIÓN"
    Y despliega el diálogo de resultado exitoso "mdlResultadoDictamen" con "MSG-FIJ-796" y botón "OK", removiendo la fila de la grilla de "CONFIRMAR COTIZACIÓN".

  @happy_path @rollback
  Escenario: Rechazo exitoso con observación obligatoria y rollback a PDT COTIZACIÓN
    Dado que el Gestor TDP pulsa "btnRechazar" sobre la cotización "CL-441180"
    Cuando visualiza el texto "Al aceptar volverá al estado PDT COTIZACIÓN, si está seguro, ingrese la observación y acepte."
    Y registra una observación válida en "txtObservacionRechazo" y pulsa "btnAceptarRechazo" ("Aceptar")
    Entonces el sistema ejecuta rollback devolviendo la cotización a estado "PDT COTIZACIÓN" sin cancelar la obra
    Y actualiza "BAND. CONFIRMACIÓN" a "Rechazado en Bandeja de Confirmación" dejando visible usuario, fecha y observación para la EECC en "COTIZACIÓN INDIVIDUAL"
    Y muestra el diálogo de resultado exitoso "mdlResultadoDictamen" con "MSG-FIJ-797" y botón "OK", retirando la fila de la cola de confirmación.

  @negative @validation
  Escenario: Bloqueo de rechazo cuando el campo Observación se encuentra vacío
    Dado que el Gestor TDP abrió "mdlRechazarCotizacion" sobre "CL-441180"
    Cuando deja vacío "txtObservacionRechazo" y pulsa "btnAceptarRechazo" ("Aceptar")
    Entonces el sistema bloquea el envío y muestra el mensaje "MSG-FIJ-794"
    Y mantiene la cotización en estado "PDT CONFIRMACIÓN".

  @negative @business_rule
  Escenario: Reversión transaccional (rollback local) cuando falla la comunicación con Web Smart
    Dado que el Gestor TDP confirma "btnAceptarConfirmacion" sobre "CL-441180"
    Cuando la plataforma externa Web Smart ("sisego web") responde con error o tiempo de espera agotado
    Entonces el sistema revierte la transacción local preservando intacto el estado "PDT CONFIRMACIÓN"
    Y despliega "MSG-FIJ-795" sin remover el registro de la bandeja.

  @negative @security
  Escenario: Bloqueo de confirmación o rechazo para perfil EECC (SOD-FIJ-001) y sesión caducada
    Dado que un usuario EECC intenta ejecutar una confirmación o rechazo en "CONFIRMAR COTIZACIÓN"
    Cuando el sistema evalúa el perfil autorizado del solicitante
    Entonces bloquea la operación y despliega "MSG-FIJ-792" sin alterar el estado del expediente
    Y ante sesión expirada de un Gestor TDP interrumpe la acción mostrando "MSG-FIJ-791".

  @alternative @cancel
  Escenario: Cierre de los modales de confirmación o rechazo preservando estado PDT CONFIRMACIÓN
    Dado que el Gestor TDP abrió "mdlConfirmarEnvioWebSmart" o "mdlRechazarCotizacion"
    Cuando presiona el botón "Cerrar" ("btnCerrarConfirmacion" o "btnCerrarRechazo")
    Entonces el modal se cierra sin enviar tramas ni registrar cambios en servidor
    Y el expediente permanece inalterado en estado "PDT CONFIRMACIÓN".
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Diálogo de Validación — Aprobación hacia Web Smart (`mdlConfirmarEnvioWebSmart`)
![Diálogo de Validación - Aprobación hacia Web Smart](assets/Mensaje%20validaci%C3%B3n%20-%20aprobaci%C3%B3n.png)

### 9.2 Diálogo de Confirmación de Éxito — Aprobación (`mdlResultadoDictamen`)
![Diálogo de Confirmación Exitosa - Aprobación](assets/Mensaje%20de%20confirmaci%C3%B3n%20-%20aprobaci%C3%B3n.png)

### 9.3 Diálogo de Validación — Rechazo con Observación Obligatoria (`mdlRechazarCotizacion`)
![Diálogo de Validación - Rechazo con Observación](assets/Mensaje%20validaci%C3%B3n%20-%20rechazo.png)

### 9.4 Diálogo de Confirmación de Éxito — Rechazo / Rollback (`mdlResultadoDictamen`)
![Diálogo de Confirmación Exitosa - Rechazo](assets/Mensaje%20de%20confirmaci%C3%B3n%20-%20rechazo.png)

* **Hallazgos Corroborados en las 4 Evidencias:**
  * Diálogo de aprobación (`Mensaje validación - aprobación.png`): muestra sobre la grilla `CONFIRMAR COTIZACIÓN` (ej. `CL-487726`, `CL-887583`, `CL-187658` en `PDT CONFIRMACION`) el título `"¿Está seguro de realizar esta acción?"`, el texto `"Al aceptar se enviará la cotización a sisego web."` y los botones `"Aceptar"` y `"Cerrar"`.
  * Diálogo de resultado exitoso de aprobación (`Mensaje de confirmación - aprobación.png`): muestra el mensaje As-Is `"Se aprobó correctamente"` / `"correcto"` con botón `"OK"` y refresco de la grilla retirando la fila confirmada (estandarizado en To-Be con `MSG-FIJ-796`).
  * Diálogo de rechazo (`Mensaje validación - rechazo.png`): muestra el título `"¿Está seguro de realizar esta acción?"`, el texto literal As-Is `"Al aceptar volverá al estado PDTE COTIZACIÓN, si está seguro, ingrese la observación y acepte."` *(normalizado en To-Be a `PDT COTIZACIÓN`)*, el campo editable `Observación` (con valor de prueba `pruebas dev`) y los botones `"Aceptar"` y `"Cerrar"`.
  * Diálogo de resultado exitoso de rechazo (`Mensaje de confirmación - rechazo.png`): muestra el mensaje As-Is `"Se rechazó correctamente"` / `"correcto"` con botón `"OK"` y recarga de la grilla removiendo el expediente devuelto (estandarizado en To-Be con `MSG-FIJ-797`).
  * Normalización To-Be detectada: estandarización de `PDTE COTIZACIÓN` → `PDT COTIZACIÓN`, reemplazo de textos genéricos `"correcto"` por `MSG-FIJ-796` / `MSG-FIJ-797` con el código `CL` procesado, y preservación consistente de la etiqueta y estado del paginador tras la actualización reactiva de la grilla.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC), `HU-FIJ-037` (Carga inicial automática, filtros y grilla de 12 columnas de `CONFIRMAR COTIZACIÓN` donde residen `btnConfirmarAprobar` y `btnRechazar`), `HU-FIJ-297` (Auditoría de los 29 campos en `DETALLE COTIZACIÓN` y descarga `.zip` previa al dictamen).
* **Historias Relacionadas:** `HU-FIJ-033` (Bandeja `COTIZACIÓN INDIVIDUAL` donde se visualizan el paso a `PDT APROBACIÓN` o el retorno a `PDT COTIZACIÓN` con la observación en `ACCIÓN`), `HU-FIJ-034` (Formulario de Cotización Individual que la EECC reabre tras un rollback por rechazo).
* **Flujo Origen y Upstream:** [cotizacion-bandeja_validacion_cotizacion_sisegos.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md) y [bandeja_cotizacion_pin_sisego.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso exclusivo Integratel TDP (7 perfiles SSOT) y exclusión mandatoria EECC (`SOD-FIJ-001`) documentados en la Sección 3.
- [x] Flujos excluyentes de Confirmación hacia Web Smart (con reversión atómica `RN-FIJ-018`) y Rechazo como Rollback a `PDT COTIZACIÓN` (con `Observación` obligatoria `RN-FIJ-026`) corroborados contra las 4 evidencias reales.
- [x] Textos literales de los diálogos y normalizaciones To-Be (`PDT COTIZACIÓN`, `MSG-FIJ-796`, `MSG-FIJ-797`) documentados sin invadir `HU-FIJ-037` ni `HU-FIJ-297`.
- [x] Cero referencias a entidades físicas de almacenamiento, sintaxis técnica ni detalles estéticos o colores de interfaz.
- [x] Cero rutas absolutas; las 4 evidencias visuales están enlazadas de forma 100% relativa (`assets/...`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-298` a partir de `HU-FIJ-298-input.md`, flujo `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION` y las 4 evidencias corroboradas (`Mensaje validación - aprobación.png`, `Mensaje de confirmación - aprobación.png`, `Mensaje validación - rechazo.png`, `Mensaje de confirmación - rechazo.png`). |
