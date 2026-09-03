# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas
## Requerimiento: Crear Solicitud de Baja de Sitio con Reubicación (HU-PO-001)

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `Site` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-02  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PO-001`  
  *(⚠️ En el borrador original lo dejaron vacío como `(Ej: US-001 o Pendiente)`).*
- **Título de la Historia:** Crear Requerimiento de Baja de Sitio con Reubicación  
  *(⚠️ En el borrador original decía genéricamente `(Ej: Baja de Sitio en Plataforma de Operaciones)`).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: `SOL. BAJA SITIO`)  
  *(✅ Identificado en el texto del flujo y en la captura de pantalla).*
- **Módulo Funcional:** `Baja de Sitios / Reubicaciones`  
  *(✅ Módulo indicado en el borrador).*
- **Rol de Usuario (Como):** Gestor de Desmontaje / Operador de Infraestructura  
  *(⚠️ El funcional mencionó "gestor de desmontaje" en la narrativa, pero en la cabecera dejó `(Ej: Operador de Red N2)`).*
- **Acción / Necesidad (Quiero):** Registrar una solicitud formal de baja de sitio bajo la casuística de reubicación permanente, validando la titularidad TDP y adjuntando el sustento técnico obligatorio.  
  *(⚠️ En el borrador dejaron el ejemplo genérico `(Ej: Realizar la baja lógica...)`)*.
- **Valor / Beneficio (Para):** Detener la operación técnica del nodo origen de forma controlada, marcar la inoperatividad transitoria y derivar el expediente a los Comités de Revisión para el posterior alta del nodo en el nuevo predio.  
  *(⚠️ En el borrador dejaron el ejemplo genérico `(Ej: Actualizar el inventario operativo...)`)*.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  La necesidad que tiene el gestor de desmontaje es reubicar el sitio. Por esa razón genera la solicitud de baja de sitio con reubicación. Debe llenarse todos los campos solicitados con datos correctos y verídicos para que sea aceptado por el sistema.
- **Paso previo en la operación (⚠️ FALTA AGREGAR POR EL FUNCIONAL):**  
  El funcional no indicó cómo llega el usuario a esta pantalla.  
  *(Deducción lógica pendiente de confirmación: El gestor busca previamente el sitio en la bandeja de inventario y hace clic en el botón de acción `SOL. BAJA SITIO`)*.
- **Paso posterior en la operación (⚠️ FALTA AGREGAR POR EL FUNCIONAL):**  
  El funcional no detalló quién atiende la solicitud una vez guardada.  
  *(Deducción lógica pendiente de confirmación: La solicitud pasa al módulo de Comités de Revisión para dictamen técnico y financiero, y luego a Búsqueda y Saneamiento)*.

- **Premisa de Estado Operativo:**  
  Solo se puede gestionar la solicitud si el sitio está en estado `ACTIVO`. Si el sitio no está activo, el formulario no permite realizar ninguna acción (bloqueo preventivo de controles).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Único** | Input con búsqueda / autocompletado | **Sí** | El usuario digita el código (ej: `SM00484`). Al ser válido, resuelve el nombre de estación. | ⚠️ **Contradicción en el borrador:** En la sección 5 pusieron *"Solo lectura"*, pero en el flujo y en la imagen se digita. Se confirma que es **editable con autocompletado**. |
| **Ayuda Contextual** | Microtexto informativo | No | Muestra *"Propietario de Servicio debe ser TDP."* debajo del código. | ⚠️ **Falta agregar:** No indicaron si cambia a color rojo si el propietario no es TDP. |
| **Nombre Estación** | Textarea / Solo lectura | No | Solo lectura. Se autocompleta con el nombre del nodo (ej: `REP_SAN_FERNANDO`). | ✅ **Dato completo.** |
| **Estado Global** | Badge / Switch (Verde) | **Sí** | Debe estar en `Activo` para permitir continuar. | ✅ **Dato completo.** |
| **Operatividad Global**| Badge / Switch (Gris) | **Sí** | Al marcar reubicación, pasa automáticamente a `Inoperativo`. | ✅ **Dato completo.** |
| **¿Es una reubicación?**| Toggle Switch | **Sí** | Switch interactivo (`Reubicación`). Habilitado por defecto en este flujo. | ✅ **Dato completo.** |
| **Sustento (Reubicación)**| Uploader de Archivo | **Sí** | Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Límite máximo: **10 MB**. Botón *Elegir archivo*. | ✅ **Dato completo.** |
| **Sustento (Opcional)** | Uploader de Archivo | No | Formatos: `.pdf, .xls, .xlsx`. Límite: 10 MB. Carga adicional voluntaria. | ✅ **Dato completo.** |
| **Comentario** | Textarea multilínea | No | Observaciones libres del gestor (máx. 500 caracteres). | ✅ **Dato completo.** |
| **Botón GUARDAR** | Botón Primario (Submit)| **Sí** | Abre modal de confirmación `MSG-CNF-010`. | ⚠️ **Falta agregar:** Confirmar si permanece inactivo/deshabilitado visualmente hasta adjuntar el sustento obligatorio. |

> 🚫 **Fuera de Alcance para esta HU:** En la referencia visual legacy, el alcance de esta historia termina estrictamente en el botón **GUARDAR**. Todo el apartado inferior rotulado como *"PROPIETARIO / SERVICIO / Tipo de Adquisición"* **NO aplica ni forma parte de este requerimiento**.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(En el borrador original dejaron las reglas como `(Ej: Aplican RN-SIT-001...)` sin vincular. Aquí quedan mapeadas al catálogo oficial del dominio **Site**):*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-001`** | **Estados permitidos para Baja** | Solo sitios en estado `ACTIVO` o `SUSPENDIDO` permiten registrar solicitud. Si está `INACTIVO`, se bloquea. | ⚠️ ¿Qué ocurre si el sitio está en estado `EN_EVALUACION_BAJA` (ya tiene solicitud previa)? |
| **`RN-SIT-002`** | **Titularidad del Servicio** | El propietario del servicio debe ser estrictamente `TDP`. | ⚠️ ¿Existe algún perfil supervisor con permiso de excepción si el propietario es un tercero con convenio? |
| **`RN-SIT-003`** | **Sustento Obligatorio** | La carga de archivo de sustento es obligatoria si `esReubicacion = true` (máx. 10 MB). | ✅ Validado y completo. |
| **`RN-SIT-004`** | **Inoperatividad Automática** | La operatividad global se fuerza a `INOPERATIVO`. | ✅ Validado y completo. |

