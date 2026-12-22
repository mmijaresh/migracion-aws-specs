---
id: "HU-FIJ-306"
title: "Especificación Funcional: Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red"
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
  - "RN-VAL-01"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-306 — Especificación Funcional: Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `VALIDAR COTIZACION`  
> **Flujo Origen:** [`FL-FIJ-RT-VALCOTI`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-306.md](HU-FIJ-306.md) | [HU-FIJ-306-tecnica.md](HU-FIJ-306-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado en el módulo `VALIDAR COTIZACION` (cualquiera de los 16 perfiles operativos TDP del catálogo oficial, excluyendo Empresas Colaboradoras y perfiles de auditoría de solo lectura),
* **Quiero:** Accionar el control de devolución (`btnDevolverCotizacion`) en la columna `ACCIONES`, ingresar obligatoriamente el motivo de observación en el modal `Motivo de devolución` (`"Ingrese el motivo de la devolución para continuar."`), confirmar con `Sí, devolver!` visualizando el indicador de espera `ESPERE POR FAVOR...` y el diálogo de confirmación `Operación Exitosa` (estandarizado en TO-BE con el código `ITEM PLAN` y la acción de devolución) para retornar la cotización a `REGISTRAR COTIZACIÓN` como un rollback controlado hacia la Empresa Colaboradora (EECC),
* **Para:** Devolver ágilmente cotizaciones con observaciones técnicas o económicas subsanables sin cancelar la obra, dejando constancia auditable del motivo bajo estado `DEVUELTO` en el `Historial de acciones` de `Consulta Cotización Red` para que la EECC las subsane y reenvíe.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

Una vez que el Gestor de Integratel (TDP) ubica el expediente en la bandeja `VALIDAR COTIZACION` (`HU-FIJ-042`) y audita los sustentos documentales adjuntos remitidos por la Empresa Colaboradora (`HU-FIJ-304`), pueden detectarse observaciones subsanables en los metrados, costos cotizados o documentación de respaldo. En estos casos, la acción **Devolver cotización** opera como un **rollback controlado**: retira el expediente de `VALIDAR COTIZACION`, devuelve su custodia operativa a la bandeja `REGISTRAR COTIZACIÓN` de la Empresa Colaboradora sin cancelar el `ItemPlan` y deja trazabilidad inmutable del sustento bajo estado **`DEVUELTO`** en el `Historial de acciones` de `Consulta Cotización Red`.

* **Flujo Previo y Posterior de la Operación:**
  * **Paso previo:** El Gestor TDP consultó la cartera pendiente (`HU-FIJ-042`) y revisó la evidencia adjunta (`HU-FIJ-304`), identificando observaciones técnicas o económicas que requieren corrección por parte de la EECC.
  * **Efecto inmediato tras confirmar `Sí, devolver!`:**
    1. Se despliega el indicador de espera **`ESPERE POR FAVOR...`** bloqueando envíos duplicados mientras se procesa la devolución.
    2. El sistema ejecuta el rollback retornando el `ItemPlan` a la bandeja **`REGISTRAR COTIZACIÓN`** (`HU-FIJ-040`) bajo custodia de la EECC, manteniendo la obra activa en `Pre Registro` (sin cancelarla).
    3. Asienta el evento **`DEVOLUCION DE COTIZACION`** con estado **`DEVUELTO`**, fecha/hora, usuario Gestor TDP y motivo literal exacto en el `Historial de acciones` de `Consulta Cotización Red` (`HU-FIJ-303` / `HU-FIJ-299`), sin contaminar la regla TO-BE de autoría `USUARIO COTIZACION` cuando la EECC reenvíe la propuesta subsanada.
    4. Despliega el diálogo de confirmación **`Operación Exitosa`** (TO-BE con código `ITEM PLAN` y detalle de devolución) y, al pulsar **`OK`**, retira inmediatamente la fila de la grilla de `VALIDAR COTIZACION`.
  * **Paso posterior:** La EECC visualiza nuevamente el `ItemPlan` en `REGISTRAR COTIZACIÓN` (`HU-FIJ-040`), consulta el motivo exacto en `Historial de acciones` (`HU-FIJ-303` / `HU-FIJ-299`), actualiza su cotización (`HU-FIJ-300`) y la reenvía formalmente a validación (`HU-FIJ-302`).
* **Dentro del Alcance:**
  * Control de devolución `btnDevolverCotizacion` en la columna `ACCIONES`.
  * Modal `mdlMotivoDevolucion` con formulario reactivo `frmMotivoDevolucion`, área de texto obligatoria `txtMotivoDevolucion` (máx. 500 caracteres), botones `btnConfirmarDevolver` (`Sí, devolver!`) y `btnCancelarDevolucion` (`Cancel`).
  * Validación obligatoria de motivo no vacío ni compuesto únicamente por espacios (`RN-VAL-01`, `MSG-FIJ-845`).
  * Indicador de espera `spnEsperePorFavor` (`ESPERE POR FAVOR...`), diálogo de éxito estandarizado TO-BE `dlgDevolucionExitosa` (`MSG-FIJ-848`) con botón `btnOkDevolucion` (`OK`) y notificaciones `tstNotificacionAlerta`.
  * Rollback controlado hacia `REGISTRAR COTIZACIÓN`, retiro inmediato de la fila de la grilla y asiento inmutable `DEVOLUCION DE COTIZACION` / `DEVUELTO` en `Historial de acciones`.
* **Fuera del Alcance:**
  * La aprobación irreversible con control presupuestal CAPEX/OPEX y emisión de solicitud de Orden de Compra (`HU-FIJ-305`).
  * El rechazo definitivo de cotización con motivo obligatorio (`HU-FIJ-307`).
  * La consulta general de la bandeja (`HU-FIJ-042`) y la descarga de evidencias adjuntas (`HU-FIJ-304`).
  * La subsanación, actualización de partidas/evidencias y reenvío ejecutados posteriormente por la EECC en `REGISTRAR COTIZACIÓN` (`HU-FIJ-300` / `HU-FIJ-302`).

### 2.2 Matriz de Controles UI y Comportamiento de Pantalla

> **Estándar de Nomenclatura UI:** Todos los controles emplean la convención corporativa de prefijos funcionales (`btn`, `mdl`, `frm`, `txt`, `spn`, `dlg`, `tst`).

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `btnDevolverCotizacion` | Botón de Fila (Columna `ACCIONES`) | Sí | Inicia la devolución de la cotización seleccionada (`onClick`). | Visible y habilitado únicamente para los perfiles TDP con permiso de escritura en validación. Abre `mdlMotivoDevolucion` inicializando `frmMotivoDevolucion` limpio. |
| `mdlMotivoDevolucion` | Modal de Devolución | Sí | Contenedor para capturar obligatoriamente el sustento de la devolución. | Título literal AS-IS corroborado: **`Motivo de devolucion`** *(TO-BE normalizado: `Motivo de devolución`)*. Subtítulo literal AS-IS: **`Ingrese el motivo de la devolucion para continuar.`** *(TO-BE normalizado: `Ingrese el motivo de la devolución para continuar.`)*. |
| `frmMotivoDevolucion` | Formulario Reactivo | Sí | Agrupa `txtMotivoDevolucion` y valida obligatoriedad antes de enviar (`onSubmit`). | Impide el envío si el texto está vacío o contiene únicamente espacios en blanco, desplegando `MSG-FIJ-845`. |
| `txtMotivoDevolucion` | Área de Texto (`textarea`) | Sí | Campo obligatorio para redactar el sustento de la devolución (`onInput` / `onBlur`, ej. `pruebas dev`). | Obligatorio (`required`, sin solo espacios) con límite máximo de **500 caracteres** y contador interactivo de caracteres restantes. |
| `btnConfirmarDevolver` | Botón de Confirmación del Modal | Sí | Rotulado AS-IS **`Si, devolver!`** *(TO-BE: `Sí, devolver!`)* (`onClick`). | Valida `txtMotivoDevolucion`; si es válido activa `spnEsperePorFavor`, bloquea dobles clics, ejecuta el rollback a `REGISTRAR COTIZACIÓN`, registra `DEVUELTO` en historial, retira la fila de la grilla y despliega `dlgDevolucionExitosa`. |
| `btnCancelarDevolucion` | Botón de Cancelación del Modal | Sí | Rotulado **`Cancel`** (`onClick`). | Descarta cualquier texto ingresado y cierra `mdlMotivoDevolucion` sin ejecutar rollback ni modificar el expediente en la grilla. |
| `spnEsperePorFavor` | Pantalla Intermedia de Carga | Sí | Texto literal **`ESPERE POR FAVOR...`**. | Bloquea la interacción sobre el modal y la grilla mientras se procesa la devolución, evitando solicitudes duplicadas. |
| `dlgDevolucionExitosa` | Diálogo Modal de Éxito | Sí | Confirma el rollback exitoso hacia `REGISTRAR COTIZACIÓN` (`MSG-FIJ-848`). | Literal AS-IS corroborado: título **`Operación éxitosa.`**, subtítulo **`Se actualizo correctamente!`**. **Estandarización TO-BE:** título **`Operación Exitosa`**, cuerpo indicando explícitamente el código **`ITEM PLAN`** devuelto y la confirmación de retorno a `REGISTRAR COTIZACIÓN`, con botón `btnOkDevolucion` (**`OK`**). Al confirmar, la fila permanece retirada de la grilla. |
| `tstNotificacionAlerta` | Notificación Emergente (Toast) | No | Informa bloqueos de validación o seguridad operativa. | Despliega `MSG-FIJ-845` (motivo vacío), `MSG-FIJ-841` (sesión expirada) o `MSG-FIJ-842` (acceso denegado). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Exclusivo Integratel TDP — 16 Perfiles Operativos TDP SSOT)

