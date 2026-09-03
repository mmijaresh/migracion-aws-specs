# Reglas de Negocio: Dominio Fija (RN-FIJ)

> Reglas específicas aplicables al dominio Fija / Plan Obra 2.0

---

### `RN-FIJ-001`: Integración SISEGO - SMART
* **Descripción:** Validar código CL y trama de retorno en integración con SISEGO / SMART. Si la validación falla, el flujo debe detenerse y retornar `MSG-FIJ-001`.
* **Tipo:** Validación de integración.

### `RN-FIJ-002`: Aprobación de Cotización
* **Descripción:** Toda cotización emitida por EECC requiere aprobación explícita de `Gestor Integratel` antes de solicitar OC.
* **Tipo:** Bloqueante / Autorización.

### `RN-FIJ-003`: Confirmación de Vale de Reserva (VR)
* **Descripción:** Antes de proceder a liquidación, debe existir confirmación válida del Vale de Reserva (VR); en su ausencia, bloquear la liquidación.
* **Tipo:** Condición previa a liquidación.

