---
id: HU-[DOMINIO]-001
title: Título provisional de la historia
epic: Nombre del Dominio / Epic
domain: sites_inventory | fija | mas_despliegue | pangeaco | ticketera
bounded_context: sites_inventory
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-001
  - RN-FIJ-001
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** YYYY-MM-DD  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-[DOMINIO]-001`  
  *(⚠️ En el borrador original lo dejaron vacío como `(Ej: US-001 o Pendiente)`).*
- **Título de la Historia:** Título descriptivo (Ej: Crear Requerimiento de Baja de Sitio con Reubicación)  
  *(⚠️ Ajustar según el input real del analista).* 
- **Sistema Origen (Legacy):** (Ej: Sites Inventory / Plan de Obras)  
  *(✅ Identificado en el texto del flujo y en la captura de pantalla si aplica).* 
- **Módulo Funcional:** (Ej: Baja de Sitios / Reubicaciones)  
  *(✅ Módulo indicado en el borrador).* 
- **Rol de Usuario (Como):** (Ej: Gestor de Desmontaje / Operador de Infraestructura)  
  *(⚠️ El funcional debe confirmar el rol exacto).* 
- **Acción / Necesidad (Quiero):** (Ej: Registrar una solicitud formal de baja de sitio y adjuntar sustento)  
  *(⚠️ El analista debe precisar texto concreto para el enunciado).* 
- **Valor / Beneficio (Para):** (Ej: Detener operaciones en el sitio origen e iniciar la aprobación para el alta en el nuevo destino)  
  *(⚠️ Ajustar según KPI / Beneficio esperado).* 

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Describa brevemente por qué ocurre este requerimiento y qué problema resuelve hoy.
- **Paso previo en la operación (⚠️ FALTA AGREGAR POR EL FUNCIONAL):**  
  Indique cómo llega el usuario a la pantalla o qué acción lo antecede.
- **Paso posterior en la operación (⚠️ FALTA AGREGAR POR EL FUNCIONAL):**  
  Indique quién o qué módulo procesa la solicitud una vez guardada.

- **Premisa de Estado Operativo:**  
  (Ej: Solo se puede gestionar la solicitud si el sitio está en estado `ACTIVO`. Si no está activo, bloquear controles.)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Código Único** | Input con búsqueda / autocompletado | **Sí** | El usuario digita el código (ej: `SM00484`). Al ser válido, resuelve el nombre de estación. | ⚠️ Indicar si debe bloquearse el guardado si no existe en inventario. |
| **Ayuda Contextual** | Microtexto informativo | No | Muestra texto de ayuda (ej: "Propietario de Servicio debe ser TDP"). | ⚠️ Definir comportamiento visual en error (color, tip). |
| **Nombre Estación** | Textarea / Solo lectura | No | Solo lectura. Se autocompleta con el nombre del nodo. | ✅ Dato entregado. |
| **Estado Global** | Badge / Switch | **Sí** | Debe estar en `Activo` para permitir continuar. | ✅ Dato entregado. |
| **Operatividad Global**| Badge / Switch | **Sí** | Al marcar reubicación, pasa automáticamente a `Inoperativo`. | ✅ Dato entregado. |
| **¿Es una reubicación?**| Toggle Switch | **Sí** | Switch interactivo (por defecto `Sí` en este flujo). | ✅ Dato entregado. |
| **Sustento (Reubicación)**| Uploader de Archivo | **Sí** | Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Límite máximo: **10 MB**. | ✅ Dato entregado. |
| **Sustento (Opcional)** | Uploader de Archivo | No | Carga adicional voluntaria (formatos: `.pdf, .xls, .xlsx`). | ✅ Dato entregado. |
| **Comentario** | Textarea | No | Observaciones libres del gestor (máx. 500 caracteres). | ✅ Dato entregado. |
| **Botón GUARDAR** | Botón Primario (Submit)| **Sí** | Abre modal de confirmación (ej: `MSG-CNF-010`). | ⚠️ Definir si permanece deshabilitado hasta adjuntar sustento. |

> 🚫 **Fuera de Alcance para esta HU:** Detalle explícito de qué se excluye del alcance funcional (ej: edición de owner / servicio si aplica).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapear las reglas del catálogo `01_glosario/reglas_negocio/` y anotar lo que falta)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-001`** | **Estados permitidos** | Solo sitios en `ACTIVO` o `SUSPENDIDO` permiten registrar solicitud. | ⚠️ Definir comportamiento frente a solicitudes previas. |
| **`RN-SIT-002`** | **Titularidad del Servicio** | Propietario debe ser `TDP`. | ⚠️ Confirmar excepciones administrativas si las hay. |
| **`RN-SIT-003`** | **Sustento Obligatorio** | Si `esReubicacion = true` el sustento es obligatorio (máx. 10MB). | ✅ Validado. |
| **`RN-SIT-004`** | **Inoperatividad Automática** | Operatividad pasa a `INOPERATIVO`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-010`  
  *Texto oficial:* *"El sitio {sitio_id} - {nombre_sitio} ha sido dado de baja correctamente."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-010`  
  *Texto oficial:* *"¿Está seguro de que desea dar de baja el sitio {nombre_sitio}? Esta acción suspenderá su operación."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-010`: *"El sitio seleccionado no se encuentra en un estado válido para realizar la baja o el propietario no corresponde a TDP."*
  - `MSG-ERR-011`: *"No es posible dar de baja el sitio {sitio_id} porque mantiene servicios activos de terceros."*
  - `MSG-ERR-012`: *"El sustento de reubicación es obligatorio y debe cumplir con las extensiones permitidas (máx. 10MB)."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-ERR-040`: "El sitio con código {codigo} no fue encontrado." (recomendado para búsqueda por código)

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario As-Is en Sistema Legacy
* **Archivo local:** [`assets/solicitud_de_baja_sitio.png`](assets/solicitud_de_baja_sitio.png)  
  *(⚠️ Si el recurso estaba en SharePoint, respáldelo localmente en `04_borradores/<ID>/assets/`).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Breve descripción de lo que muestra la captura: inputs principales, uploader, switches y botones.
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma UX simplificada en Angular 17+.

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (si aplica):** `https://...`  
- **Jira / Ticket Origen:** `REQ-XXX / JIRA-YYYY`  
- **Figma / UX:** (enlace o `Pendiente`)

