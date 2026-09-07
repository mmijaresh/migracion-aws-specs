# Dominio de Negocio: Fija

> **Prefijo Oficial de Reglas:** `RN-FIJ-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-FIJ-XXX`

## Alcance
El dominio Fija cubre servicios y elementos de la red fija: órdenes de instalación, modificaciones de plan y gestión de ítems relacionados al servicio fijo del cliente.

## Ejemplo de Reglas (Plantilla)
### `RN-FIJ-001`: Validación de Ítem Plan
* **Descripción:** El `Ítem Plan` asignado debe existir y estar en estado `PLAN_ACTIVO` en el catálogo regional.
* **Tipo:** Bloqueante.
* **Mensaje Asociado:** `MSG-FIJ-001`.

## Mensajes de ejemplo
| Código | Texto | Contexto |
| :--- | :--- | :--- |
| `MSG-FIJ-001` | `El Ítem Plan no existe o no está activo en la región seleccionada.` | Validación de ingreso de plan |

