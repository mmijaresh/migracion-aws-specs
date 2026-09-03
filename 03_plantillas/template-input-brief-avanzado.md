# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Instrucciones para el Analista Funcional:**
> 1. Complete esta ficha con la información del requerimiento que opera hoy en el sistema origen (Punto A).
> 2. Si no conoce algún detalle técnico, déjelo vacío o marque *Pendiente*; la IA inferirá los contratos para Spring Boot en AWS.
> 3. **Capturas de pantalla:** Puede pegar las capturas directamente en la Sección 6 de este documento (pegando la imagen, enlace de SharePoint o ruta).

---

## 1. Identificación del Requerimiento
- **Código / ID de Historia:** (Ej: `HU-PO-001` o `Pendiente`)
- **Título de la Historia:** (Ej: Crear Requerimiento de Baja de Sitio con Reubicación)
- **Sistema Origen (Legacy):** (Ej: Sites Inventory / Plan de Obras)
- **Módulo Funcional:** (Ej: Baja de Sitios)
- **Rol de Usuario (Como):** (Ej: Gestor de Desmontaje / Operador de Infraestructura)
- **Acción / Necesidad (Quiero):** (Ej: Registrar la solicitud formal de baja con reubicación y adjuntar sustento)
- **Valor / Beneficio (Para):** (Ej: Detener operaciones en el sitio origen e iniciar la aprobación para el alta en el nuevo destino)

---

## 2. Contexto Operativo y Flujo del Proceso
- **Contexto actual del negocio:** (¿Por qué ocurre este requerimiento? ¿Qué problema resuelve hoy?)
- **Paso previo en la operación:** (¿Qué tuvo que ocurrir antes para llegar a esta pantalla?)
- **Paso posterior en la operación:** (¿Quién atiende o qué módulo procesa esto una vez guardado?)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Nombre del Campo en Pantalla | Tipo de Control (Input, Switch, File, Dropdown) | ¿Es Obligatorio? | Comportamiento / Valor por Defecto / Validación |
| :--- | :--- | :--- | :--- |
| **Código Único** | Input con búsqueda | Sí | Al ingresar código válido, autocompleta el nombre de estación. |
| **Nombre Estación** | Textarea / Solo lectura | No | Solo lectura. Se llena reactivamente. |
| **Estado Global** | Switch / Badge | Sí | Debe estar en estado `Activo` para permitir el guardado. |
| **Operatividad Global** | Switch / Badge | Sí | Pasa automáticamente a `Inoperativo` si es reubicación. |
| **¿Es una reubicación?** | Toggle Switch | Sí | Switch de selección (`SÍ` / `NO`). |
| **Sustento (Reubicación)** | Carga de Archivo | Sí | Formatos: `.pdf, .doc, .docx, .xls, .xlsx`. Límite: 10 MB. |
| **Sustento (Opcional)** | Carga de Archivo | No | Formatos: `.pdf, .xls, .xlsx`. Límite: 10 MB. |
| **Comentario** | Textarea multilínea | No | Observaciones libres (máx. 500 caracteres). |

---

## 4. Reglas de Negocio y Validaciones Aplicables
- **Reglas del Glosario:** (Ej: Aplican `RN-SIT-001`, `RN-SIT-002`, `RN-SIT-003`)
- **Reglas específicas nuevas:** (Ej: Propietario de servicio debe ser estrictamente TDP)
- **Habilitación de botones:** (Ej: El botón GUARDAR permanece inactivo hasta completar campos obligatorios)

---

## 5. Mensajería Esperada
- **Mensaje de Éxito:** `MSG-SUC-010` (o texto descriptivo)
- **Mensaje de Confirmación / Modal:** `MSG-CNF-010` (o texto descriptivo)
- **Mensajes de Error / Bloqueo:** `MSG-ERR-010`, `MSG-ERR-011`, `MSG-ERR-012`

---

## 6. Evidencias Visuales (Capturas Legacy / Mockups)

- **Referencia Visual 01:**
  - **Título / Pantalla:** Formulario de Creación de Solicitud en Sistema Legacy
  - **Archivo en `assets/`:** `solicitud_de_baja_sitio.png`
  - **Descripción de lo que se ve:** (Inputs, botones, switches, textos de validación).
  - **¿Qué debe cambiar o mantenerse en el nuevo sistema?:** (Ej: Mantener la misma lógica de validación).

---

## 7. Referencias Documentales
- **URL Sistema Actual:** `https://siteinventory.plandeobras.com/removal-site/`
- **Ticket / Jira:** `REQ-MIG-042 / JIRA-8910`
