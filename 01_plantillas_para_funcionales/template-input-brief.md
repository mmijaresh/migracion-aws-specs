# [INPUT BRIEF] Ficha de Levantamiento para Historia de Usuario

> **Instrucciones para el Analista Funcional:**
> 1. Complete este formulario con la información del requerimiento.
> 2. Si aplica una regla de negocio o mensaje del glosario, indique su código (ej: `RN-SIT-001`, `MSG-ERR-010`).
> 3. Si tiene capturas de la plataforma actual o mockups, guárdelas en la carpeta `02_assets_capturas/` e indíquelas en la Sección 7.

---

## 1. Identificación y Definición
- **Código / ID de Historia:** (Ej: `US-001` o `Pendiente`)
- **Título de la Historia:** (Ej: Baja de Sitio en Plataforma de Operaciones)
- **Módulo / Plataforma:** (Ej: Gestión de Infraestructura / Sitios)
- **Rol de Usuario (Como):** (Ej: Operador de Red N2 / Administrador de Infraestructura)
- **Acción / Necesidad (Quiero):** (Ej: Realizar la baja lógica y operativa de un sitio de red)
- **Valor / Beneficio (Para):** (Ej: Actualizar el inventario operativo y suspender los costos de mantenimiento asociados)

---

## 2. Contexto y Detalle de la Necesidad
- **Contexto operativo:** (Describa brevemente la situación actual y por qué se origina la necesidad de cambio)
- **Objetivo de la solución:** (Qué debe ocurrir en el sistema al completarse la acción)

---

## 3. Reglas de Negocio y Validaciones Aplicables
- **Reglas del Glosario:** (Ej: Aplican `RN-SIT-001`, `RN-SIT-002`, `RN-SIT-003`)
- **Reglas específicas nuevas:** (Si hay alguna condición particular no contemplada en el glosario, descríbala aquí)
- **Restricciones de permisos / roles:** (Ej: Solo usuarios con rol `OPERADOR_ADMIN_SITIOS`)

---

## 4. Flujo Operativo Paso a Paso

### 4.1 Flujo Principal (Happy Path)
1. El usuario accede al detalle del sitio seleccionado.
2. Hace clic en el botón de acción "Dar de baja".
3. El sistema valida los estados y servicios activos.
4. El sistema presenta el modal de confirmación solicitando el motivo obligatorio.
5. El usuario ingresa la justificación y presiona "Confirmar Baja".
6. El sistema procesa la baja, cambia el estado y muestra mensaje de éxito.

### 4.2 Flujos Alternativos y Excepciones
- **Cancelación:** Si el usuario cancela en el modal, se cierra la ventana y el sitio permanece sin cambios.
- **Validación fallida:** Si no ingresa el mínimo de caracteres en el motivo, el botón de confirmar permanece deshabilitado.
- **Error por servicios activos:** Si el sitio tiene servicios vinculados, se bloquea la acción y se muestra mensaje de error.

### 4.3 Mensajes Esperados (Códigos del Glosario o Texto)
- **Mensaje de Éxito:** `MSG-SUC-010`
- **Mensaje de Confirmación:** `MSG-CNF-010`
- **Mensaje de Error / Bloqueo:** `MSG-ERR-011`, `MSG-ERR-012`

---

## 5. Datos y Parámetros en Pantalla
- **Campos visibles:**
  - Código del Sitio (Solo lectura)
  - Nombre del Sitio (Solo lectura)
  - Estado Actual (Badge)
  - Motivo de la Baja (Campo de texto multilínea, obligatorio, mín. 20 caracteres)
- **Cambio de Estados:**
  - Estado Inicial: `ACTIVO` o `SUSPENDIDO`
  - Estado Final: `DADO_DE_BAJA`

---

## 6. Aspectos Técnicos e Integraciones (Lo que se conozca)
- **Servicio / API:** `POST /api/v1/sitios/{id}/baja` (o indicar *Pendiente de definición técnica*)
- **Sistemas Externos / Eventos:** Emisión de evento a Kafka para notificar a Facturación y Monitoreo.
- **Dependencias con otras US:** (Ej: Depende de `US-000` Búsqueda y Detalle de Sitios)

---

## 7. Referencias Visuales y Capturas (Legacy / Mockups)
*(Agregue tantas capturas como sean necesarias para ilustrar el requerimiento)*

- **Referencia Visual 01:**
  - **Título / Pantalla:** (Ej: Detalle de Sitio y Menú de Acciones en Sistema Antiguo)
  - **Archivo en `02_assets_capturas/`:** `legacy_detalle_sitio_baja.png`
  - **Tipo de Referencia:** `[Sistema Actual - As-Is]` / `[Mockup Propuesto - To-Be]`
  - **Descripción Funcional de la Imagen:** (Explique qué se visualiza en la captura: botones relevantes, tablas, columnas, estados o formularios que la IA o el desarrollador deban entender).
  - **Comportamiento / Cambios Requeridos:** (Indique qué debe cambiar, qué se elimina o qué se mantiene de esta pantalla en la nueva plataforma en AWS).

- **Referencia Visual 02:**
  - **Título / Pantalla:** (Ej: Modal de Confirmación y Justificación de Baja)
  - **Archivo en `02_assets_capturas/`:** `mockup_modal_confirmacion_baja.png`
  - **Tipo de Referencia:** `[Mockup Propuesto - To-Be]`
  - **Descripción Funcional de la Imagen:** (Detalle los campos nuevos, validaciones en vivo, botones de acción y textos de confirmación).
  - **Comportamiento / Cambios Requeridos:** (Reglas de habilitación de botones, mensajes de alerta o transiciones visuales).

---

## 8. Referencias Documentales
- **Figma:** (URL o N/A)
- **Documento Origen / Jira:** (Ej: `REQ-MIG-042` / `JIRA-8910`)
