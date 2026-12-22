---
id: "HU-FIJ-307"
title: "Especificación Funcional: Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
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
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-307 — Especificación Funcional: Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada en Validar Cotización Red

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `VALIDAR COTIZACION`  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-307.md](HU-FIJ-307.md) | [HU-FIJ-307-tecnica.md](HU-FIJ-307-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `VALIDAR COTIZACION` (cualquiera de los 16 perfiles operativos TDP del catálogo oficial, excluyendo Empresas Colaboradoras y perfiles de auditoría de solo lectura),
* **Quiero:** Accionar el control de rechazo (`btnRechazarCotizacion`) en la columna `ACCIONES`, ingresar obligatoriamente la justificación en el modal `Motivo de rechazo` (`"Ingrese el motivo del rechazo para continuar."`), confirmar con `Sí, rechazar!` y visualizar el diálogo de confirmación `Operación Exitosa` (estandarizado en TO-BE con el código `ITEM PLAN` y la acción de rechazo ejecutada) para retirar definitivamente el expediente de `VALIDAR COTIZACION` y reflejarlo como rechazado en el historial de `Consulta Cotización Red`,
* **Para:** Desestimar formalmente cotizaciones inviables registrando el sustento auditable del rechazo y saneando la cola pendiente de validación.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

A diferencia de la devolución (`HU-FIJ-306`, que opera como rollback hacia `REGISTRAR COTIZACIÓN` para subsanación de la Empresa Colaboradora sin cancelar la obra), la acción **Rechazar cotización** cierra definitivamente el trámite de cotización cuando el expediente resulta técnica, económica u operativamente inviable. Al confirmar el rechazo con su justificación obligatoria, el sistema retira inmediatamente el expediente de la bandeja activa `VALIDAR COTIZACION`, da por concluido su flujo operativo y asienta de manera inmutable el evento **`RECHAZO DE COTIZACION`** con el motivo exacto bajo situación **`CANCELAR COTIZACION`** en el `Historial de acciones` de `Consulta Cotización Red`.

* **Flujo Previo y Posterior de la Operación:**
  * **Paso previo:** El Gestor TDP consultó la bandeja pendiente (`HU-FIJ-042`) y revisó la evidencia adjunta remitida por la Empresa Colaboradora (`HU-FIJ-304`), determinando la inviabilidad y el rechazo definitivo del expediente.
  * **Efecto inmediato tras confirmar `Sí, rechazar!`:**
    1. Se activa el indicador de procesamiento (`spnProcesandoRechazo`) bloqueando envíos duplicados mientras el sistema procesa el rechazo.
    2. El expediente cierra definitivamente su trámite de cotización y queda reflejado como rechazado (`CANCELAR COTIZACION`) en `Consulta Cotización Red`, sin retornar a `REGISTRAR COTIZACIÓN` ni generar solicitudes de Orden de Compra.
    3. Se registra de forma inmutable el evento **`RECHAZO DE COTIZACION`** con fecha/hora, usuario Gestor TDP y motivo literal exacto en el `Historial de acciones` de `Consulta Cotización Red` (`HU-FIJ-039` / `HU-FIJ-299`), preservando intactos `USUARIO ENVIO` y `FECHA ENVIO` de la EECC remitente.
    4. Se despliega el diálogo de confirmación **`Operación Exitosa`** (estandarizado en TO-BE con el código `ITEM PLAN` y la acción de rechazo) y, al pulsar **`OK`**, la fila permanece retirada inmediatamente de la grilla de `VALIDAR COTIZACION`.
  * **Paso posterior:** Tanto el Gestor TDP como la EECC (dentro de su ámbito autorizado) pueden auditar el motivo exacto del rechazo y su estado `CANCELAR COTIZACION` en el `Historial de acciones` de `Consulta Cotización Red` (`HU-FIJ-039` / `HU-FIJ-299`).
* **Dentro del Alcance:**
  * Control de rechazo `btnRechazarCotizacion` en la columna `ACCIONES`.
  * Modal `mdlMotivoRechazo` con formulario reactivo `frmMotivoRechazo`, área de texto obligatoria `txtMotivoRechazo` (máx. 500 caracteres), botones `btnConfirmarRechazar` (`Sí, rechazar!`) y `btnCancelarRechazo` (`Cancel`).
  * Validación obligatoria de motivo no vacío ni compuesto únicamente por espacios (`RN-VAL-03`, `MSG-FIJ-845`).
  * Indicador de procesamiento `spnProcesandoRechazo`, diálogo de confirmación estandarizado TO-BE `dlgRechazoExitoso` (`MSG-FIJ-848`) con botón `btnOkRechazo` (`OK`) y notificaciones `tstNotificacionAlerta`.
  * Cierre definitivo de la cotización, retiro inmediato de la fila de `VALIDAR COTIZACION` y asiento inmutable `RECHAZO DE COTIZACION` / `CANCELAR COTIZACION` en `Historial de acciones`.
* **Fuera del Alcance:**
  * La aprobación irreversible con validación presupuestal CAPEX/OPEX y solicitud de Orden de Compra por `MONTO MO` (`HU-FIJ-305`).
  * La devolución como rollback hacia `REGISTRAR COTIZACIÓN` para subsanación EECC (`HU-FIJ-306`).
  * La consulta general de la bandeja (`HU-FIJ-042`) y la revisión/descarga de evidencias adjuntas (`HU-FIJ-304`).
  * La consulta histórica posterior en `Consulta Cotización Red` (`HU-FIJ-039` / `HU-FIJ-299`).

### 2.2 Matriz de Controles UI y Comportamiento de Pantalla

> **Estándar de Nomenclatura UI:** Todos los controles emplean la convención corporativa de prefijos funcionales (`btn`, `mdl`, `frm`, `txt`, `spn`, `dlg`, `tst`).

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `btnRechazarCotizacion` | Botón de Fila (Columna `ACCIONES`) | Sí | Inicia el rechazo definitivo de la cotización seleccionada (`onClick`). | Visible y habilitado únicamente para los perfiles TDP con permiso de escritura en validación. Abre `mdlMotivoRechazo` inicializando `frmMotivoRechazo` limpio. |
| `mdlMotivoRechazo` | Modal de Rechazo | Sí | Contenedor para capturar obligatoriamente la justificación del rechazo. | Título literal: **`Motivo de rechazo`**. Subtítulo literal: **`Ingrese el motivo del rechazo para continuar.`**. |
| `frmMotivoRechazo` | Formulario Reactivo | Sí | Agrupa `txtMotivoRechazo` y valida obligatoriedad antes de enviar (`onSubmit`). | Impide el envío si el texto está vacío o contiene únicamente espacios en blanco, desplegando `MSG-FIJ-845`. |
| `txtMotivoRechazo` | Área de Texto (`textarea`) | Sí | Campo obligatorio para digitar la justificación del rechazo (`onInput` / `onBlur`, ej. `pruebas dev`). | Obligatorio (`required`, sin solo espacios) con límite máximo de **500 caracteres** y contador interactivo de caracteres restantes. |
| `btnConfirmarRechazar` | Botón de Confirmación del Modal | Sí | Rotulado AS-IS **`Si, rechazar!`** *(TO-BE: `Sí, rechazar!`)* (`onClick`). | Valida `txtMotivoRechazo`; si es válido activa `spnProcesandoRechazo`, bloquea dobles clics, registra el rechazo definitivo en servidor, asienta `RECHAZO DE COTIZACION` en historial, retira la fila de la grilla y despliega `dlgRechazoExitoso`. |
| `btnCancelarRechazo` | Botón de Cancelación del Modal | Sí | Rotulado **`Cancel`** (`onClick`). | Descarta cualquier texto ingresado y cierra `mdlMotivoRechazo` sin rechazar el expediente ni alterar la grilla. |
| `dlgRechazoExitoso` | Diálogo Modal de Éxito | Sí | Confirma el rechazo exitoso de la cotización (`MSG-FIJ-848`). | Literal AS-IS corroborado: título **`Operación éxitosa.`**, subtítulo **`Se actualizo correctamente!`**. **Estandarización TO-BE:** corregir ortografía a **`Operación Exitosa`**, incluir explícitamente el código **`ITEM PLAN`** rechazado y la acción de rechazo ejecutada, con botón `btnOkRechazo` (**`OK`**). Al confirmar, la fila permanece retirada de la grilla. |
| `spnProcesandoRechazo` / `tstNotificacionAlerta` | Indicador de Carga y Toast | No | Feedback de carga y despliegue de alertas operativas o de seguridad. | Evita envíos duplicados durante la transacción y despliega `MSG-FIJ-845` (motivo vacío), `MSG-FIJ-841` (sesión expirada) o `MSG-FIJ-842` (acceso denegado). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 16 Perfiles Operativos TDP SSOT)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `VALIDAR COTIZACION`, la facultad de rechazar definitivamente una cotización está reservada **exclusivamente a los perfiles operativos internos de Integratel (TDP)** autorizados con el scope `fija:validar_cotizacion_red:write` (**0 perfiles EECC** y **excluyendo perfiles de auditoría de solo lectura**):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones en Rechazo |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Desestima definitivamente cotizaciones inviables de despliegue de apagados consignando motivo obligatorio. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta el rechazo formal de cotizaciones de despliegue de redes retirándolas de validación. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Rechaza cotizaciones de red inviables registrando el sustento auditable en historial. |
| `129` | **`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Cierra definitivamente cotizaciones inviables de infraestructura vertical con justificación obligatoria. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Gestiona rechazos territoriales dejando traza `RECHAZO DE COTIZACION` en `Consulta Cotización Red`. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Brinda soporte operativo ejecutando rechazos autorizados ante inviabilidad documental o técnica. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisa y dictamina el rechazo definitivo de cotizaciones dentro del ámbito de su jefatura. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Dictamina el rechazo operativo definitivo de propuestas de Planta Externa inviables. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Desestima cotizaciones con inviabilidad económica MO/MAT debidamente sustentada. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Rechaza cotizaciones inviables de Planta Externa / HFC saneando la cola pendiente. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta el rechazo definitivo de cotizaciones O&M en jurisdicción Centro Lima. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta el rechazo definitivo de cotizaciones O&M en jurisdicción Nororiente. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisa y autoriza rechazos definitivos en la cartera O&M bajo su responsabilidad. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:validar_cotizacion_red:write` | Rechaza cotizaciones inviables de proyectos de planificación, accesos y transporte. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta rechazos transversales de soporte operativo en la bandeja de validación. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:validar_cotizacion_red:write` *(bajo habilitación operativa controlada)* / `fija:admin:soporte` | Soporte técnico integral del módulo; ejecuta rechazo únicamente cuando dispone de habilitación operativa de escritura. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusión Total de Empresas Colaboradoras (`RN-GLO-001`):** La Empresa Colaboradora (EECC) que formula y remite la cotización desde `REGISTRAR COTIZACIÓN` **no tiene acceso** a `VALIDAR COTIZACION` ni al control `btnRechazarCotizacion`. La EECC únicamente puede consultar posteriormente el resultado `CANCELAR COTIZACION` y el motivo en `Consulta Cotización Red`; cualquier intento directo de invocar el rechazo es bloqueado con `MSG-FIJ-842`.
* **Separación entre Operación y Auditoría SoD:** El perfil **`SEGOPE_SOD_ANALISTA`** (`ID 161`, scope `fija:sod_validar_cotizacion:audit`) dispone de visibilidad de consulta y descarga de evidencias para auditar el cumplimiento SoD, pero **permanece estrictamente impedido de ejecutar rechazos** (`btnRechazarCotizacion` deshabilitado y bloqueado con `MSG-FIJ-842`).
* **Integridad de Autoría y Trazabilidad Forense (`RN-GLO-002`):** El asiento `RECHAZO DE COTIZACION` registra de forma inmutable al Gestor TDP que dicta el rechazo y su justificación literal, manteniendo inalterados `USUARIO ENVIO` y `FECHA ENVIO` de la Empresa Colaboradora que remitió originalmente la cotización.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica y Comportamiento Funcional | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo Gestores TDP con sesión vigente, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_red:write` pueden rechazar cotizaciones. Cualquier cuenta EECC o de solo lectura es bloqueada con `MSG-FIJ-842`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Asiento Inmutable de `RECHAZO DE COTIZACION` | Registra de forma inmutable en `Historial de acciones` fecha/hora, Gestor TDP responsable y el motivo literal exacto del rechazo visibles en `Consulta Cotización Red`, preservando intactos `USUARIO ENVIO` y `FECHA ENVIO` de la EECC remitente. | Auditoría |
| `RN-FIJ-001` | Retiro Definitivo de Bandeja de Validación | Solo expedientes pendientes en `VALIDAR COTIZACION` admiten rechazo. Confirmada la acción, el `ItemPlan` se retira inmediatamente de la bandeja activa y queda cerrado definitivamente reflejándose como `CANCELAR COTIZACION` en `Consulta Cotización Red`. | Transición |
| `RN-VAL-03` | Justificación Obligatoria en Rechazo | Bloquea `Sí, rechazar!` si `txtMotivoRechazo` está vacío o contiene únicamente espacios en blanco, desplegando `MSG-FIJ-845`. Exige texto válido de hasta 500 caracteres. | Bloqueante |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial AS-IS Corroborado | Estandarización TO-BE / Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-841` | Seguridad | `"Su sesión ha expirado, ingrese nuevamente!!"` | Expiración de sesión al confirmar el rechazo; detiene el proceso y redirige a autenticación. |
| `MSG-FIJ-842` | Seguridad | `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."` | Intento de invocación por usuario EECC o perfil sin permiso de escritura (`fija:validar_cotizacion_red:write`). |
| `MSG-FIJ-845` | Validación | `"Debe ingresar un motivo."` | Bloqueo preventivo cuando el operador pulsa `Sí, rechazar!` dejando `txtMotivoRechazo` vacío o con solo espacios. |
| `MSG-FIJ-848` | Éxito | Título: `"Operación éxitosa."` — Cuerpo: `"Se actualizo correctamente!"` | **TO-BE Obligatorio:** Corregir ortografía a `"Operación Exitosa"` e incluir explícitamente el código **`ITEM PLAN`** rechazado y la acción de rechazo ejecutada. Retira inmediatamente la fila de la grilla. |
| `MSG-FIJ-086` | Error | `"Hubo un error al procesar el rechazo de la cotización."` | Fallo inesperado al confirmar el rechazo; preserva el estado previo del expediente sin retirarlo de la bandeja. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura de Modal y Captura de Justificación Obligatoria"]
        A(["🟢 Inicio: Gestor TDP determina inviabilidad en VALIDAR COTIZACION"]) --> B["Accionar btnRechazarCotizacion en columna ACCIONES"]
        B --> C["Desplegar mdlMotivoRechazo: Motivo de rechazo"]
        C --> D{"¿Acción del Gestor TDP en el modal?"}
        D -- "Cancel (btnCancelarRechazo)" --> D1(["🔴 Fin: Modal cerrado sin rechazar y fila intacta en grilla"])
        D -- "Sí, rechazar! (btnConfirmarRechazar)" --> E{"¿txtMotivoRechazo con texto válido (1..500 car.)?"}
        E -- "No (vacío o solo espacios)" --> E1["Bloquear envío y mostrar MSG-FIJ-845: Debe ingresar un motivo."]
        E1 --> C
    end

    subgraph S2 ["2. Validación de Seguridad y Cierre Definitivo"]
        E -- "Sí" --> F["Activar spnProcesandoRechazo y validar perfil TDP autorizado"]
        F --> G{"¿Sesión activa y perfil TDP con permiso de escritura?"}
        G -- "No" --> G1(["🔴 Fin: Bloqueo MSG-FIJ-841 o MSG-FIJ-842"])
        G -- "Sí" --> H["Cerrar definitivamente la cotización y actualizar estado a CANCELAR COTIZACION"]
        H --> I["Registrar RECHAZO DE COTIZACION con motivo, fecha y Gestor TDP en Historial de acciones"]
    end

    subgraph S3 ["3. Confirmación TO-BE y Retiro de Fila"]
        I --> J["Mostrar dlgRechazoExitoso: Operación Exitosa con código ITEM PLAN (MSG-FIJ-848 TO-BE)"]
        J --> K["Gestor TDP pulsa btnOkRechazo (OK) -> Retiro inmediato de la fila de VALIDAR COTIZACION"]
        K --> L(["🔴 Fin: Cotización rechazada y auditable en Consulta Cotización Red"])
    end
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial en Grilla:** Cada fila pendiente en `VALIDAR COTIZACION` presenta en la columna `ACCIONES` el control `btnRechazarCotizacion` (junto con las opciones de devolución y aprobación), habilitado exclusivamente para los perfiles TDP con permiso de escritura.
* **Estado Modal `mdlMotivoRechazo` Abierto:** Al pulsar `btnRechazarCotizacion`, se despliega un diálogo modal centrado con el título literal `"Motivo de rechazo"`, el subtítulo `"Ingrese el motivo del rechazo para continuar."`, el área de texto `txtMotivoRechazo` con contador de hasta 500 caracteres y los botones `btnConfirmarRechazar` (`"Sí, rechazar!"`) y `btnCancelarRechazo` (`"Cancel"`).
* **Estado Error de Validación (`MSG-FIJ-845`):** Si el Gestor TDP acciona `"Sí, rechazar!"` sin ingresar texto o ingresando únicamente espacios en blanco, el formulario bloquea la transacción, enfoca `txtMotivoRechazo` y muestra `"Debe ingresar un motivo."` manteniendo abierto el modal.
* **Estado Procesando (`spnProcesandoRechazo`):** Al confirmar con una justificación válida, se activa el indicador de procesamiento y se deshabilitan acciones concurrentes para evitar envíos duplicados mientras el sistema persiste el rechazo.
* **Estado Confirmación Exitosa (`dlgRechazoExitoso`):** Completado el rechazo, se despliega el diálogo de confirmación con el indicador de éxito, el título corregido `"Operación Exitosa"`, el detalle TO-BE señalando explícitamente el código **`ITEM PLAN`** rechazado y la acción ejecutada, y el botón `btnOkRechazo` (`"OK"`). La fila desaparece inmediatamente de la grilla de fondo conservando los filtros vigentes.
* **Estado Cancelación o Bloqueo de Seguridad:** Al accionar `"Cancel"`, el modal se cierra descartando el texto ingresado y manteniendo el expediente intacto en la bandeja. Ante expiración de sesión (`MSG-FIJ-841`) o intento no autorizado (`MSG-FIJ-842`), se presenta la notificación en `tstNotificacionAlerta` sin modificar la cotización.

