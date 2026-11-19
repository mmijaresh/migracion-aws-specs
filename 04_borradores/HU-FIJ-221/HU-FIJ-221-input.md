---
id: "HU-FIJ-221"
title: "Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE"
epic: "Gestión VR"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-220"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-005"
  - "RN-FIJ-033"
  - "RN-FIJ-035"
legacy_reference:
  route: "getSolicitudVR"
  permission_db_id: 125
  endpoint: "/cf_liquidacion/C_solicitud_Vr/saveSolicitudVr"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
  object_storage: "Amazon S3 (Evidencias Excel - Máx. 40 MB)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-221`  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-221` (✅ Entregado)
* **Título de la Historia:** Evaluación Transaccional de Solicitud VR, Gestión de Exceso con Evidencia S3 y Cierre Estandarizado TO BE (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Solicitud VR / Solicitud Gestión VR (`getSolicitudVR`) (✅ Entregado)
* **Rol de Usuario (Como):** Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Presionar el botón principal "Aceptar" al pie de la grilla para evaluar el tope presupuestal y los bloqueos por exceso pendiente, derivando la transacción a: (A) Bloqueo informativo si tiene exceso pendiente; (B) Modal de solicitud de exceso presupuestal adjuntando sustento Excel (hasta 40 MB) y comentario obligatorio; o (C) Modal de confirmación estándar si no supera el presupuesto; culminando en un modal unificado con el código generado y reseteo automático de la pantalla (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar el cumplimiento estricto del presupuesto cotizado, evitar reenvíos accidentales y estandarizar la experiencia de usuario eliminando inconsistencias heredadas del sistema legacy (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (Perfil ID `127` - Operador Principal EECC)
  * `TERRITORIO_INGENIERIA_GESTOR` (Perfil ID `145` - Consulta y Supervisión TDP)
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:vr:request:create`, `fija:exceso:request`
  * **Claims / Atributos Evaluados (ABAC):** `custom:eecc_id == itemplan.eecc_id`, `custom:dominio == "FIJA"`.
* **Comportamiento en Frontend (Angular 18+):** Despacho de peticiones multipart para cargas de archivos y transacciones REST reactivas con manejo global de errores y alertas.
* **Comportamiento en Backend (Spring Boot 3):**
  * Endpoint de validación previa: `POST /api/v1/fija/gestion-vr/solicitudes/validar`
  * Endpoint estándar: `POST /api/v1/fija/gestion-vr/solicitudes`
  * Endpoint de exceso: `POST /api/v1/fija/gestion-vr/solicitudes-exceso` (`multipart/form-data`)
  * Auditoría transaccional `@PreAuthorize("hasAuthority('SCOPE_fija:vr:request:create')")`. En caso de violación de pertenencia, retorno `403 Forbidden`. En caso de conflicto de estado o exceso pendiente, retorno `409 Conflict`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La emisión formal de una solicitud de VR puede tener dos destinos presupuestales: si las modificaciones están cubiertas por el presupuesto cotizado inicial, la solicitud pasa directamente a validación logística; si provocan un incremento económico por encima de la cotización, se debe generar una Solicitud de Ampliación de Costo de Obra (Exceso) con sustento técnico documental obligatorio para revisión del Gestor TDP.
* **Paso previo en la operación:** La EECC configuró los movimientos de materiales y validó el total acumulado en la grilla (`HU-FIJ-220`).
* **Paso posterior en la operación:** La solicitud generada queda encolada en la `"Bandeja Solicitud Vale Reserva"` (`HU-FIJ-290` / `HU-FIJ-291`) o en la `"Bandeja de Excesos"` para la aprobación del Gestor TDP.
* **Premisas de Estado:**
  * Al menos un material debe poseer una operación configurada (`Adicionar`, `Devolver` o `Modificar`) con cantidad válida.
  * No debe existir una Solicitud de Exceso previa pendiente de aprobación sobre la misma PTR (`RN-FIJ-033`).
* 🚫 **Fuera de Alcance:**
  * Aprobación del exceso presupuestal por parte del Gestor TDP (cubierto en la Bandeja de Excesos).
  * Validación o rechazo de los movimientos en la Bandeja Solicitud VR (cubierto en `HU-FIJ-291`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `txt`, `fup`, `ntf`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAceptar` | Botón de Acción Principal | **Sí** | Inicia la validación presupuestal y dispara la apertura del modal correspondiente según el escenario. Dispara `onClick`. | Se encuentra ubicado al pie de la grilla de materiales (TO BE). Muestra spinner durante la evaluación reactiva. | ✅ Entregado |
| `mdlMensajeInformativo` | Diálogo Modal Informativo | **No** | Despliega alerta bloqueante ante Escenario A (Solicitud de Exceso Pendiente). | Modal con botón `btnOkInformativo`. Muestra texto literal `MSG-FIJ-647`. No altera la base de datos. | ✅ Entregado |
| `btnOkInformativo` | Botón de Cierre | **No** | Cierra `mdlMensajeInformativo` y retorna a la grilla de materiales. Dispara `onClick`. | Cierra el diálogo sin limpiar la grilla. | ✅ Entregado |
| `mdlExcesoPresupuestal` | Diálogo Modal de Exceso | **No** | Despliega el formulario de solicitud de ampliación de costo (Escenario B). | Presenta título `"No se puede procesar la Solicitud!"` y desglose económico cuádruple. | ✅ Entregado |
| `lblMontoExceso` | Etiqueta / Monto Numérico | **Sí** | Muestra el importe económico excedido: `"excede en S/. [Monto]"`. | Calculado por el backend: $	ext{Nuevo Total} - 	ext{Monto Cotizado Inicial}$. | ✅ Entregado |
| `lblMontoCotizado` | Etiqueta / Monto Numérico | **Sí** | Muestra el monto cotizado de materiales aprobado originalmente para la obra. | Valor de solo lectura extraído de la PTR. | ✅ Entregado |
| `lblMontoConsumido` | Etiqueta / Monto Numérico | **Sí** | Muestra el importe total ya consumido en materiales de la orden. | Valor de solo lectura extraído de la PTR. | ✅ Entregado |
| `lblNuevoTotal` | Etiqueta / Monto Numérico | **Sí** | Muestra el nuevo monto total resultante de los materiales configurados. | Coincide con el indicador `lblTotalObra` de la grilla. | ✅ Entregado |
| `fupEvidenciaExcel` | Selector de Archivo / FileUpload | **Sí** | Permite adjuntar el archivo Excel de sustento de materiales y partidas. | Obligatorio. Formatos aceptados: `.xlsx`, `.xls`. **Tamaño máximo: 40 MB** (`RN-FIJ-005`). Persistido en Amazon S3. | ✅ Entregado |
| `txtComentarioExceso` | Área de Texto / TextArea | **Sí** | Captura la justificación técnica de la ampliación presupuestal (`"Ingresar Comentario..."`). | Obligatorio. Longitud mínima: 10 caracteres, máxima: 500 caracteres. Contador reactivo de caracteres. | ✅ Entregado |
| `btnGenerarSolicitudExceso` | Botón de Envío | **Sí** | Confirma la generación de la Solicitud de Exceso. Dispara `onClick`. | Se habilita únicamente cuando se adjuntó un archivo Excel válido ($\le 40$ MB) y se ingresó el comentario. | ✅ Entregado |
| `btnCancelarExceso` | Botón de Cancelación | **No** | Cancela la generación de exceso y retorna a la grilla. Dispara `onClick`. | Cierra `mdlExcesoPresupuestal` preservando los datos de la grilla. | ✅ Entregado |
| `mdlConfirmacionEstandar` | Diálogo Modal de Confirmación | **No** | Despliega diálogo de confirmación para solicitudes dentro del presupuesto (Escenario C). | Título: `"¿ESTAS SEGURO DE REALIZAR ESTA ACCION?"`, Subtítulo: `"Al aceptar, se registrará el formulario."`. | ✅ Entregado |
| `btnConfirmarAceptar` | Botón de Envío | **Sí** | Ejecuta la persistencia estándar en `solicitud_vale_reserva`. Dispara `onClick`. | Persiste el lote de movimientos y genera el código correlativo de solicitud. | ✅ Entregado |
| `btnCancelarAceptar` | Botón de Cancelación | **No** | Aborta la confirmación estándar. Dispara `onClick`. | Cierra `mdlConfirmacionEstandar` sin modificar la pantalla. | ✅ Entregado |
| `mdlExitoCierre` | Diálogo Modal de Cierre TO BE | **Sí** | Modal unificado de éxito que presenta el mensaje formal y el código de solicitud correlativo generado. | Presenta `MSG-FIJ-650`. Botón de cierre `btnAceptarCierre`. | ✅ Entregado |
| `lblMensajeExito` | Etiqueta de Confirmación | **Sí** | Muestra el texto estándar: `"Operación Exitosa: Se registró la solicitud correctamente."`. | Texto de confirmación oficial e inequívoco. | ✅ Entregado |
| `lblCodigoSolicitud` | Etiqueta Destacada / Badge | **Sí** | Muestra el código único correlativo generado: `"Código de Solicitud: [NRO_SOLICITUD]"`. | Código correlativo anual (ej. `202600007`). | ✅ Entregado |
| `btnAceptarCierre` | Botón de Cierre y Reseteo | **Sí** | Cierra `mdlExitoCierre` y dispara la limpieza y reseteo total de la pantalla. Dispara `onClick`. | Vacía campos de cabecera, reinicia `lblTotalObra` a 0.00 y oculta/vacía `tblMaterialesObra`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de ItemPlan y PTR no pueden ser alterados durante el proceso de guardado. | Bloqueante |
| `RN-GLO-002` | Autorización RBAC y Segregación SoD | La EECC genera la solicitud pero no puede auto-aprobarla ni en la bandeja de VR ni en la de excesos. | Bloqueante |
| `RN-FIJ-005` | Control Presupuestal sobre Monto Cotizado | Toda solicitud cuyo nuevo monto supere el monto cotizado inicial de materiales exige generar una Solicitud de Ampliación de Costo con archivo Excel obligatorio ($\le 40$ MB) y comentario técnico. | Transaccional |
| `RN-FIJ-033` | Bloqueo Independiente por Exceso Pendiente | Si la PTR cuenta con una Solicitud de Exceso Pendiente de Aprobación, el sistema impide registrar nuevos cambios desplegando el modal informativo. | Bloqueante |
| `RN-FIJ-035` | Código Correlativo Único y Cierre Estandarizado TO BE | Todo guardado exitoso (estándar o de exceso) debe presentar un modal unificado con el mensaje de éxito y el código generado, ejecutando el reseteo automático de la pantalla al cerrar. | Transaccional |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-647`: `"No se pueden aplicar los cambios debido al que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."` (Escenario A: Bloqueo independiente).
  * `MSG-FIJ-648`: `"No se puede registrar la PO de Material debido a que excede en [Monto Exceso] el Monto Cotizado Material: S/. [Monto Inicial]"` (Escenario B: Advertencia de exceso).
* **Mensaje de Confirmación Estándar:**
  * `MSG-FIJ-649`: `"¿ESTAS SEGURO DE REALIZAR ESTA ACCION? Al aceptar, se registrará el formulario."` (Escenario C: Confirmación estándar).
* **Mensaje de Cierre Unificado TO BE:**
  * `MSG-FIJ-650`: `"Operación Exitosa: Se registró la solicitud correctamente. Código de Solicitud: [NRO_SOLICITUD]"` (Cierre unificado para Escenarios B y C).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnAceptar` (Botón al Pie de Grilla):**
  * *Función Operativa:* Punto único de confirmación y disparo transaccional.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Comportamiento:* Llama al endpoint de validación previa en el backend. Deriva la pantalla a `mdlMensajeInformativo` (Escenario A), `mdlExcesoPresupuestal` (Escenario B) o `mdlConfirmacionEstandar` (Escenario C).
* **`mdlExcesoPresupuestal` (Modal de Ampliación de Costo):**
  * *Función Operativa:* Exigir y capturar la evidencia y justificación del sobrecosto de materiales.
  * *Validaciones:* Carga de archivo `fupEvidenciaExcel` restringida estrictamente a extensiones `.xlsx` / `.xls` y tamaño $\le 40$ MB. Campo `txtComentarioExceso` con validación de no vacío.
* **`mdlExitoCierre` (Modal Unificado de Cierre TO BE):**
  * *Función Operativa:* Presentar el resultado exitoso y garantizar la higiene de la interfaz.
  * *Comportamiento TO BE:* Elimina el comportamiento errático As-Is (donde la pantalla quedaba sucia o con datos congelados) y ejecuta una limpieza completa del formulario (`resetForm()`) retornando la vista a su estado inicial vacío tras hacer clic en `btnAceptarCierre`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogos modales gestionados a través de `MatDialog` de Angular Material con bloqueo estricto de backdrop (`disableClose: true`).
* **Manejo de Estado Reactivo:** Integración con servicio HTTP y Signals para manejar estados de carga (`isSubmittingSignal`).
* **Flujo de Interacción:** Tras presionar `btnAceptar`, el sistema evalúa el presupuesto. Si requiere exceso, el modal financiero orienta al usuario para adjuntar su sustento; si no requiere exceso, un diálogo limpio pide confirmación. Tras la persistencia, el modal unificado muestra el código oficial generado (ej. `202600007`) y al aceptarlo la pantalla se limpia por completo, lista para procesar una nueva solicitud.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-221 @smoke @happy_path
Escenario: Registro exitoso de solicitud estándar sin exceso con modal unificado y reseteo TO BE (Escenario C)
  Dado que la EECC configuró movimientos dentro del presupuesto cotizado de materiales
  Cuando presiona el botón "btnAceptar" al pie de la grilla
  Entonces se despliega el modal "mdlConfirmacionEstandar" mostrando "MSG-FIJ-649": "¿ESTAS SEGURO DE REALIZAR ESTA ACCION? Al aceptar, se registrará el formulario."
  Cuando pulsa "btnConfirmarAceptar"
  Entonces el sistema persiste el lote de movimientos en "solicitud_vale_reserva" y genera el código correlativo "202600007"
  Y despliega el modal unificado "mdlExitoCierre" con el mensaje "MSG-FIJ-650" mostrando "Código de Solicitud: 202600007"
  Cuando el usuario presiona "btnAceptarCierre"
  Entonces el sistema limpia y vacía automáticamente todos los campos de cabecera y la grilla de materiales retornando al estado inicial.

@HU-FIJ-221 @smoke @happy_path
Escenario: Registro exitoso de solicitud con exceso presupuestal y evidencia Excel de 40 MB (Escenario B)
  Dado que la EECC configuró adiciones de materiales que superan el monto cotizado inicial en S/. 1,250.00
  Y la PTR no registra solicitudes de exceso pendientes
  Cuando presiona el botón "btnAceptar" al pie de la grilla
  Entonces se despliega el modal "mdlExcesoPresupuestal" con el título "No se puede procesar la Solicitud!" y el desglose financiero exacto
  Cuando adjunta un archivo Excel válido de 15 MB en "fupEvidenciaExcel"
  E ingresa la justificación "Ampliación de metrado por desvío de traza en campo" en "txtComentarioExceso"
  Y presiona el botón "btnGenerarSolicitudExceso"
  Entonces el sistema sube la evidencia a Amazon S3, registra la Solicitud de Exceso y genera el código "202600008"
  Y despliega el modal unificado "mdlExitoCierre" con el código "202600008"
  Y al cerrar dicho modal la pantalla se limpia y resetea automáticamente.

@HU-FIJ-221 @negative @business_rule
Escenario: Bloqueo por existencia de solicitud de exceso pendiente de aprobación (Escenario A)
  Dado que la PTR seleccionada cuenta con una Solicitud de Exceso previa Pendiente de Aprobación por el Gestor TDP
  Cuando la EECC presiona el botón "btnAceptar" al pie de la grilla
  Entonces el sistema impide la transacción
  Y despliega el modal "mdlMensajeInformativo" con el mensaje exacto "MSG-FIJ-647": "No se pueden aplicar los cambios debido al que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."
  Y al pulsar "btnOkInformativo" se cierra el modal preservando los datos en la grilla sin alterar la base de datos.

@HU-FIJ-221 @negative @validation
Escenario: Validación de archivo obligatorio y tamaño máximo de 40 MB en modal de exceso
  Dado que se encuentra abierto el modal "mdlExcesoPresupuestal"
  Cuando el usuario intenta adjuntar un archivo con extensión ".pdf" o con un tamaño superior a 40 MB
  Entonces el control "fupEvidenciaExcel" rechaza el archivo
  Y muestra un mensaje de error reactivo indicando que solo se admiten archivos Excel de hasta 40 MB
  Y el botón "btnGenerarSolicitudExceso" permanece deshabilitado.

@HU-FIJ-221 @alternative @cancel
Escenario: Cancelación de la solicitud en modal de confirmación estándar
  Dado que se desplegó el modal "mdlConfirmacionEstandar"
  Cuando el usuario presiona el botón "btnCancelarAceptar"
  Entonces el diálogo se cierra de inmediato
  Y la pantalla mantiene intactos todos los datos ingresados en la grilla sin persistir ningún registro.
```
