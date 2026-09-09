# Reglas de Negocio: Dominio Ticketera (RN-TIC)

> Reglas específicas aplicables al dominio Ticketera / Mesa de Ayuda y Operaciones.  
> **Prefijo Oficial:** `RN-TIC-XXX`

---

### `RN-TIC-001`: SLA de Primer Contacto
* **Descripción:** El primer contacto con el cliente debe realizarse dentro de 4 horas hábiles desde la creación del ticket.
* **Tipo:** Regla de tiempo de atención / No funcional / SLA.
* **Mensaje Asociado:** `MSG-TIC-001`.

### `RN-TIC-002`: Validación de Cierre con Resolución
* **Descripción:** Ningún ticket puede transicionar a estado `CERRADO` o `RESUELTO` sin haber registrado la tipificación del motivo y el informe o comentario de resolución.
* **Tipo:** Bloqueante funcional.