---

## 7. Escenarios Operativos de Referencia

1. **Rechazo Exitoso con Motivo Obligatorio y Retiro Inmediato de Fila (Caso Real Corroborado):** El Gestor TDP revisa el `ItemPlan` `25-1365196657` (`PLAN MONETIZACION 2025`, `MONTO MO = 1,849.03`, `MONTO MAT = 113.04`, `MONTO TOTAL = 1,962.07`, `JEFATURA = LIMA`, `REGION = LIMA`, `ESTADO PLAN = Pre Registro`, enviado por `cgutierrez3` el `05/01/2026`), pulsa `btnRechazarCotizacion`, registra el sustento en `txtMotivoRechazo` (ej. `"pruebas dev"` o justificación de inviabilidad técnica/económica) y confirma `"Sí, rechazar!"`. El sistema muestra `dlgRechazoExitoso` (`"Operación Exitosa"`, estandarizado en TO-BE con el código `25-1365196657` y la confirmación del rechazo) y retira inmediatamente la fila `25-1365196657` de la grilla de `VALIDAR COTIZACION` (pasando `25-1384212582` al primer lugar), quedando registrado como rechazado (`CANCELAR COTIZACION` / `RECHAZO DE COTIZACION`) con el motivo exacto en `Consulta Cotización Red`.
2. **Bloqueo por Justificación Vacía o Solo Espacios:** El Gestor TDP abre `mdlMotivoRechazo`, deja vacío `txtMotivoRechazo` (o ingresa únicamente espacios en blanco) y pulsa `"Sí, rechazar!"`. El sistema impide el rechazo mostrando `MSG-FIJ-845` (`"Debe ingresar un motivo."`) y mantiene abierto el modal.
3. **Cancelación sin Impacto en la Bandeja:** El Gestor TDP escribe un motivo parcial en `txtMotivoRechazo` y pulsa `"Cancel"`. El modal se cierra descartando el texto y la fila `25-1365196657` continúa pendiente en `VALIDAR COTIZACION`.
4. **Bloqueo de Seguridad para EECC o Auditoría SoD:** Un usuario de Empresa Colaboradora o un perfil TDP de auditoría de solo lectura intenta invocar el rechazo; el sistema bloquea la operación con `MSG-FIJ-842` sin alterar el expediente.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-307 @cotizacion @validar_cotizacion_red
Característica: Rechazo de Cotización con Motivo Obligatorio y Confirmación Estandarizada en Validar Cotización Red
  Como Gestor de Integratel (TDP) autorizado en VALIDAR COTIZACION
  Quiero rechazar definitivamente una cotización inviable ingresando obligatoriamente el motivo del rechazo
  Para desestimarla con sustento auditable en Consulta Cotización Red y sanear la cola pendiente de validación

  @smoke @happy_path
  Escenario: Rechazo exitoso de cotización con motivo obligatorio y confirmación estandarizada TO-BE
    Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION"
    Cuando acciona "btnRechazarCotizacion", ingresa la justificación en "txtMotivoRechazo" y pulsa "btnConfirmarRechazar" ("Sí, rechazar!")
    Entonces se muestra "dlgRechazoExitoso" ("Operación Exitosa") indicando el código de ItemPlan y la acción de rechazo (TO-BE)
    Y al pulsar "OK" el expediente se retira de "VALIDAR COTIZACION" y queda reflejado como rechazado ("CANCELAR COTIZACION" / "RECHAZO DE COTIZACION") con el motivo en "Consulta Cotización Red".

  @negative @validation
  Escenario: Bloqueo de rechazo cuando el campo de motivo se deja vacío o con solo espacios
    Dado que el Gestor TDP abrió "mdlMotivoRechazo"
    Cuando deja vacío o con solo espacios "txtMotivoRechazo" y pulsa "btnConfirmarRechazar" ("Sí, rechazar!")
    Entonces el sistema bloquea la transacción y despliega "MSG-FIJ-845": "Debe ingresar un motivo."

  @negative @business_rule
  Escenario: Bloqueo de rechazo ante intento de invocación por usuario EECC o perfil sin permiso de escritura
    Dado que un usuario EECC o un perfil TDP de auditoría de solo lectura intenta invocar el rechazo de validación
    Cuando el sistema verifica el perfil autorizado del solicitante
    Entonces rechaza la operación desplegando "MSG-FIJ-842" sin rechazar el expediente.

  @alternative @cancel
  Escenario: Cancelación del modal Motivo de rechazo preservando el expediente en validación
    Dado que el Gestor TDP digitó un texto parcial en "txtMotivoRechazo"
    Cuando pulsa "btnCancelarRechazo" ("Cancel")
    Entonces el modal se cierra descartando el texto sin rechazar la cotización y mantiene la fila pendiente en "VALIDAR COTIZACION".
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal `Motivo de rechazo` (`mdlMotivoRechazo`) sobre `25-1365196657`
![Modal Motivo de rechazo en VALIDAR COTIZACION](assets/Motivo%20de%20rechazo.png)