Conforme al catálogo oficial de perfiles del dominio Red Fija para el módulo `VALIDAR COTIZACION`, la facultad de devolver una cotización hacia `REGISTRAR COTIZACIÓN` está reservada **exclusivamente a los perfiles operativos internos de Integratel (TDP)** autorizados con el scope `fija:validar_cotizacion_red:write` (**0 perfiles EECC** y **excluyendo perfiles de auditoría de solo lectura**):

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones en Devolución |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Devuelve cotizaciones con observaciones registrando el motivo obligatorio para subsanación de la EECC. |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija y Móvil | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta rollback controlado a `REGISTRAR COTIZACIÓN` sobre cotizaciones de despliegue de redes observadas. |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Solicita subsanación técnica/económica devolviendo cotizaciones de red con sustento auditable. |
| `129` | **`TERRITORIO_INGENIERIA_VERTICAL_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Devuelve cotizaciones de infraestructura vertical con observaciones para corrección de la EECC. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Gestiona devoluciones territoriales consignando el motivo en el historial del expediente. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Brinda soporte operativo devolviendo expedientes con inconsistencias de metrados o adjuntos. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisa y devuelve cotizaciones observadas dentro del ámbito de su jefatura. |
| `124` | **`TERRITORIO_PEX_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta devoluciones operativas de Planta Externa para reformulación por la contrata. |
| `150` | **`TERRITORIO_PEX_CERTIFICADOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Devuelve propuestas con discrepancias económicas MO/MAT o evidencia incompleta. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:validar_cotizacion_red:write` | Devuelve cotizaciones de Planta Externa / HFC que requieren ajuste operativo. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Devuelve cotizaciones O&M en jurisdicción Centro Lima para subsanación por la EECC. |
| `115` | **`OYM_NORORIENTE_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Devuelve cotizaciones O&M en jurisdicción Nororiente dejando constancia del motivo. |
| `121` | **`OYM_JEFE`** | Operación y Mantenimiento | Gestor TDP | `fija:validar_cotizacion_red:write` | Supervisa y ejecuta devoluciones en la cartera O&M bajo su responsabilidad. |
| `146` | **`PLANACCESOS_TRANSPORTE_GESTOR`** | Planificación y Accesos | Gestor TDP | `fija:validar_cotizacion_red:write` | Devuelve cotizaciones de proyectos de planificación, accesos y transporte con observaciones. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo, RPA y SoD | Gestor TDP | `fija:validar_cotizacion_red:write` | Ejecuta devoluciones transversales de soporte operativo en la bandeja de validación. |
| `149` | **`TI_SOPORTE`** | Soporte Operativo, RPA y SoD | Soporte TI (TDP) | `fija:validar_cotizacion_red:write` *(bajo habilitación operativa controlada)* / `fija:admin:soporte` | Soporte técnico integral del módulo; ejecuta dictamen de devolución únicamente cuando se habilita scope de escritura bajo autorización de soporte. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Exclusión Total de Empresas Colaboradoras (`RN-GLO-001`):** La Empresa Colaboradora (EECC) que formula y remite la cotización desde `REGISTRAR COTIZACIÓN` **no tiene acceso** a `VALIDAR COTIZACION` ni al control `btnDevolverCotizacion`. La EECC interviene únicamente como receptora del expediente devuelto para subsanar observaciones y reenviarlo; cualquier intento directo de invocar la devolución es bloqueado con `MSG-FIJ-842`.
* **Separación entre Operación y Auditoría SoD:** El perfil **`SEGOPE_SOD_ANALISTA`** (`ID 161`, scope `fija:sod_validar_cotizacion:audit`) posee visibilidad de consulta y descarga documental para auditar cumplimiento SoD, pero **permanece estrictamente impedido de ejecutar devoluciones** (`btnDevolverCotizacion` deshabilitado y bloqueado con `MSG-FIJ-842`).
* **Integridad de Autoría Dual en Reenvío (`RN-GLO-002`):** El asiento de devolución registra explícitamente al Gestor TDP que observa la cotización sin sobrescribir ni contaminar la trazabilidad TO-BE de autoría de la EECC (`USUARIO COTIZACION` / `USUARIO ENVIO`) cuando la contrata vuelva a enviar el expediente corregido.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica y Comportamiento Funcional | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Solo Gestores TDP con sesión vigente, atributo `custom:tipo_actor == "TDP"`, `custom:segmento == "FIJA"` y scope `fija:validar_cotizacion_red:write` pueden devolver cotizaciones. Cualquier cuenta EECC o de solo lectura es bloqueada con `MSG-FIJ-842`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Registro en `Historial de acciones` como `DEVUELTO` | Persiste de forma inmutable el evento `DEVOLUCION DE COTIZACION`, fecha/hora, Gestor TDP responsable y el motivo literal exacto bajo estado `DEVUELTO` visibles en `Consulta Cotización Red`, sin contaminar la regla TO-BE de `USUARIO COTIZACION` al reenviar la EECC. | Auditoría |
| `RN-FIJ-001` | Salida de `VALIDAR COTIZACION` y Retorno a `REGISTRAR COTIZACIÓN` | Solo expedientes pendientes en `VALIDAR COTIZACION` admiten devolución. Confirmada la acción, el `ItemPlan` se retira inmediatamente de la bandeja de validación y retorna a custodia EECC en `REGISTRAR COTIZACIÓN` sin cancelar la obra. | Transición |
| `RN-VAL-01` | Obligatoriedad de Motivo de Devolución | Impide confirmar `Sí, devolver!` si `txtMotivoDevolucion` está vacío o contiene únicamente espacios en blanco, desplegando `MSG-FIJ-845`. Exige texto válido de hasta 500 caracteres. | Bloqueante |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial AS-IS Corroborado | Estandarización TO-BE / Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-841` | Seguridad | `"Su sesión ha expirado, ingrese nuevamente!!"` | Expiración de sesión al confirmar la devolución; detiene el proceso y redirige a autenticación. |
| `MSG-FIJ-842` | Seguridad | `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."` | Intento de invocación por usuario EECC o perfil sin permiso de escritura (`fija:validar_cotizacion_red:write`). |
| `MSG-FIJ-845` | Validación | `"Debe ingresar un motivo."` | Bloqueo preventivo cuando el operador pulsa `Sí, devolver!` dejando `txtMotivoDevolucion` vacío o con solo espacios. |
| `MSG-FIJ-848` | Éxito | Título: `"Operación éxitosa."` — Cuerpo: `"Se actualizo correctamente!"` | **TO-BE Obligatorio:** Corregir ortografía a `"Operación Exitosa"` e incluir explícitamente el código **`ITEM PLAN`** devuelto y la referencia al retorno hacia `REGISTRAR COTIZACIÓN`. Retira la fila de la grilla. |
| *(Carga)* | Informativo | `"ESPERE POR FAVOR..."` | Pantalla intermedia de espera mientras se procesa el rollback en el servidor. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura de Modal y Captura de Motivo Obligatorio"]
        A(["🟢 Inicio: Gestor TDP detecta observaciones en VALIDAR COTIZACION"]) --> B["Accionar btnDevolverCotizacion en columna ACCIONES"]
        B --> C["Desplegar mdlMotivoDevolucion: Motivo de devolución"]
        C --> D{"¿Acción del Gestor TDP en el modal?"}
        D -- "Cancel (btnCancelarDevolucion)" --> D1(["🔴 Fin: Modal cerrado sin rollback y fila intacta en grilla"])
        D -- "Sí, devolver! (btnConfirmarDevolver)" --> E{"¿txtMotivoDevolucion con texto válido (1..500 car.)?"}
        E -- "No (vacío o solo espacios)" --> E1["Bloquear envío y mostrar MSG-FIJ-845: Debe ingresar un motivo."]
        E1 --> C
    end

    subgraph S2 ["2. Validación de Seguridad y Rollback Controlado"]
        E -- "Sí" --> F["Mostrar spnEsperePorFavor: ESPERE POR FAVOR..."]
        F --> G{"¿Sesión activa y perfil TDP con permiso de escritura?"}
        G -- "No" --> G1(["🔴 Fin: Bloqueo MSG-FIJ-841 o MSG-FIJ-842"])
        G -- "Sí" --> H["Ejecutar rollback: retornar ItemPlan a REGISTRAR COTIZACIÓN (custodia EECC) sin cancelar obra"]
        H --> I["Registrar DEVOLUCION DE COTIZACION y estado DEVUELTO con motivo en Historial de acciones"]
    end

    subgraph S3 ["3. Confirmación TO-BE y Retiro de Fila"]
        I --> J["Mostrar dlgDevolucionExitosa: Operación Exitosa con código ITEM PLAN (MSG-FIJ-848 TO-BE)"]
        J --> K["Gestor TDP pulsa btnOkDevolucion (OK) -> Retiro inmediato de la fila de VALIDAR COTIZACION"]
        K --> L(["🔴 Fin: Cotización en REGISTRAR COTIZACIÓN para subsanación de la EECC"])
    end
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial en Grilla:** Cada fila pendiente en `VALIDAR COTIZACION` exhibe en la columna `ACCIONES` el botón `btnDevolverCotizacion` (junto con las acciones de aprobación y rechazo), habilitado únicamente para los perfiles TDP con permiso de escritura.
* **Estado Modal `mdlMotivoDevolucion` Abierto:** Al pulsar `btnDevolverCotizacion`, se presenta un diálogo modal centrado con el título normalizado `"Motivo de devolución"`, el subtítulo `"Ingrese el motivo de la devolución para continuar."`, el área de texto `txtMotivoDevolucion` con contador de hasta 500 caracteres y los botones `btnConfirmarDevolver` (`"Sí, devolver!"`) y `btnCancelarDevolucion` (`"Cancel"`).
* **Estado Error de Validación (`MSG-FIJ-845`):** Si el Gestor TDP presiona `"Sí, devolver!"` dejando el campo vacío o solo con espacios en blanco, el formulario bloquea la transacción, enfoca el área de texto y presenta el mensaje `"Debe ingresar un motivo."` sin cerrar el modal.
* **Estado Procesando (`spnEsperePorFavor`):** Al confirmar con un motivo válido, se muestra el indicador de espera `"ESPERE POR FAVOR..."`, deshabilitando interacciones concurrentes y previniendo envíos duplicados mientras el backend ejecuta el rollback.
* **Estado Confirmación Exitosa (`dlgDevolucionExitosa`):** Finalizado el rollback, se muestra el indicador de confirmación exitosa con el título normalizado `"Operación Exitosa"`, el detalle TO-BE indicando explícitamente el código **`ITEM PLAN`** devuelto y su retorno a `REGISTRAR COTIZACIÓN`, y el botón `btnOkDevolucion` (`"OK"`). La fila desaparece inmediatamente de la grilla de fondo conservando los filtros activos.
* **Estado Cancelación o Bloqueo de Seguridad:** Al accionar `"Cancel"`, el modal se cierra descartando lo escrito y preservando la fila intacta. Ante expiración de sesión (`MSG-FIJ-841`) o intento no autorizado (`MSG-FIJ-842`), se despliega la alerta en `tstNotificacionAlerta` sin mutar el expediente.

