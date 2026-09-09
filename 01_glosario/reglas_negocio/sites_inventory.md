# Reglas de Negocio: Sites Inventory (RN-SIT)

> ℹ️ **Nota de Unificación:** Este archivo se mantiene por compatibilidad histórica. El catálogo canónico del dominio se encuentra centralizado en [`site.md`](site.md).

---

### `RN-SIT-001`: Formato de Código Único y Estados Permitidos
* **Descripción:** El `Código Único` del sitio debe cumplir la expresión regular: `^[A-Z]{2}\d{5}$` (ej: `LA00123`). En bajas, el sitio debe estar `ACTIVO` o `SUSPENDIDO`.
* **Validación:** Rechazar entradas que no cumplan el regex con `MSG-SIT-ERR-001` / `MSG-ERR-010`.

### `RN-SIT-002`: Condición de eliminación de Req. Alta y Titularidad TDP
* **Descripción:** No se puede eliminar una solicitud de alta cuyo estado sea distinto a `Por asignar`. El propietario del servicio debe ser `TDP`.

### `RN-SIT-003`: Condición de sustitución de Candidato y Sustento Obligatorio
* **Descripción:** La sustitución de un candidato sólo es posible cuando el estado del sitio esté `Asignado`. En reubicaciones, el sustento técnico es mandatorio (máx 10 MB).

### `RN-SIT-004`: Plazo para subsanación documental en B&S e Inoperatividad
* **Descripción:** El período límite para subsanación documental posterior al P.E.S. es de 15 días hábiles. Al reubicar, la operatividad cambia a `INOPERATIVO`.