### 9.2 Diálogo de Confirmación Exitosa (`dlgRechazoExitoso`) y Retiro Inmediato de la Fila `25-1365196657`
![Mensaje de confirmación de rechazo exitoso y retiro de fila](assets/Mensaje%20de%20confirmaci%C3%B3n.png)

* **Hallazgos Corroborados en las 2 Capturas Reales:**
  * **Modal de captura de motivo:** Corrobora el título literal `"Motivo de rechazo"`, el subtítulo `"Ingrese el motivo del rechazo para continuar."`, el área de texto editable (`pruebas dev`) y los controles `"Si, rechazar!"` y `"Cancel"` sobre la fila `25-1365196657` (`PLAN MONETIZACION 2025`, `MONTO MO = 1,849.03`, `MONTO MAT = 113.04`, `MONTO TOTAL = 1,962.07`, `JEFATURA = LIMA`, `REGION = LIMA`, `ESTADO PLAN = Pre Registro`, `FECHA ENVIO. = 05/01/2026`, `USUARIO ENVIO. = cgutierrez3`). En TO-BE se normaliza la tilde en el botón de confirmación (`"Sí, rechazar!"`).
  * **Confirmación de éxito y retiro inmediato de fila:** Corrobora el diálogo AS-IS `"Operación éxitosa."` / `"Se actualizo correctamente!"` con botón `"OK"`, así como el retiro inmediato de la fila `25-1365196657` en la grilla de fondo (pasando `25-1384212582` al primer lugar). En TO-BE se corrige la ortografía a `"Operación Exitosa"` y se incluye explícitamente el código `ITEM PLAN` rechazado y la acción ejecutada.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:**
  * `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC / ABAC).
  * `HU-FIJ-042` (Consulta exclusiva TDP, 4 filtros en cascada y grilla de 14 columnas en `VALIDAR COTIZACION`).
  * `HU-FIJ-304` (Revisión y descarga de evidencias adjuntas desde la columna `EVIDENCIA`).
* **Historias Relacionadas (Hermanas y Downstream):**
  * Hermanas de dictamen en `VALIDAR COTIZACION`: `HU-FIJ-305` (Aprobación irreversible con validación CAPEX/OPEX y solicitud OC por `MONTO MO`) y `HU-FIJ-306` (Devolución como rollback hacia `REGISTRAR COTIZACIÓN`).
  * Seguimiento e Historial: `HU-FIJ-039` y `HU-FIJ-299` (`Consulta Cotización Red` e `Historial de acciones` bajo situación `CANCELAR COTIZACION` / `RECHAZO DE COTIZACION`).
* **Flujos de Proceso:** [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md) y [subflujo_05_rechazo_definitivo_cancelacion_obra.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Exclusividad TDP documentada con los 16 perfiles operativos TDP SSOT, excluyendo EECC y auditoría SoD de solo lectura (`RN-GLO-001`).
- [x] Obligatoriedad de motivo de rechazo (no vacío / sin solo espacios, máx. 500 caracteres) con mensaje oficial `MSG-FIJ-845` (`RN-VAL-03`).
- [x] Cierre definitivo con retiro inmediato de `VALIDAR COTIZACION` y asiento inmutable `RECHAZO DE COTIZACION` / `CANCELAR COTIZACION` en `Historial de acciones` (`RN-FIJ-001`, `RN-GLO-002`).
- [x] Estandarización TO-BE de literales ortográficos y confirmación final incluyendo el código `ITEM PLAN` rechazado y la acción ejecutada (`MSG-FIJ-848`).
- [x] Cero referencias a entidades físicas de base de datos, implementación técnica, código legacy ni colores o estética visual de interfaz.
- [x] Cero rutas absolutas; las 2 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-307` basada en `HU-FIJ-307-input.md`, flujo `FL-FIJ-RT-VALCOTI` y las 2 evidencias visuales corroboradas (`Motivo de rechazo.png`, `Mensaje de confirmación.png`). |