---

## 7. Escenarios Operativos de Referencia

1. **Devolución Exitosa como Rollback a `REGISTRAR COTIZACIÓN` (Caso Real Corroborado):** El Gestor TDP revisa el `ItemPlan` `25-1112420249` (`PLAN MONETIZACION 2025`, `MONTO MO = 1,006.87`, `MONTO MAT = 56.40`, `MONTO TOTAL = 1,063.27`, enviado por `cgutierrez3` el `06/01/2026`), pulsa `btnDevolverCotizacion`, ingresa el sustento en `txtMotivoDevolucion` (ej. `"pruebas dev"` o detalle de observación técnica), pulsa `"Sí, devolver!"`, observa `"ESPERE POR FAVOR..."` y recibe `dlgDevolucionExitosa` (`"Operación Exitosa"`, estandarizado en TO-BE con el código `25-1112420249` y la confirmación de devolución). Al pulsar `"OK"`, la fila `25-1112420249` desaparece inmediatamente de la grilla de `VALIDAR COTIZACION`, queda disponible en `REGISTRAR COTIZACIÓN` para la EECC y figura como `DEVUELTO` con el motivo ingresado en `Historial de acciones` de `Consulta Cotización Red`.
2. **Bloqueo por Motivo Vacío o Solo Espacios:** El Gestor TDP abre `mdlMotivoDevolucion`, omite el sustento o digita únicamente espacios en blanco y pulsa `"Sí, devolver!"`. El sistema impide la devolución desplegando `MSG-FIJ-845` (`"Debe ingresar un motivo."`) y mantiene abierto el modal.
3. **Cancelación sin Impacto en la Bandeja:** El Gestor TDP escribe un texto parcial en `txtMotivoDevolucion` y decide abortar pulsando `"Cancel"`. El modal se cierra descartando el texto y la cotización permanece intacta en `VALIDAR COTIZACION`.
4. **Bloqueo de Seguridad para EECC o Auditoría SoD:** Un usuario EECC o un perfil TDP de solo lectura intenta accionar o invocar la devolución; el sistema bloquea la operación con `MSG-FIJ-842` sin ejecutar el rollback.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-306 @cotizacion @validar_cotizacion_red
Característica: Devolución de Cotización como Rollback a Registrar Cotización con Motivo Obligatorio en Validar Cotización Red
  Como Gestor de Integratel (TDP) autorizado en VALIDAR COTIZACION
  Quiero devolver una cotización observada ingresando obligatoriamente el motivo de devolución
  Para retornarla a REGISTRAR COTIZACIÓN sin cancelar la obra y dejar constancia auditable DEVUELTO en el historial

  @smoke @happy_path
  Escenario: Devolución exitosa como rollback a REGISTRAR COTIZACIÓN con registro DEVUELTO en historial
    Dado que un Gestor TDP visualiza un ItemPlan pendiente en "VALIDAR COTIZACION"
    Cuando acciona "btnDevolverCotizacion", ingresa un motivo válido en "txtMotivoDevolucion" y pulsa "btnConfirmarDevolver" ("Sí, devolver!")
    Entonces se muestra el indicador "ESPERE POR FAVOR..." y posteriormente "dlgDevolucionExitosa" ("Operación Exitosa") indicando el código de ItemPlan y la devolución hacia "REGISTRAR COTIZACIÓN" (TO-BE)
    Y al pulsar "OK" la fila desaparece de "VALIDAR COTIZACION", retorna a "REGISTRAR COTIZACIÓN" para subsanación de la EECC y queda registrada como "DEVUELTO" con el motivo en "Historial de acciones" de "Consulta Cotización Red".

  @negative @validation
  Escenario: Bloqueo de devolución cuando el motivo se deja vacío o con solo espacios
    Dado que el Gestor TDP abrió "mdlMotivoDevolucion"
    Cuando deja vacío o con solo espacios "txtMotivoDevolucion" y pulsa "btnConfirmarDevolver" ("Sí, devolver!")
    Entonces el sistema bloquea la transacción y despliega "MSG-FIJ-845": "Debe ingresar un motivo."

  @negative @business_rule
  Escenario: Bloqueo de devolución ante intento de invocación por usuario EECC o perfil sin permiso de escritura
    Dado que un usuario EECC o un perfil TDP de auditoría de solo lectura intenta invocar la devolución de validación
    Cuando el sistema verifica el perfil autorizado del solicitante
    Entonces rechaza la operación desplegando "MSG-FIJ-842" sin ejecutar rollback.

  @alternative @cancel
  Escenario: Cancelación del modal Motivo de devolución preservando el expediente en validación
    Dado que el Gestor TDP digitó un texto parcial en "txtMotivoDevolucion"
    Cuando pulsa "btnCancelarDevolucion" ("Cancel")
    Entonces el modal se cierra descartando el texto sin ejecutar rollback y mantiene la cotización pendiente en "VALIDAR COTIZACION".
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Modal `Motivo de devolución` (`mdlMotivoDevolucion`) sobre `25-1112420249`
![Modal Motivo de devolución en VALIDAR COTIZACION](assets/Motivo%20de%20devoluci%C3%B3n.png)

