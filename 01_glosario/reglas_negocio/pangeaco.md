# Reglas de Negocio: Dominio Pangeaco (RN-PAN)

> Reglas específicas aplicables al dominio Pangeaco (cableado de edificios, jerarquías Itemplan Madre/Hija, órdenes de pedido y auditoría histórica)

---

### `RN-PAN-001`: Jerarquía Itemplan Madre/Hija
* **Descripción:** Un Itemplan HIJA sólo puede existir vinculado a su Itemplan MADRE y debe exponer explícitamente la referencia al código y nombre de su Obra Madre en las bandejas de consulta.
* **Tipo:** Integridad referencial y trazabilidad.

### `RN-PAN-002`: Certificación Económica Centralizada
* **Descripción:** La certificación económica macro (actas y órdenes de compra SAP) se consolida sobre el Itemplan MADRE; el Itemplan HIJA aporta el avance físico, evidencias de campo y órdenes de pedido (`PO`) valorizadas.
* **Tipo:** Regla de certificación.

### `RN-PAN-003`: Aprobación Multinivel para Acta IP MADRE
* **Descripción:** Las actas del Itemplan MADRE requieren y exhiben en su bitácora la cadena de aprobaciones multinivel (EECC $\rightarrow$ Jefe de Obra $\rightarrow$ Gerente) con estampas de tiempo.
* **Tipo:** Control de gobernanza / Auditoría.

### `RN-PAN-004`: Valorización Diferenciada de Orden de Pedido (PO) por Área (`MAT` vs. `MO`)
* **Descripción:** En la consulta de detalle de una PO, el sistema discrimina según el tipo de área: para Mano de Obra (`MO`) exhibe Partida, Baremo, Precio, Cantidad Inicial/Final y Total (`Baremo * Precio * Cantidad Final`); para Materiales (`MAT`) exhibe Material, Descripción, Unidad de Medida (`UDM`), Precio, Cantidad Inicial/Final y Total (`Precio * Cantidad Final`).
* **Tipo:** Cálculo y presentación técnico-económica.

### `RN-PAN-005`: Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)
* **Descripción:** Toda operación de consulta de bandeja o apertura de ficha de detalle individual (`Detalle Consulta`) debe ser 100% idempotente y de solo lectura. Queda prohibido ejecutar transiciones automáticas de estado o escrituras secundarias al consultar un registro.
* **Tipo:** Invariante de arquitectura Read-Only.

### `RN-PAN-006`: Consolidación de Costo Total en Bandeja de Validación Excluyendo POs Canceladas
* **Descripción:** El monto `Total` mostrado en la Bandeja de Validación de Obras equivale a la suma de los montos finales (`montoFinal`) de todas las Órdenes de Pedido de Materiales (`MAT`) y Mano de Obra (`MO`) asociadas al Itemplan, excluyendo estrictamente aquellas POs que se encuentren en estado cancelado o anulado.
* **Tipo:** Cálculo financiero y consistencia de datos.

### `RN-PAN-007`: Clasificación de Estado de Nivel de Validación e Indicador de Quiebre
* **Descripción:** En la Bandeja de Validación de Obras, el nivel de revisión se clasifica explícitamente en `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO` o `PENDIENTE`. Cuando el registro presenta indicador de quiebre activo, se debe exponer de forma visible la alerta junto con el motivo del quiebre, el usuario responsable y la fecha de registro.
* **Tipo:** Regla de auditoría y visualización operativa.

### `RN-PAN-008`: Visibilidad de Solicitudes de Certificación OC Condicionada a Firma Completa
* **Descripción:** En las bandejas administrativas de Solicitudes de OC (OPEX y CAPEX), toda solicitud cuya transacción sea `CERTIFICACION OC` requiere haber completado satisfactoriamente el circuito de firmas digitales del acta para figurar en el listado.
* **Tipo:** Gobernanza administrativa y filtro de negocio.

### `RN-PAN-009`: Cálculo Financiero de Equivalencia `P`, `Q` y `P*Q` en Solicitudes OC
* **Descripción:** Para cada solicitud de OC de Obra Madre, el `Costo Total` (`P*Q`) equivale a la sumatoria de los costos unitarios de mano de obra de sus posiciones asociadas; `P` corresponde al preciario unitario del contrato de la Obra Madre, y `Q` se calcula dividiendo el `Costo Total` entre `P` redondeado a 2 decimales (`ROUND(Costo Total / P, 2)`).
* **Tipo:** Cálculo financiero SAP.

### `RN-PAN-010`: Segregación Presupuestaria y Contable OPEX vs. CAPEX
* **Descripción:** Las consultas de Solicitudes de OC de Obra Madre se segregan según el tipo de presupuesto del subproyecto: la vista **OPEX** exhibe obligatoriamente `CeCo`, `Cuenta`, `Área Funcional` y `Línea OPEX`, mientras que la vista **CAPEX** exhibe los elementos de inversión `PEP1` y `PEP2` bajo permiso específico.
* **Tipo:** Regla contable y de control de acceso.

### `RN-PAN-011`: Enrutamiento y Visibilidad de Bandeja de Aprobación de Acta por Rol, Subproyecto y Etapa de Firma
* **Descripción:** La Bandeja de Aprobación de Acta filtra las solicitudes de tipo `CERTIFICACION OC` según el perfil del usuario: el perfil Administrador (`idPerfil = 1`) visualiza la totalidad de registros y etapas, mientras que los demás perfiles visualizan únicamente los subproyectos asignados a su rol (`rol_x_subproyecto` y `usuario_x_rol`) en la etapa correspondiente (`idEstadoFirma = 1` para Jefe EECC / Rol 3; `idEstadoFirma = 2` para Jefe de Obra / Rol 2; `idEstadoFirma = 4` para Gerente / Rol 1).
* **Tipo:** Regla de gobernanza y autorización por etapa.

### `RN-PAN-012`: Disponibilidad y Descarga Segura de Documento de Acta Oficial de Obra Madre
* **Descripción:** La acción de descarga directa del documento oficial de acta de obra (en formato PDF o archivo comprimido histórico de sustento) está condicionada a la existencia previa del expediente documental debidamente registrado y custodiado en el repositorio de almacenamiento cloud. Si la Obra Madre no cuenta con un acta emitida (ej. en fases operativas iniciales como `REGISTRADO` o `LIQUIDADO`), el control de descarga se expone deshabilitado o con un indicador de estado "Sin Acta" acompañado de un tooltip explicativo. Para las obras que sí cuentan con acta, la descarga se efectúa de manera directa hacia el navegador del usuario mediante un canal seguro de solo lectura, preservando la inmutabilidad documental y el formato de archivo original.
* **Tipo:** Regla de disponibilidad y seguridad documental.

