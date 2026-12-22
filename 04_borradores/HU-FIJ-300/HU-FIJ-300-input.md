---
id: "HU-FIJ-300"
title: "Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización"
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
  - "RN-COT-01"
  - "RN-COT-03"
  - "RN-COT-04"
legacy_reference:
  route: "/reCoti"
  permission_db_id: 114
  endpoint: "controllers/cf_cotizacion/C_registrar_cotizacion.php::insertEviCoti"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "Critical"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-300`  
> **Flujo Origen:** `FL-FIJ-RT-RECOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-300` (✅ Entregado)
* **Título de la Historia:** Registro de Cotización Obligatoria por Partidas (TO-BE), Carga Dropzone y Evento COTIZADO en Registrar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Registro Cotización Red (`REGISTRAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`, tras derivación en Etapa 2) y Gestor de Integratel (TDP) (solo antes de derivar en Etapa 1) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Abrir desde la acción de edición de la columna `ACCIÓN` el modal titulado `Itemplan [CÓDIGO_ITEMPLAN]`, visualizar los importes `MONTO MO` y `MONTO MAT` jalados automáticamente en modo bloqueado desde las partidas registradas previamente en el ItemPlan (**regla obligatoria TO-BE** que elimina la digitación manual directa), adjuntar el archivo de evidencia mediante la zona Dropzone (con previsualización de tamaño/nombre, opción de remoción antes de guardar, sin caracteres especiales y hasta `40 MB`) y pulsar `Guardar` para actualizar `MONTO MO`, `MONTO MAT` y `TOTAL`, cambiar `SITUACIÓN.` a `CON EVIDENCIA`, habilitar el botón de envío en `ENVIAR` y registrar obligatoriamente el evento **`COTIZADO`** en `"Historial de acciones"` (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar que el 100% de las cotizaciones de Red Fija se sustenten en partidas valorizadas y evidencia documental íntegra, cerrando además la brecha AS-IS de ausencia de trazabilidad histórica al guardar la cotización (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Empresa Colaboradora (EECC):** `TERRITORIO_INGENIERIA_CONTRATAS` (cuando el ItemPlan ya fue derivado a su contrata).
  * **Integratel (TDP — 14 perfiles):** únicamente sobre obras en Etapa 1 que aún no hayan sido derivadas a la EECC.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:eecc_registro_cotizacion_red:write` (EECC) o `fija:registro_cotizacion_red:write` (TDP).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor`, `custom:eecc_id` (coincidente con la contrata asignada al ItemPlan para usuarios EECC) y titularidad activa de custodia (Etapa 1 para TDP; Etapas 2 y 3 para EECC).
* **Comportamiento en Frontend (Angular 18+):** En el modelo TO-BE, `txtMontoMo` y `txtMontoMat` se renderizan en solo lectura / bloqueados mostrando los montos calculados desde las partidas del ItemPlan; `fupEvidenciaDropzone` valida en caliente nombre sanitizado (`^[a-zA-Z0-9._-]+$`) y peso `<= 40 MB`; `btnGuardarCotizacion` exige montos calculados válidos (`> 0`) y archivo adjunto.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/cotizaciones-red/{itemplan}/cotizar` protegido con `@PreAuthorize`, recalcula en servidor `MONTO MO` y `MONTO MAT` desde las partidas vigentes del ItemPlan (ignorando intentos de inyección manual), valida nombre y tamaño `<= 40 MB`, persiste el binario en S3, cambia `SITUACIÓN` a `CON EVIDENCIA` y **asienta el evento `COTIZADO` en el historial de acciones** (`RN-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el sistema actual (AS-IS), la mayoría de subproyectos de Planta Externa nacían permitiendo digitar manualmente `MONTO MO` y `MONTO MAT` (como se observa con `123` y `321` en el modal As-Is), mientras que solo los subproyectos adecuados por partidas bloqueaban ambos campos en `0.00` hasta registrar las partidas dentro del ItemPlan (ej. `26-6127361412`). Adicionalmente, en AS-IS al pulsar `Guardar` en Etapa 3 no se dejaba registro en `"Historial de acciones"`, y **una vez que el ItemPlan se cotiza y se envía (`ENVIAR`), el registro desaparece de la bandeja `/reCoti`**, por lo que ya no existe opción de ver el cambio de movimiento en el `Historial de acciones` de `/reCoti`, pudiendo visualizarse dicha trazabilidad **únicamente desde el módulo *Consulta Cotización Red*** (`/bandejaCotizacionRed`, `HU-FIJ-299`). En el modelo objetivo (**TO-BE**), **todos los subproyectos cotizan obligatoriamente por partidas** (eliminando la digitación manual libre) y el guardado en Etapa 3 asienta obligatoriamente el evento **`COTIZADO`** en la bitácora (visible en `/reCoti` mientras permanece en Etapa 3 y de forma permanente en *Consulta Cotización Red* tras su envío). (✅ Entregado)
* **Paso previo en la operación:** La EECC (en Etapa 2 tras derivación desde `HU-FIJ-301`, o tras devolución desde *Validar Cotización Red*) registra las partidas dentro del ItemPlan y luego pulsa la acción de edición (`btnEditarCotizacion`) en la grilla de `REGISTRAR COTIZACION` (`HU-FIJ-040`). (✅ Entregado)
* **Paso posterior en la operación:** Al guardar exitosamente, la fila permanece en `/reCoti` mostrando `MONTO MO`, `MONTO MAT`, `TOTAL` con 2 decimales (ej. `123.00`, `321.00`, `444.00`), `SITUACIÓN. = CON EVIDENCIA`, mantiene la edición en `ACCIÓN` y habilita el botón en `ENVIAR` para que la EECC ejecute el envío formal a validación (`HU-FIJ-302`). Una vez enviado en `HU-FIJ-302`, el ItemPlan sale de `/reCoti` y su trazabilidad de movimientos se consulta exclusivamente desde *Consulta Cotización Red* (`HU-FIJ-299`). (✅ Entregado)
* **Premisas de Estado:**
  * El ItemPlan debe encontrarse en `Pre Registro` bajo custodia del actor que abre el modal (Etapa 1 para TDP; Etapas 2/3 para EECC).
  * Las partidas deben estar registradas en el ItemPlan para que el modal jale `MONTO MO` y `MONTO MAT` en campos bloqueados (`RN-COT-03`).
  * Archivo adjunto `<= 40 MB` sin caracteres especiales en su nombre (`RN-COT-04`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La consulta general de la grilla de 16 columnas (`HU-FIJ-040`).
  * La derivación a EECC (`HU-FIJ-301`), el envío formal a *Validar Cotización Red* (`HU-FIJ-302`) y la consulta del historial posterior al envío (realizada en *Consulta Cotización Red*, `HU-FIJ-299`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Modal de Registro de Cotización | [Modal Cotización.png](assets/Modal%20Cotizaci%C3%B3n.png) | Corrobora el encabezado literal As-Is `Itemplan 26-1111313275` (sin dos puntos `:`) con botón de cierre `X`, campos `MONTO MO` y `MONTO MAT` (editables en As-Is, bloqueados por partidas en To-Be), tarjeta de archivo cargado en Dropzone con peso (`3.6 MB`), nombre (`Expediente d...`) y control `X` para remover/reemplazar antes de guardar, nota literal As-Is `* Por favor, asegurese de que el nombre del archivo no contenga caracteres especiales..` y botón `Guardar`. |
| Resultado Post-Guardado (Etapa 3) | [Boton enviar cotización.png](assets/Boton%20enviar%20cotizaci%C3%B3n.png) | Corrobora el estado de la fila `26-1111313275` tras pulsar `Guardar`: habilitación del botón en `ENVIAR`, permanencia de la acción de edición en `ACCIÓN`, actualización de `MONTO MO` (`123.00`), `MONTO MAT` (`321.00`) y `TOTAL` (`444.00`), pie `Mostrando 1 de 1 de un total de 1 registros` y leyenda al pie de la vista `Tamaño Máximo por un archivo 40 MB`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `fup`, `spn`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlRegistrarCotizacion` | Ventana Modal | Sí | Se abre desde `btnEditarCotizacion` en la columna `ACCIÓN`. | Encabezado literal As-Is **`Itemplan [CÓDIGO_ITEMPLAN]`** (ej. `Itemplan 26-1111313275`, sin dos puntos `:`) y control de cierre `btnCerrarModal` (`X`). | ✅ Entregado |
| `lblEncabezadoItemplan` | Etiqueta Cabecera | Sí | Muestra `Itemplan [CÓDIGO_ITEMPLAN]` (ej. `Itemplan 26-1111313275`). | Solo lectura; identifica sin ambigüedad la obra cotizada. | ✅ Entregado |
| `frmRegistrarCotizacion` | Formulario Reactivo | Sí | Agrupa montos jalados por partidas, Dropzone y botón `Guardar` (`onSubmit`). | Bloquea el envío si los montos jalados suman `0.00` o si falta evidencia válida. | ✅ Entregado |
| `txtMontoMo` | Campo Numérico Bloqueado (TO-BE) | Sí | Campo `MONTO MO`. | **TO-BE obligatorio por partidas (`RN-COT-03`):** bloqueado/solo lectura (inicia en `0.00` hasta cargar partidas en el ItemPlan y jala automáticamente el importe calculado; en As-Is permitía digitación manual en subproyectos no adecuados). | ✅ Entregado |
| `txtMontoMat` | Campo Numérico Bloqueado (TO-BE) | Sí | Campo `MONTO MAT`. | **TO-BE obligatorio por partidas (`RN-COT-03`):** bloqueado/solo lectura; jala automáticamente el importe calculado desde las partidas del ItemPlan. | ✅ Entregado |
| `fupEvidenciaDropzone` | Zona Dropzone de Carga | Sí | Zona de carga de evidencia (`onFileDrop` / `onFileSelect`). | Muestra tarjeta de previsualización del archivo adjunto con tamaño (ej. `3.6 MB`) y nombre (`Expediente d...`). Nota literal As-Is al pie del Dropzone: **`* Por favor, asegurese de que el nombre del archivo no contenga caracteres especiales..`** *(en To-Be normalizar a `* Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales.`)*. Leyenda fija al pie de la vista: **`Tamaño Máximo por un archivo 40 MB`**. Valida regex `^[a-zA-Z0-9._-]+$` (`MSG-FIJ-087`) y peso `<= 40 MB` (`MSG-FIJ-088`). | ✅ Entregado |
| `btnRemoverArchivoDropzone` | Botón de Remoción en Dropzone | No | Control **`X`** sobre la tarjeta del archivo cargado (`onClick`). | Permite retirar y reemplazar el archivo adjunto en el Dropzone antes de pulsar `Guardar`. | ✅ Entregado |
| `btnGuardarCotizacion` | Botón de Guardado | Sí | Rotulado **`Guardar`** (`onClick`). | Muestra `spnGuardandoCotizacion`, persiste montos/evidencia, actualiza `MONTO MO`, `MONTO MAT` y `TOTAL` (2 decimales), conmuta `SITUACIÓN.` a `CON EVIDENCIA`, registra evento **`COTIZADO`** en historial (TO-BE), cierra modal y habilita el botón en `ENVIAR` manteniendo la fila visible en Etapa 3 hasta su envío formal (`HU-FIJ-302`). | ✅ Entregado |
| `btnCerrarModal` | Botón de Cierre | Sí | Control **`X`** (`onClick`). | Cierra `mdlRegistrarCotizacion` sin guardar cambios ni alterar `SITUACIÓN`. | ✅ Entregado |
| `spnGuardandoCotizacion` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga y alertas de validación documental o error. | Despliega `MSG-FIJ-087`, `MSG-FIJ-088`, `MSG-FIJ-096` o `MSG-FIJ-097`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC y Custodia Activa | Solo puede guardar quien posee custodia vigente del ItemPlan (TDP en Etapa 1; EECC asignada en Etapas 2 y 3). | Seguridad / Bloqueante |
| `RN-GLO-002` | Registro Obligatorio de Evento `COTIZADO` y Trazabilidad Post-Envío (TO-BE) | Al pulsar `Guardar` y pasar a `CON EVIDENCIA`, el backend registra obligatoriamente el evento `COTIZADO` en la bitácora (visible en `/reCoti` durante Etapa 3 y de forma permanente en *Consulta Cotización Red*). En AS-IS, una vez cotizado y enviado, el ItemPlan desaparece de `/reCoti` y su historial de movimientos solo puede visualizarse desde *Consulta Cotización Red* (`HU-FIJ-299`). | Auditoría / TO-BE |
| `RN-FIJ-001` | Transición `SIN EVIDENCIA` → `CON EVIDENCIA` | Solo aplica a obras en `Pre Registro`; al guardar cambia a `CON EVIDENCIA` (visible con archivo adjunto para ambos roles) y habilita el envío en `ENVIAR` sin transferir aún a *Validar Cotización Red*. | Transición |
| `RN-COT-01` | Inicialización en `0.00` | Antes de cargar partidas en el ItemPlan, `MONTO MO` y `MONTO MAT` aparecen bloqueados en `0.00`. | Integridad |
| `RN-COT-03` | Cotización 100% Obligatoria por Partidas (TO-BE) | Se elimina definitivamente la digitación manual de `MONTO MO` y `MONTO MAT` para todos los subproyectos; los importes provienen exclusivamente de las partidas registradas en el ItemPlan. | Negocio / TO-BE |
| `RN-COT-04` | Sanitización de Nombre y Tope `40 MB` en Dropzone | El archivo adjunto debe cumplir `^[a-zA-Z0-9._-]+$` (sin tildes, eñes ni símbolos especiales, `MSG-FIJ-087`) y no superar `40 MB` (`MSG-FIJ-088`). | Validación / Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-GLO-001`: `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."`
  * `MSG-GLO-002`: `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."`
  * `MSG-FIJ-087`: `"Por favor, asegúrese que el nombre del archivo no contenga caracteres especiales."`
  * `MSG-FIJ-088`: `"El archivo supera el tamaño máximo permitido de 40 MB."`
  * `MSG-FIJ-096`: `"La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada."`
  * `MSG-FIJ-097`: `"Error Interno"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de controles y estados.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlRegistrarCotizacion` (`lblEncabezadoItemplan`, `txtMontoMo`, `txtMontoMat`, `btnCerrarModal`):**
  * *Función Operativa:* Despliega el resumen económico calculado desde las partidas del ItemPlan en campos bloqueados (`txtMontoMo`, `txtMontoMat`) eliminando la digitación manual en TO-BE.
  * *Evento / Acción Disparadora:* `onClick` en `btnEditarCotizacion` abre el modal y consulta los totales de partidas; `onClick` en `btnCerrarModal` (`X`) cierra sin guardar.
  * *Validación y Reglas Asociadas:* Si aún no se registraron partidas en el ItemPlan, ambos campos muestran `0.00` y se impide guardar una cotización sin monto válido (`RN-COT-03`).
  * *Feedback Visual al Usuario:* Campos en modo solo lectura claramente diferenciados e indicador si las partidas están pendientes de registro.
* **`fupEvidenciaDropzone`, `btnRemoverArchivoDropzone` y `btnGuardarCotizacion`:**
  * *Función Operativa:* Permite arrastrar o seleccionar el archivo de evidencia (`<= 40 MB`, sin caracteres especiales), previsualizar su peso y nombre, retirarlo con `btnRemoverArchivoDropzone` (`X`) si requiere reemplazo, y confirmar con `Guardar`.
  * *Evento / Acción Disparadora:* `onFileDrop` / `onFileSelect` valida nombre y peso; `onClick` en `btnRemoverArchivoDropzone` limpia el archivo en memoria; `onClick` en `btnGuardarCotizacion` ejecuta la carga al repositorio y persiste `CON EVIDENCIA` + evento `COTIZADO`.
  * *Validación y Reglas Asociadas:* Bloquea nombres con tildes o símbolos especiales (`MSG-FIJ-087`) y archivos mayores a `40 MB` (`MSG-FIJ-088`).
  * *Feedback Visual al Usuario:* Tarjeta de previsualización con tamaño/nombre y botón `X`, spinner `spnGuardandoCotizacion`, actualización de la fila a `CON EVIDENCIA` (con montos formateados a 2 decimales) y habilitación del botón de envío en `ENVIAR`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal (`MatDialog`) con encabezado `Itemplan [CÓDIGO_ITEMPLAN]` + cierre `X`, fila superior de montos bloqueados (`MONTO MO`, `MONTO MAT`), área Dropzone central con tarjeta de previsualización/remoción, advertencia de caracteres especiales y leyenda `Tamaño Máximo por un archivo 40 MB`, y botón `Guardar`.
* **Manejo de Estado Reactivo:** `FormGroup` con controles deshabilitados alimentados por el servicio de partidas del ItemPlan y validación síncrona de archivo en cliente replicada en backend.
* **Flujo de Interacción:** La EECC registra primero las partidas en el ItemPlan, abre el modal en `REGISTRAR COTIZACIÓN`, verifica que `MONTO MO` y `MONTO MAT` se cargaron automáticamente, arrastra/selecciona su archivo sanitizado `<= 40 MB`, pulsa `Guardar` y ve la fila pasar a `CON EVIDENCIA` con el botón de envío habilitado.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-300 @smoke @happy_path
Escenario: Registro de cotización por partidas (TO-BE), carga Dropzone válida y asiento de evento COTIZADO
  Dado que la EECC registró las partidas en el ItemPlan "26-6127361412" (Etapa 2) y abre "mdlRegistrarCotizacion"
  Entonces "lblEncabezadoItemplan" muestra "Itemplan 26-6127361412" y "txtMontoMo" y "txtMontoMat" exhiben los montos calculados en modo bloqueado (sin digitación manual)
  Cuando carga en "fupEvidenciaDropzone" un archivo "cotizacion_26_6127361412.pdf" de 3.6 MB (con previsualización y opción "btnRemoverArchivoDropzone") y pulsa "btnGuardarCotizacion" ("Guardar")
  Entonces la fila permanece en Etapa 3 actualizando "MONTO MO", "MONTO MAT" y "TOTAL" a 2 decimales, cambia "SITUACIÓN." a "CON EVIDENCIA" y habilita el botón en la columna "ENVIAR"
  Y el sistema registra obligatoriamente el evento "COTIZADO" en la bitácora (visible en "/reCoti" mientras no se envíe, y en "Consulta Cotización Red" una vez enviado y retirado de "/reCoti").

@HU-FIJ-300 @negative @validation
Escenario: Bloqueo en Dropzone por caracteres especiales en nombre o tamaño superior a 40 MB
  Dado que la EECC tiene abierto "mdlRegistrarCotizacion"
  Cuando intenta subir el archivo "cotización_ñ_#.pdf" en "fupEvidenciaDropzone"
  Entonces el sistema rechaza la carga y muestra "MSG-FIJ-087"
  Cuando intenta subir un archivo "evidencia_grande.zip" de 45 MB
  Entonces el sistema rechaza la carga y muestra "MSG-FIJ-088".

@HU-FIJ-300 @negative @business_rule
Escenario: Prohibición de digitación manual de montos y bloqueo si el ItemPlan no tiene partidas cargadas
  Dado que un ItemPlan aún no cuenta con partidas registradas
  Cuando la EECC abre "mdlRegistrarCotizacion"
  Entonces "txtMontoMo" y "txtMontoMat" permanecen bloqueados en "0.00" sin permitir escritura manual
  Y al intentar guardar el sistema bloquea la operación exigiendo montos válidos provenientes de partidas.

@HU-FIJ-300 @alternative @cancel
Escenario: Cierre del modal de registro sin guardar preservando estado SIN EVIDENCIA
  Dado que la EECC abrió "mdlRegistrarCotizacion" y seleccionó un archivo temporal en Dropzone
  Cuando acciona el control de cierre "X" ("btnCerrarModal") sin pulsar "Guardar"
  Entonces el modal se cierra sin subir el archivo ni modificar "SITUACIÓN" ("SIN EVIDENCIA").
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `fup`, `spn`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-300` en estado `Draft`.
