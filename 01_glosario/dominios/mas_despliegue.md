# Dominio de Negocio: Más Despliegue

> **Prefijo Oficial de Reglas:** `RN-MAS-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-MAS-XXX`

## Alcance
Orquestación masiva de despliegues y campañas de trabajo. Coordina lotes, programaciones y ejecución en múltiples regiones y dominios.

## Ejemplo de Regla
### `RN-MAS-001`: Consistencia de Lote
* **Descripción:** Un lote de despliegue no puede contener `Ítem Plan` con estados contradictorios (ej: `CANCELADO` y `EN_EJECUCION`).
* **Tipo:** Validación/Transición.
* **Mensaje Asociado:** `MSG-MAS-001`.