### 9.2 Diálogo de Confirmación Exitosa (`dlgDevolucionExitosa`) y Retiro Inmediato de la Fila `25-1112420249`
![Mensaje de confirmación de devolución exitosa y retiro de fila](assets/Mensaje%20de%20confirmaci%C3%B3n.png)

* **Hallazgos Corroborados en las 2 Capturas Reales:**
  * **Modal de captura de motivo:** Corrobora el título literal AS-IS `"Motivo de devolucion"`, el subtítulo `"Ingrese el motivo de la devolucion para continuar."`, el área de texto editable (`pruebas dev`) y los controles `"Si, devolver!"` y `"Cancel"` sobre la fila `25-1112420249` (`PLAN MONETIZACION 2025`, `MONTO MO = 1,006.87`, `MONTO MAT = 56.40`, `MONTO TOTAL = 1,063.27`, `USUARIO ENVIO. = cgutierrez3`, `FECHA ENVIO. = 06/01/2026`). En TO-BE se normaliza la ortografía con tildes y signos de apertura.
  * **Confirmación de éxito y retiro inmediato de fila:** Corrobora el diálogo AS-IS `"Operación éxitosa."` / `"Se actualizo correctamente!"` con botón `"OK"`, así como el retiro inmediato de la fila `25-1112420249` en la grilla de fondo (pasando `25-1365196657` al primer lugar). En TO-BE se corrige la ortografía a `"Operación Exitosa"` y se incluye explícitamente el código `ITEM PLAN` devuelto y la confirmación de retorno a `REGISTRAR COTIZACIÓN`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:**
  * `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC / ABAC).
  * `HU-FIJ-042` (Consulta exclusiva TDP, 4 filtros en cascada y grilla de 14 columnas en `VALIDAR COTIZACION`).
  * `HU-FIJ-304` (Revisión y descarga de evidencias adjuntas desde la columna `EVIDENCIA`).
* **Historias Relacionadas (Hermanas y Downstream):**
  * Hermanas de dictamen en `VALIDAR COTIZACION`: `HU-FIJ-305` (Aprobación irreversible con validación CAPEX/OPEX y solicitud OC por `MONTO MO`) y `HU-FIJ-307` (Rechazo de cotización con motivo obligatorio).
  * Ciclo de subsanación EECC en `REGISTRAR COTIZACIÓN`: `HU-FIJ-040` (Bandeja `REGISTRAR COTIZACIÓN`), `HU-FIJ-300` (Actualización de cotización y evidencias) y `HU-FIJ-302` (Reenvío a validación).
  * Seguimiento e Historial: `HU-FIJ-039`, `HU-FIJ-299` y `HU-FIJ-303` (`Consulta Cotización Red` e `Historial de acciones`).
* **Flujos de Proceso:** [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md) y [subflujo_04_devolucion_cotizacion_subsanacion_eecc.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Exclusividad TDP documentada con los 16 perfiles operativos TDP SSOT, excluyendo EECC y auditoría SoD de solo lectura (`RN-GLO-001`).
- [x] Obligatoriedad de motivo de devolución (no vacío / sin solo espacios, máx. 500 caracteres) con mensaje oficial `MSG-FIJ-845` (`RN-VAL-01`).
- [x] Comportamiento de rollback controlado hacia `REGISTRAR COTIZACIÓN` sin cancelar la obra y trazabilidad `DEVUELTO` en `Historial de acciones` (`RN-FIJ-001`, `RN-GLO-002`).
- [x] Estandarización TO-BE de literales ortográficos y mensaje de confirmación con código `ITEM PLAN` (`MSG-FIJ-848`).
- [x] Cero referencias a entidades físicas de base de datos, implementación técnica, código legacy ni colores/estética visual de interfaz.
- [x] Cero rutas absolutas; las 2 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-306` basada en `HU-FIJ-306-input.md`, flujo `FL-FIJ-RT-VALCOTI` y las 2 evidencias visuales corroboradas (`Motivo de devolución.png`, `Mensaje de confirmación.png`). |
