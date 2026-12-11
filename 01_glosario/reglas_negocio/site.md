# Reglas de Negocio: Dominio Site (RN-SIT)

> Catálogo oficial y unificado de reglas de negocio para el dominio **Site** (Sites Inventory / Plan de Obras).  
> **Microservicio Destino en AWS:** `ms-sitios-inventory`  
> **Prefijo Oficial:** `RN-SIT-XXX`

---

## 1. Reglas Generales de Inventario y Validación

### `RN-SIT-001`: Formato de Código Único y Estados Permitidos
* **Descripción:** 
  1. El `Código Único` del sitio debe cumplir estrictamente con la expresión regular: `^[A-Z]{2}\d{5}$` (ej: `LA00123`, `SM00484`).
  2. Para operaciones de baja o modificación de estado, solo los sitios cuyo estado actual sea `ACTIVO` o `SUSPENDIDO` pueden ser objeto de solicitud. Sitios en estado `INACTIVO`, `DADO_DE_BAJA` o `EN_MIGRACION` bloquean inmediatamente el flujo.
* **Tipo / Severidad:** Bloqueante funcional (UI y Backend).
* **Mensajes Asociados:** `MSG-SIT-ERR-001`, `MSG-ERR-010`.

### `RN-SIT-002`: Validación de Titularidad y Propietario del Servicio (TDP)
* **Descripción:** El propietario del servicio del sitio debe ser estrictamente `TDP` (Telefónica / Operador Titular). Si pertenece a un operador tercero sin convenio activo, la operación queda bloqueada. Para solicitudes de alta, no se puede eliminar una solicitud cuyo estado sea distinto a `Por asignar`.
* **Tipo / Severidad:** Bloqueante funcional.
* **Mensajes Asociados:** `MSG-ERR-011`, `MSG-ERR-010`.

### `RN-SIT-003`: Sustento Técnico Obligatorio para Reubicación / Cadena de Custodia
* **Descripción:** 
  1. Al solicitar la baja bajo la casuística de reubicación, la carga del archivo de sustento técnico es estrictamente obligatoria (formatos permitidos: `.pdf, .doc, .docx, .xls, .xlsx`, tamaño máximo: **10 MB**).
  2. Para procesos de sustitución de candidato, sólo es posible cuando el estado del sitio esté `Asignado` y exista registro formal de la cadena de custodia.
* **Tipo / Severidad:** Validación obligatoria de formulario y backend.
* **Mensaje Asociado:** `MSG-ERR-012`.

### `RN-SIT-004`: Inoperatividad Automática por Reubicación / Subsanación Documental
* **Descripción:** 
  1. Al activar el switch de "Reubicación", la *Operatividad Global* del sitio pasa automáticamente a `INOPERATIVO` en la solicitud y en el registro resultante.
  2. El período límite para subsanación documental posterior al P.E.S. en B&S es de 15 días hábiles; transcurrido el plazo la solicitud se archiva.
* **Tipo / Severidad:** Transición automática de estado / Regla temporal.
* **Mensaje Asociado:** N/A (Comportamiento de sistema).

### `RN-SIT-005`: Delimitación de Alcance y Gestión de Terceros
* **Descripción:** El flujo de creación de solicitudes finaliza formalmente en la confirmación del modal y persistencia del requerimiento. La gestión y visualización de servicios vinculados de terceros queda expresamente excluida de historias transaccionales base.
* **Tipo / Severidad:** Regla de frontera de alcance / Gobernanza.
