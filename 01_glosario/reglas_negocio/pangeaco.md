# Reglas de Negocio: Dominio Pangeaco (RN-PAN)

> Reglas específicas aplicables al dominio Pangeaco (cableado de edificios, jerarquías Itemplan)

---

### `RN-PAN-001`: Jerarquía Itemplan Madre/Hija
* **Descripción:** Un Itemplan HIJA sólo puede existir si su Itemplan MADRE está activo y en estado permitido para derivaciones.
* **Tipo:** Integridad referencial.

### `RN-PAN-002`: Certificación Económica Centralizada
* **Descripción:** La certificación económica (actas, cierre financiero) se realiza exclusivamente sobre el Itemplan MADRE; Itemplan HIJA aporta evidencia pero no certifica por separado.
* **Tipo:** Regla de certificación.

### `RN-PAN-003`: Aprobación Multinivel para Acta IP MADRE
* **Descripción:** Actas del Itemplan MADRE requieren aprobaciones multinivel (Pangea, Jefe TOP, Gerente TOP) según monto y criticidad.
* **Tipo:** Control de gobernanza / Aprobación.

