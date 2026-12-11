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
  - "RN-FIJ-001"
  - "RN-FIJ-076"
  - "RN-FIJ-077"
legacy_reference:
  route: "getSolicitudVR"
  permission_db_id: 125
  endpoint: "/cf_liquidacion/C_solicitud_Vr/saveSolicitudVr"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Amazon Aurora PostgreSQL"
  object_storage: "Amazon S3 (Evidencias Excel - Máx. 40 MB)"
status: "Validado_Funcional"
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
* **Acción / Necesidad (Quiero):** Presionar el botón principal "Aceptar" al pie de la grilla de materiales para evaluar de forma transaccional el estado y tope presupuestal de la PTR, derivando a tres escenarios operativos excluyentes con mensajes normalizados y correctamente redactados:
  1. **Escenario A (Solicitud de Exceso Pendiente de Aprobación):** Bloqueo informativo preventivo si la orden ya posee un exceso en trámite.
  2. **Escenario B (No se puede procesar la solicitud - Exceso):** Despliegue del modal de ampliación de costo con desglose económico, adjuntando sustento en archivo Excel (hasta 40 MB en S3) y justificación técnica obligatoria.
  3. **Escenario C (¿Está seguro de realizar esta acción?):** Modal de confirmación estándar con cabecera roja cuando la variación no supera el presupuesto cotizado.
  Culminando en ambos casos exitosos en la entrega del código único de solicitud y el reseteo automático del formulario TO BE. (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar el control presupuestal estricto sobre el monto cotizado de obra, impedir dobles trámites concurrentes de exceso y estandarizar la experiencia de usuario con una interfaz profesional, libre de errores ortográficos y gramaticales heredados del sistema legacy. (✅ Entregado)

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
* **Paso posterior en la operación:** La solicitud generada queda encolada en la `"Bandeja Solicitud Vale Reserva"` (`HU-FIJ-215` / `HU-FIJ-216`) o en la `"Bandeja de Excesos"` para la aprobación del Gestor TDP.
* **Premisas de Estado:**
  * Al menos un material debe poseer una operación configurada (`Adicionar`, `Devolucion` o `Modificar`) con cantidad válida.
  * No debe existir una Solicitud de Exceso previa pendiente de aprobación sobre la misma PTR (`RN-FIJ-076`).
* 🚫 **Fuera de Alcance:**
  * Aprobación del exceso presupuestal por parte del Gestor TDP (cubierto en la Bandeja de Excesos).
  * Validación o rechazo de los movimientos en la Bandeja Solicitud VR (cubierto en `HU-FIJ-215` / `HU-FIJ-216`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos (Tablas por Escenario)

> **Criterio de Calidad Editorial y Saneamiento Ortográfico TO BE:**  
> Si bien las capturas de pantalla de los sistemas heredados (assets AS IS) evidencian múltiples faltas ortográficas y gramaticales (como *"debido ah que"*, omisión sistemática de tildes, signos de apertura `¿` / `¡` y mayúsculas arbitrarias), la especificación funcional oficial para la arquitectura TO BE define los textos estrictamente **normalizados, con ortografía RAE y redacción profesional**.

Al hacer clic en el botón principal **`btnAceptar`** al pie de la grilla de materiales, el sistema ejecuta la evaluación transaccional en el backend y deriva el flujo hacia uno de los siguientes tres escenarios de interacción modal:

### 3.1 Control Disparador Principal (Pie de Grilla)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `btnAceptar` | Botón de Acción Principal | **Sí** | Inicia la validación presupuestal y dispara la apertura del modal correspondiente según el escenario evaluado. Dispara `onClick`. | Ubicado centrado al pie de la grilla de materiales. Muestra spinner de espera reactivo durante la petición de validación. | ✅ Entregado |

---

### 3.2 Escenario A: Solicitud de Exceso Pendiente de Aprobación (Bloqueo Informativo)

Desplegado cuando la PTR/PO consultada ya posee una solicitud de ampliación de costo previa pendiente de atención por el Gestor TDP.

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlMensajeInformativo` | Diálogo Modal Emergente (SweetAlert) | **Sí** | Ventana modal bloqueante de advertencia (Escenario A). | Modal con icono central de admiración en círculo naranja (`!`). Impide el registro de cambios. | ✅ Entregado |
| `lblTituloInformativo` | Etiqueta / Título Modal | **Sí** | Muestra el título oficial de la ventana. | **Texto Oficial TO BE:** **`"Mensaje Informativo"`** *(AS IS: "Mensaje Informativo")*. | ✅ Entregado |
| `lblMensajeInformativo` | Etiqueta / Texto de Bloqueo | **Sí** | Notifica la existencia de un trámite de exceso previo. | **Texto Oficial TO BE:** **`"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."`** (`MSG-FIJ-647`). [Sanea la errata AS IS: "No se pueden aplicar los cambios, debido ah que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."]. | ✅ Entregado |
| `btnOkInformativo` | Botón de Acción Primario (Azul) | **Sí** | Cierra la ventana emergente y retorna a la grilla de materiales. Dispara `onClick`. | Botón con texto **`"OK"`** (color `#3085d6`). Cierra el diálogo sin alterar la grilla ni persistir cambios en BD. | ✅ Entregado |

---

### 3.3 Escenario B: No se puede procesar la solicitud (Exceso Presupuestal / Ampliación de Costo)

Desplegado cuando las variaciones configuradas provocan que el nuevo monto total de materiales supere el monto cotizado inicial aprobado para la orden.

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlExcesoPresupuestal` | Diálogo Modal Emergente (SweetAlert) | **Sí** | Ventana modal para formalizar la solicitud de exceso presupuestal (Escenario B). | Modal con icono central de admiración naranja (`!`). Presenta desglose financiero, carga de archivo y justificación. | ✅ Entregado |
| `lblTituloExceso` | Etiqueta / Título Modal | **Sí** | Muestra el título oficial del diálogo de exceso. | **Texto Oficial TO BE:** **`"No se puede procesar la solicitud"`** *(AS IS: "No se pudo procesar la Solicitud")*. | ✅ Entregado |
| `lblDesgloseExceso` | Bloque de Texto / Desglose Financiero | **Sí** | Presenta los importes económicos comparativos calculados por el sistema. | **Texto Oficial TO BE:** ; • `"No se puede registrar la PO de Material debido a que excede en S/. [Monto Exceso] el monto cotizado de material: S/. [Monto Cotizado]"` ; • `"Monto Cotizado Material: S/. [Monto Cotizado]"` ; • `"Monto Consumido: S/. [Monto Consumido]"` ; • `"Nueva Solicitud: S/. [Nuevo Total]"` ; • `"Exceso: S/. [Monto Exceso]"` ; • `"¿Desea generar una solicitud de ampliación de costo de obra por: S/. [Monto Exceso]?"` [Sanea erratas AS IS: "po", "debido ah que excedeen", omisión de tildes y signos ¿]. | ✅ Entregado |
| `fupEvidenciaExcel` | Selector de Archivo (FileUpload) | **Sí** | Permite adjuntar el archivo Excel de sustento de materiales y partidas. | Etiqueta: **`"SUBIR EVIDENCIA EXCESO"`**, botón **`"Elegir archivo"`**. Formatos aceptados: `.xlsx`, `.xls`. **Tamaño máximo: 40 MB** (`RN-FIJ-077`). Persistido en Amazon S3. | ✅ Entregado |
| `txtComentarioExceso` | Área de Texto / TextArea | **Sí** | Captura la justificación técnica de la ampliación de costo. | Campo rectangular con fondo amarillo tenue y placeholder oficial TO BE: **`"Ingresar comentario..."`**. Obligatorio para habilitar el envío. | ✅ Entregado |
| `btnGenerarSolicitudExceso` | Botón de Acción Primario (Azul Oscuro) | **Sí** | Confirma la generación de la Solicitud de Exceso. Dispara `onClick`. | **Texto Oficial TO BE:** **`"¡Sí, generar solicitud!"`** *(AS IS: "Si, generar Solicitud!")*. | ✅ Entregado |
| `btnCancelarExceso` | Botón de Acción Secundario (Blanco) | **Sí** | Descarta la generación de exceso y retorna a la grilla. Dispara `onClick`. | Botón blanco con borde gris con texto: **`"Cancelar"`** *(AS IS: "Cancel")*. Cierra el modal preservando la grilla activa. | ✅ Entregado |
| `mdlConfirmacionGeneracionExceso` | Diálogo Modal Emergente (Post-Confirmación AS IS) | **Sí** | Modal de éxito intermedio tras confirmar la generación del exceso. | **Texto Oficial TO BE:** Icono check verde (`✓`), título: **`"¡Se realizó la operación!"`**, subtítulo: **`"Asegúrese de validar la información."`** y botón **`"OK"`** *(Sanea omisión de tildes AS IS)*. | ✅ Entregado |

---

### 3.4 Escenario C: ¿Está seguro de realizar esta acción? (Flujo Estándar sin Exceso)

Desplegado cuando las variaciones de materiales configuradas se encuentran cubiertas dentro del presupuesto cotizado de la orden.

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlConfirmacionEstandar` | Diálogo Modal con Cabecera Roja | **Sí** | Ventana modal de confirmación estándar de envío (Escenario C). | Ventana con franja superior en color rojo sólido (`#ff0000`). Bloquea interacción de fondo. | ✅ Entregado |
| `lblTituloConfirmacion` | Etiqueta / Encabezado de Modal | **Sí** | Título destacado de advertencia. | **Texto Oficial TO BE:** **`"¿Está seguro de realizar esta acción?"`** *(AS IS: "¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?")*. | ✅ Entregado |
| `lblSubtituloConfirmacion` | Etiqueta / Texto Descriptivo | **Sí** | Mensaje aclaratorio de la transacción. | **Texto Oficial TO BE:** **`"Al aceptar, se registrará el formulario."`** *(AS IS: "Al aceptar, se registrará el formulario")*. | ✅ Entregado |
| `btnCerrarConfirmacion` | Botón de Acción Secundario (Blanco) | **Sí** | Cancela el guardado y cierra el diálogo modal. Dispara `onClick`. | Botón blanco con borde gris con texto: **`"Cerrar"`**. Preserva los datos de la grilla sin persistir. | ✅ Entregado |
| `btnAceptarConfirmacion` | Botón de Acción Primario (Azul Marino) | **Sí** | Confirma la persistencia en base de datos. Dispara `onClick`. | Botón azul marino (`#004f71`) con texto: **`"Aceptar"`**. Despacha la transacción hacia `solicitud_vale_reserva`. | ✅ Entregado |
| `mdlConfirmacionRegistro` | Diálogo Modal Emergente (Post-Confirmación AS IS) | **Sí** | Modal de éxito intermedio tras confirmar el registro estándar. | **Texto Oficial TO BE:** Icono check verde (`✓`), mensaje: **`"Registro realizado correctamente."`** con botón **`"OK"`** *(Sanea redacción redundante AS IS: "Registro realizado, correcto / correcto")*. | ✅ Entregado |

---

### 3.5 Modal de Cierre Estandarizado y Entrega de Código TO BE

Evolución del diálogo emergente post-registro que exhibe el identificador de la solicitud y ejecuta el reseteo automático del formulario.

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlCodigoSolicitud` | Diálogo Modal Emergente de Cierre | **Sí** | Presenta el código único correlativo generado tras la persistencia. | Ventana modal limpia con backdrop atenuado. | ✅ Entregado |
| `lblEtiquetaCodigo` | Etiqueta / Texto | **Sí** | Indica el identificador del registro. | **Texto Oficial TO BE:** **`"Código de Solicitud:"`** *(AS IS: "código:")*. | ✅ Entregado |
| `lblNumeroSolicitud` | Etiqueta Destacada / Badge | **Sí** | Muestra el número correlativo unívoco asignado a la solicitud en base de datos. | Formato numérico oficial (ej. **`"201936029"`** o formato anual target `202600007`). | ✅ Entregado |
| `btnCerrarCodigo` | Botón de Cierre y Reseteo | **Sí** | Cierra la ventana emergente y dispara la limpieza total del formulario. Dispara `onClick`. | **Texto Oficial TO BE:** **`"Aceptar"`** *(AS IS: "Cerrar")*. Ejecuta `resetForm()` retornando la pantalla a su estado inicial vacío. | ✅ Entregado |

---

### 3.6 Evidencias Visuales y Corroboración con Assets

La descomposición de los escenarios y la especificación de sus componentes han sido contrastadas minuciosamente con los 7 activos visuales provistos en `04_borradores/HU-FIJ-221/assets/`:

1. **Escenario A: Solicitud de Exceso Pendiente (`assets/Mensaje solicitud de exceso pendiente.png`):**
   * Diálogo modal SweetAlert con icono central de admiración naranja (`!`).
   * Título heredado en asset: `"Mensaje Informativo"`.
   * Texto literal de bloqueo en asset: `"No se pueden aplicar los cambios, debido ah que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."`. Se sanea la falta ortográfica heredada *"debido ah"* hacia *"debido a que"* y se normalizan tildes y minúsculas en el TO BE.
   * Botón de cierre: `"OK"` (azul `#3085d6`).
2. **Escenario B: No se pudo procesar la Solicitud - Exceso (`assets/Mensaje de generación de exceso.png`):**
   * Diálogo modal SweetAlert con icono de admiración naranja (`!`).
   * Título en asset: `"No se pudo procesar la Solicitud"`.
   * Desglose financiero estructurado:
     * `"No se puede registrar la po de Material debido ah que excedeen S/.16,528.64"` (saneado a *"la PO de Material debido a que excede en..."* en TO BE).
     * `"Monto Cotizado Material: S/.4,153.24"`
     * `"Monto Consumido: S/.0.00"`
     * `"Nueva Solicitud: S/.20,681.88"`
     * `"Exceso: S/.16,528.64"`
     * `"¿Desea Generar una Solicitud de Ampliacion de Costo de Obra por: S/.16,528.64?"`
   * Control de archivo con etiqueta roja `"SUBIR EVIDENCIA EXCESO"`, botón `"Elegir archivo"` y texto `"No se eligió ningún archivo"`.
   * Área de texto rectangular con fondo amarillo tenue y placeholder `"Ingresar Comentario..."`.
   * Botón primario azul marino: `"Si, generar Solicitud!"` y botón secundario blanco: `"Cancel"`.
3. **Confirmación de Exceso AS IS (`assets/Mensaje de confirmación generación de exceso.png`):**
   * Modal SweetAlert con check verde (`✓`), título `"Se realizo la Operacion!"`, subtítulo `"Asegurese de validar la informacion!"` y botón `"OK"`. Saneado en TO BE con acentuación ortográfica.
4. **Escenario C: Confirmación Estándar (`assets/Mensaje de validación.png`):**
   * Modal emergente con franja de cabecera en rojo brillante (`#ff0000`).
   * Título blanco en mayúsculas: `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN?"`.
   * Texto en cuerpo blanco: `"Al aceptar, se registrará el formulario"`.
   * Botón blanco `"Cerrar"` a la izquierda y botón azul marino `"Aceptar"` a la derecha.
5. **Confirmación Estándar AS IS (`assets/Mensaje de confirmación.png`):**
   * Modal SweetAlert con check verde (`✓`), título `"Registro realizado, correcto"`, subtítulo `"correcto"` y botón `"OK"`. Saneado a redacción fluida en TO BE: `"Registro realizado correctamente."`.
6. **Entrega de Código Correlativo (`assets/Mensaje Codigo de solicitud.png`):**
   * Modal emergente que exhibe `"código:"` seguido del correlativo oficial generado (ej. `"201936029"`) y botón `"Cerrar"`.
7. **Cálculo Previo de Grilla (`assets/Calculo previo.png`):**
   * Muestra la grilla configurada con el indicador `"total: 719.36"` antes de pulsar `"Aceptar"`.

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de ItemPlan y PTR no pueden ser alterados durante el proceso de guardado. | Integridad |
| `RN-GLO-002` | Autorización RBAC y Segregación SoD | La EECC genera la solicitud pero no puede auto-aprobarla ni en la bandeja de VR ni en la de excesos. | Seguridad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden de trabajo debe encontrarse en estado "Aprobado" con VR de 7 dígitos y pertenecer a la contrata autenticada. | Bloqueante Funcional |
| `RN-FIJ-076` | Bloqueo Transaccional por Solicitud de Exceso Pendiente | Si la PTR cuenta con una Solicitud de Exceso en estado no validado, el sistema impide registrar nuevos cambios desplegando el modal informativo `MSG-FIJ-647`. | Bloqueante / Integridad |
| `RN-FIJ-077` | Generación de Solicitud de Exceso con Sustento Excel de 40 MB y Justificación Técnica | Toda solicitud cuyo nuevo monto supere el monto cotizado inicial de materiales exige generar una Solicitud de Ampliación de Costo con archivo Excel obligatorio ($\le 40$ MB en S3) y comentario técnico. | Transaccional / Presupuestal |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada: AS IS vs. TO BE)

| Código Mensaje | Tipo | Texto AS IS (Heredado de Asset con Erratas) | Texto Oficial TO BE (Redacción y Ortografía RAE) | Justificación de Saneamiento |
|:---:|:---:|:---|:---|:---|
| **`MSG-FIJ-647`** | Bloqueo | `"No se pueden aplicar los cambios, debido ah que cuenta con una Solicitud de Exceso Pendiente de Aprobacion."` | **`"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."`** | Corrección de errata gramatical (*"debido ah"* $\rightarrow$ *"debido a"*), eliminación de coma innecesaria y aplicación de tildes/minúsculas. |
| **`MSG-FIJ-648`** | Advertencia | `"No se pudo procesar la Solicitud / No se puede registrar la po de Material debido ah que excedeen S/.[Monto]... ¿Desea Generar una Solicitud de Ampliacion de Costo de Obra por: S/.[Monto]?"` | **`"No se puede procesar la solicitud: No se puede registrar la PO de Material debido a que excede en S/. [Monto Exceso] el monto cotizado de material: S/. [Monto Inicial]. ¿Desea generar una solicitud de ampliación de costo de obra por: S/. [Monto Exceso]?"`** | Normalización léxica (*"po"* $\rightarrow$ *"PO"*), corrección de agramaticalidad (*"ah que excedeen"* $\rightarrow$ *"a que excede en"*) y tildes. |
| **`MSG-FIJ-649`** | Confirmación | `"¿ESTÁ SEGURO DE REALIZAR ESTA ACCIÓN? Al aceptar, se registrará el formulario"` | **`"¿Está seguro de realizar esta acción? Al aceptar, se registrará el formulario."`** | Uso de mayúsculas y minúsculas normativas y puntuación de cierre de oración. |
| **`MSG-FIJ-650`** | Éxito | N/A (AS IS disperso en múltiples ventanas) | **`"Operación Exitosa: Se registró la solicitud correctamente. Código de Solicitud: [NRO_SOLICITUD]"`** | Consolidación unificada de mensaje de éxito y código generado en un único modal con reseteo automático. |

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`btnAceptar` (Botón al Pie de Grilla):**
  * *Función Operativa:* Punto único de confirmación y disparo transaccional.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Comportamiento:* Llama al endpoint de validación previa en el backend. Deriva la pantalla a `mdlMensajeInformativo` (Escenario A), `mdlExcesoPresupuestal` (Escenario B) o `mdlConfirmacionEstandar` (Escenario C).
* **`mdlExcesoPresupuestal` (Modal de Ampliación de Costo):**
  * *Función Operativa:* Exigir y capturar la evidencia y justificación del sobrecosto de materiales con textos corregidos.
  * *Validaciones:* Carga de archivo `fupEvidenciaExcel` restringida estrictamente a extensiones `.xlsx` / `.xls` y tamaño $\le 40$ MB. Campo `txtComentarioExceso` con validación de no vacío.
* **`mdlConfirmacionEstandar` (Modal con Cabecera Roja):**
  * *Función Operativa:* Solicitar confirmación final expresa a la contrata antes de persistir modificaciones cubiertas por el presupuesto cotizado.
* **`mdlCodigoSolicitud` y Cierre Estandarizado TO BE:**
  * *Función Operativa:* Presentar el código unívoco de la solicitud y garantizar la higiene de la interfaz.
  * *Comportamiento TO BE:* Al pulsar cerrar/aceptar en el diálogo final, ejecuta una limpieza completa del formulario (`resetForm()`) retornando la vista a su estado inicial vacío, evitando reenvíos accidentales.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogos modales gestionados a través de `MatDialog` de Angular Material con bloqueo estricto de backdrop (`disableClose: true`).
* **Manejo de Estado Reactivo:** Integración con servicio HTTP y Signals para manejar estados de carga (`isSubmittingSignal`).
* **Flujo de Interacción:** Tras presionar `btnAceptar`, el sistema evalúa el presupuesto. Si requiere exceso, el modal financiero orienta al usuario para adjuntar su sustento; si no requiere exceso, un diálogo limpio pide confirmación. Tras la persistencia, el modal unificado muestra el código oficial generado (ej. `201936029`) y al aceptarlo la pantalla se limpia por completo, lista para procesar una nueva solicitud.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos con Redacción Oficial TO BE)

