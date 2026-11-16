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

### `RN-PAN-013`: Consulta Paginada Server-Side y Filtrado Multicriterio de Itemplans Hijos
* **Descripción:** La bandeja de consulta de Obras Hijas opera bajo el esquema de paginación en servidor (*Server-Side Pagination*) para optimizar el rendimiento y el consumo de recursos ante altos volúmenes de datos históricos. Permite filtrar combinando Código de Itemplan Hijo (máscara de 13 caracteres `YY-XXXXXXXXXX`), Proyecto, Subproyecto dependiente y selección múltiple de Estados del Plan. La grilla expone el total general de registros y el total filtrado (`recordsTotal` y `recordsFiltered`), soporta ordenamiento por columnas y refresco asíncrono sin recarga completa de la interfaz.
* **Tipo:** Regla de rendimiento y visualización operativa.

### `RN-PAN-014`: Trazabilidad Cronológica de Transición de Estados del Itemplan Hijo
* **Descripción:** El modal de Log de Estados del Itemplan Hijo presenta la cronología inalterable de transiciones de estado ordenadas de forma ascendente (desde el estado inicial `REGISTRADO` hasta el estado más reciente), exponiendo el estado alcanzado, la estampa temporal exacta, el usuario responsable, el motivo estandarizado (o guion '-' cuando no aplique causal formal) y los comentarios u observaciones registradas, con soporte de paginación ligera y sin permitir mutaciones ni efectos secundarios sobre la base de datos.
* **Tipo:** Trazabilidad, auditoría y visualización de estados.

### `RN-PAN-015`: Trazabilidad y Consulta de Órdenes de Pedido (PO) en Estaciones
* **Descripción:** Al consultar una estación técnica (ej. Fibra Óptica `FO`) de un Itemplan Hijo, el sistema clasifica y expone de forma paralela las Órdenes de Pedido en paneles independientes para Materiales (`MAT`) y Mano de Obra (`MO`). Cada tarjeta de PO expone el código de la orden, estado operativo, empresa colaboradora responsable y monto total valorizado en Soles (S/.), permitiendo acceder a su modal de detalle con dos pestañas de solo lectura: el historial cronológico inmutable de estados de la orden (`LOG PO` con estado, estampa de tiempo y usuario registrador) y el desglose técnico-económico de ítems (`DETALLE`) calculado según `RN-PAN-004`. Se excluye cualquier acción operativa de mutación (creación, edición, cancelación o recálculo de partidas).
* **Tipo:** Regla de visualización, auditoría y control técnico-económico.

