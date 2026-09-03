# Catálogo Central: Reglas de Negocio Globales

> Archivo centralizado con reglas de negocio aplicables a todo el ecosistema HubLean / Plan de Obras.

---

### `RN-GLO-001`: Secuencia obligatoria de estados del Itemplan
* **Descripción:** El ciclo de vida de un Itemplan debe seguir estrictamente la secuencia: Pre-registro -> Cotización -> Validación Cotización -> Solicitud OC -> Atención OC -> Diseño -> Licencias -> VR (Vale de Reserva) -> Liquidación -> Validación Obra -> Certificación.
* **Tipo / Severidad:** Regla global / Bloqueante para transiciones de estado.

### `RN-GLO-002`: Prerrequisito de Autenticación y Rol Activo
* **Descripción:** Todas las acciones críticas (Aprobación de cotización, emisión de OC, certificación) requieren autenticación y rol activo en el módulo `usuarios` (ej: `Gestor Integratel`, `EECC`, `GETEC`).
* **Validación:** El sistema debe verificar `roles` y `scopes` desde el token JWT.

### `RN-GLO-003`: Hitos Documentales Obligatorios
* **Descripción:** Para avanzar a ejecución, el Itemplan debe contar con `Expediente de Diseño` completo. Para el cierre y certificación debe existir `Expediente de Término` con comprobantes y actas.

### `RN-GLO-004`: Interacción Económica Asíncrona
* **Descripción:** Todas las transacciones económicas que involucren GETEC / SAP deben realizarse asíncronamente mediante orquestación RPA y mensajería con confirmación de reconciliación (ej: petición -> respuesta confirmada por RPA/SAP).
* **Tipo / Severidad:** Integración / Resiliencia.

