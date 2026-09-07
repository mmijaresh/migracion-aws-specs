# Reglas de Negocio: Sites Inventory (RN-SIT)

> Reglas específicas del dominio Site / Sites Inventory

---

### `RN-SIT-001`: Formato de Código Único
* **Descripción:** El `Código Único` del sitio debe cumplir la expresión regular: `^[A-Z]{2}\d{5}$` (ej: `LA00123`).
* **Validación:** Rechazar entradas que no cumplan el regex con `MSG-SIT-ERR-001`.

### `RN-SIT-002`: Condición de eliminación de Req. Alta
* **Descripción:** No se puede eliminar una solicitud de alta cuyo estado sea distinto a `Por asignar`.

### `RN-SIT-003`: Condición de sustitución de Candidato
* **Descripción:** La sustitución de un candidato sólo es posible cuando el estado del sitio esté `Asignado` y exista registro de la cadena de custodia.

### `RN-SIT-004`: Plazo para subsanación documental en B&S
* **Descripción:** El período límite para subsanación documental posterior al P.E.S. es de 15 días hábiles; pasado ese plazo la solicitud se archiva o se requiere re-apertura por validación manual.