### `RN-PAN-016`: Consulta y Descarga Segura de Evidencias de Campo del Itemplan Hijo
* **Descripción:** La consulta de evidencias de campo de una Obra Hija (Itemplan) se realiza a través de un modal interactivo de solo lectura que expone la relación de archivos documentales y fotográficos vinculados a la obra. La tabla de auditoría expone el correlativo (#), la acción de descarga directa mediante enlace seguro hacia el repositorio de almacenamiento cloud (AWS S3), fecha y hora de registro, fecha y hora de última actualización, nombre del usuario que cargó el archivo, nombre del usuario que realizó la validación técnica y fecha y hora de dicha validación. Si el Itemplan no registra evidencias, se presenta un estado vacío informativo (`MSG-PAN-014`). La consulta y descarga son 100% de solo lectura e idempotentes (`RN-PAN-005`), excluyendo cualquier funcionalidad operativa de carga de archivos (cargador o zona de arrastre de archivos), edición o validación de evidencias. La visibilidad de las evidencias está sujeta al control multitenant por Empresa Colaboradora (`RN-GLO-002`).
* **Tipo:** Regla de auditoría, trazabilidad documental y disponibilidad cloud.

### `RN-PAN-017`: Ficha Técnica de Detalle Individual, Última Bitácora y Renderizado Georreferenciado en Mapa del Itemplan Hijo
* **Descripción:** La vista de Detalle Individual del Itemplan Hijo expone de forma centralizada y en modalidad estrictamente de solo lectura la ficha técnica con datos maestros de la obra (identificador Itemplan, fechas de registro y último estado, nombre del plan, subproyecto, estado actual, factor planificado/cantidad, fase, fecha de inicio y fecha prevista de ejecución), la tarjeta destacada con la descripción de la situación técnica más reciente reportada en su bitácora de campo (así como la observación técnica o el comentario de quiebre/rechazo si estuvieran activos), y el panel de ubicación con métricas geográficas y visor cartográfico interactivo posicionado en las coordenadas (Latitud y Longitud) de la obra con marcador geográfico en zoom urbano. Si la obra carece de coordenadas geográficas registradas o presenta valores fuera de rango, el visor de mapa se sustituye por un contenedor informativo con el mensaje `MSG-PAN-015` sin alterar la renderización del resto de la ficha técnica. La apertura de la vista es estrictamente idempotente y de solo lectura (`RN-PAN-005`), erradicando cualquier transición automática de estado en la base de datos (eliminando el efecto secundario legacy de pase silencioso a Terminado) y excluyendo cualquier geolocalización basada en el dispositivo del usuario. La visualización está sujeta a la segregación multitenant por Empresa Colaboradora (`RN-GLO-002`).
* **Tipo:** Visualización integral, georreferenciación y gobernanza de datos.

### `RN-PAN-018`: Consulta de Pestañas de Ciclo de Vida (Licencia, En Obra, Liquidado, Terminado) y Bitácora de Situaciones del Itemplan Hijo
* **Descripción:** En la vista de Detalle Consulta Individual del Itemplan Hijo, la sección inferior "Gestionar Obra - Situación actual de la obra" expone la navegación contextual estructurada en 4 pestañas operativas de solo lectura correspondientes a las etapas del ciclo de vida de la obra:
  1. **Pestaña `Licencia`:** Organizada por sub-pestañas de estaciones técnicas (ej. Fibra Óptica `FO`), presenta la tabla de expedientes tramitados ante entidades públicas o municipales (correlativo, entidad, número de expediente con enlace de descarga del sustento documental en almacenamiento cloud, tipo de trámite, distrito, fecha de inicio y fecha de fin), junto con el acceso a la consulta en solo lectura de los comprobantes de pago asociados (número de comprobante, fecha de emisión, monto en Soles, indicador de validación, preliquidación administrativa y enlace de descarga del comprobante). Si no existen expedientes registrados, presenta el estado vacío informativo (`MSG-PAN-016`).
  2. **Pestaña `En Obra`:** Expone el resumen de ejecución física y provee acceso al botón y modal de "Bitácora de Situaciones", el cual despliega la cronología inalterable de eventos y estados técnicos reportados en campo (correlativo, código de obra, descripción de situación del catálogo técnico/comercial, comentario detallado, enlace de descarga segura del archivo adjunto de evidencia en AWS S3, fecha de registro y usuario registrador), mostrando estado vacío informativo (`MSG-PAN-017`) en caso de no registrar situaciones.
  3. **Pestaña `Liquidado`:** Expone el resumen de pre-liquidación y liquidación técnica de la obra con acceso al visor de evidencias de campo de solo lectura (`RN-PAN-016`).
  4. **Pestaña `Terminado`:** Expone la culminación técnica con el consolidado de partidas ejecutadas por estación ancla y el costo total acumulado de las órdenes de pedido.
  Toda la navegación por estas etapas y la apertura de sus vistas modales se rigen bajo estricta inmutabilidad y solo lectura (`RN-PAN-005`), excluyendo de forma terminante cualquier funcionalidad operativa de mutación legacy (alta o guardado de expedientes, registro o eliminación de entidades, adición de comprobantes de pago, formulario de nueva bitácora, cargador de archivos comprimidos, liquidación de obra, aprobación de propuesta o recálculo de partidas). La visualización de expedientes y situaciones está sujeta a la segregación multitenant por Empresa Colaboradora (`RN-GLO-002`).
* **Tipo:** Auditoría operativa, trazabilidad de ciclo de vida e inmutabilidad de solo lectura.

### `RN-PAN-019`: Consulta de Bandeja de Validación de Obras, Estados por Niveles y Alertas de Quiebre
* **Descripción:** La Bandeja de Validación de Obras expone en modalidad estrictamente de solo lectura la relación de obras hijas en estado Pre-Liquidado, visibilizando la trazabilidad hacia su Obra Madre (`Itemplan Madre` e `IPM Nombre`), proyecto, subproyecto, empresa colaboradora (`EECC`), estado del plan, nivel de validación alcanzado (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`), cálculo consolidado del costo total (`MAT + MO`) excluyendo órdenes de pedido canceladas (`RN-PAN-006`), indicador y detalle de alerta de quiebre (`RN-PAN-007`), botones de descarga directa de evidencias de pruebas y actas custodiadas en almacenamiento cloud, y accesos de solo lectura a los modales transversales de evidencias de campo (`HU-PAN-010`) y bitácora de situaciones (`HU-PAN-012`). Se excluye de forma terminante cualquier acción operativa de mutación legacy (validación de nivel, rechazo con retorno a en obra, registro o edición de observaciones, carga o validación de evidencias, y edición de cotizaciones/partidas de PO). La visualización está sujeta a la segregación multitenant por Empresa Colaboradora (`RN-GLO-002`).
* **Tipo:** Auditoría operativa, control de gobernanza y visualización técnica.

### `RN-PAN-020`: Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación de Obra
* **Descripción:** Al consultar la auditoría técnica de una obra pre-liquidada en la Bandeja de Validación (`HU-PAN-013`), el sistema provee dos modales especializados de consulta de solo lectura:
  1. **Detalle General de Partidas:** Desglosa de forma consolidada todas las partidas asociadas a las Órdenes de Pedido vigentes de Mano de Obra (`MO`) de la obra, exponiendo el correlativo (`Nro`), código de obra (`Itemplan`), código de orden de pedido (`Código PO`), código de partida, descripción de la partida, factor de baremo, preciario unitario, cantidad final planificada, cantidad ejecutada efectiva (reconociendo la cantidad ajustada o efectiva registrada), cantidad ejecutada no efectiva y el importe total valorizado (`Baremo * Preciario * Cantidad Final`). Si la obra no registra partidas de mano de obra, se expone el estado vacío informativo `MSG-PAN-021`.
  2. **Observación de Validación en Bandeja:** Expone en un panel de texto de solo lectura la observación o justificación técnica registrada durante el proceso de validación sobre el Itemplan. Si la obra no registra observaciones históricas, se presenta el mensaje informativo `MSG-PAN-022`.
  Ambos componentes son estrictamente de solo lectura e idempotentes (`RN-PAN-005`), suprimiendo de forma terminante cualquier control operativo de edición de cotizaciones, modificación de partidas o formulario de guardado/edición de observaciones. La visualización está sujeta a la segregación multitenant por Empresa Colaboradora (`RN-GLO-002`).
* **Tipo:** Auditoría técnica, desglose de cantidades y consulta inmutable.

### `RN-PAN-021`: Desglose de Posiciones SAP y Acciones Contextuales de Certificación en Solicitudes OC de Obra Madre
* **Descripción:** En las bandejas administrativas de Solicitudes de Orden de Compra de Obra Madre (`OPEX` y `CAPEX`), todas las filas proveen acceso al modal de "Detalle Solicitud", el cual desglosa en modo de solo lectura las posiciones SAP vinculadas a la solicitud exponiendo 7 columnas: código de Obra Madre (`Itemplan`), subproyecto (`Subproyecto`), denominación de la obra (`Nombre Proyecto`), monto de mano de obra formateado a dos decimales (`Costo MO`), número de solicitud de pedido (`SolPed`), número de orden de compra (`OC`) y número de posición (`Posición`). Adicionalmente, de manera exclusiva para las filas cuya transacción corresponde a `CERTIFICACION OC`, el sistema habilita dos acciones contextuales de auditoría reutilizando los componentes oficiales del dominio: la apertura del modal de Obras Hijas asociadas (`HU-PAN-002`) y la descarga directa y segura del archivo PDF del Acta Oficial de Obra Madre (`HU-PAN-006`) cuando el documento se encuentra registrado en almacenamiento cloud (`RN-PAN-012`). Se excluye de forma terminante cualquier botón o modal de atención de creación de OC, validación de edición de costo SAP o registro de código de certificación.
* **Tipo:** Auditoría financiera SAP, trazabilidad de posiciones y reutilización modular Read-Only.