---

## 5. Mensajería Esperada (Catálogo Oficial del Dominio Site)

- **Mensaje de Éxito:** `MSG-SUC-010`  
  *Texto oficial:* *"El sitio {sitio_id} - {nombre_sitio} ha sido dado de baja correctamente."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-010`  
  *Texto oficial:* *"¿Está seguro de que desea dar de baja el sitio {nombre_sitio}? Esta acción suspenderá su operación."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-010`: *"El sitio seleccionado no se encuentra en un estado válido para realizar la baja o el propietario no corresponde a TDP."*
  - `MSG-ERR-011`: *"No es posible dar de baja el sitio {sitio_id} porque mantiene servicios activos de terceros."*
  - `MSG-ERR-012`: *"El sustento de reubicación es obligatorio y debe cumplir con las extensiones permitidas (máx. 10MB)."*
- ⚠️ **Mensajes faltantes en el borrador:**
  - ¿Qué mensaje mostrar si el código de sitio no existe en inventario? *(Se sugiere `MSG-ERR-040`: "El sitio con código {codigo} no fue encontrado.")*.
  - ¿Qué mensaje mostrar si el archivo adjunto está corrupto o excede 10 MB? *(Se sugiere detallar validación en línea en el uploader)*.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario As-Is en Sistema Legacy
* **Archivo local:** [`assets/solicitud_de_baja_sitio.png`](assets/solicitud_de_baja_sitio.png)  
  *(⚠️ En el borrador original venía un enlace a SharePoint privado con espacios y caracteres especiales; se respaldó localmente en la carpeta de la historia).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Formulario modal de creación en *Sites Inventory*. Contiene el campo de código único editable con autocompletado reactivo del nombre de estación (`REP_SAN_FERNANDO`), texto de ayuda de validación TDP, switch de estado global `Activo`, switch de operatividad global `Inoperativo`, switch de `Reubicación` activado, uploader de sustento técnico obligatorio con formato y peso especificado, sustento opcional, caja de comentarios y botón `GUARDAR`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma experiencia modal simplificada en Angular 17+.

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:**  
  En el borrador funcional dejaron la Referencia 02 como plantilla sin llenar (`mockup_modal_confirmacion_baja.png`). **No adjuntaron el mockup To-Be del modal de confirmación ni el prototipo final.**

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (✅ Entregada):** `https://siteinventory.plandeobras.com/removal-site/`
- **Jira / Ticket Origen:** `REQ-MIG-042 / JIRA-8910`  
  *(⚠️ Pendiente confirmar ID definitivo de Jira para este sprint)*.
- **Figma / UX:** *(⚠️ No proporcionado por el equipo de diseño)*.