```gherkin
@HU-FIJ-221 @smoke @happy_path @escenario_c
Escenario: Registro exitoso de solicitud estándar sin exceso con modal de cabecera roja y entrega de código (Escenario C)
  Dado que la EECC configuró movimientos dentro del presupuesto cotizado de materiales
  Cuando presiona el botón "btnAceptar" al pie de la grilla
  Entonces se despliega el modal "mdlConfirmacionEstandar" con franja superior roja mostrando:
    | Elemento UI | Valor / Texto Visible TO BE |
    | Título | "¿Está seguro de realizar esta acción?" |
    | Subtítulo | "Al aceptar, se registrará el formulario." |
    | Botón Secundario | "Cerrar" |
    | Botón Primario | "Aceptar" |
  Cuando la EECC pulsa el botón azul "Aceptar"
  Entonces el sistema persiste el lote de movimientos en "solicitud_vale_reserva" y genera el código correlativo "201936029"
  Y despliega la ventana emergente "mdlCodigoSolicitud" mostrando la etiqueta "Código de Solicitud:" y el número "201936029"
  Cuando el usuario presiona "Aceptar" en dicha ventana
  Entonces el sistema limpia y vacía automáticamente todos los campos de cabecera y la grilla de materiales retornando al estado inicial.

@HU-FIJ-221 @smoke @happy_path @escenario_b
Escenario: Registro exitoso de solicitud con exceso presupuestal y evidencia Excel de 40 MB (Escenario B)
  Dado que la EECC configuró adiciones de materiales que provocan un exceso de S/. 16,528.64 sobre el monto cotizado de S/. 4,153.24
  Y la PTR no registra solicitudes de exceso pendientes
  Cuando presiona el botón "btnAceptar" al pie de la grilla
  Entonces se despliega el modal "mdlExcesoPresupuestal" con el título "No se puede procesar la solicitud" y el desglose financiero exacto
  Cuando la EECC adjunta un archivo Excel válido de 15 MB en "fupEvidenciaExcel" bajo la etiqueta "SUBIR EVIDENCIA EXCESO"
  E ingresa la justificación "Ampliación de metrado por desvío de traza en campo" en "txtComentarioExceso"
  Y presiona el botón azul marino "¡Sí, generar solicitud!"
  Entonces el sistema sube la evidencia a Amazon S3, registra la Solicitud de Exceso y genera el código correlativo
  Y despliega el modal de confirmación unificado con el código de solicitud generado
  Y al cerrar la confirmación la pantalla se limpia y resetea automáticamente.

@HU-FIJ-221 @negative @business_rule @escenario_a
Escenario: Bloqueo informativo por existencia de solicitud de exceso pendiente de aprobación (Escenario A)
  Dado que la PTR seleccionada cuenta con una Solicitud de Exceso previa Pendiente de Aprobación por el Gestor TDP
  Cuando la EECC presiona el botón "btnAceptar" al pie de la grilla
  Entonces el sistema interrumpe la transacción de guardado
  Y despliega el modal "mdlMensajeInformativo" con el título "Mensaje Informativo" y el texto oficial TO BE "MSG-FIJ-647": "No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."
  Y al pulsar el botón "OK" se cierra el modal preservando la grilla activa sin alterar la base de datos.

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
  Cuando el usuario presiona el botón "btnCerrarConfirmacion" ("Cerrar")
  Entonces el diálogo se cierra de inmediato
  Y la pantalla mantiene intactos todos los datos ingresados en la grilla sin persistir ningún registro.
```
