# Dominio de Negocio: Pangeaco

> **Prefijo Oficial de Reglas:** `RN-PAN-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-PAN-XXX`  
> **Bounded Context:** `pangeaco`  
> **Patrón de Arquitectura:** Jerarquía Madre / Hija con Centralización Económica y Despliegue de Red FTTH / Edificios.

---

## 1. Alcance del Bounded Context
El dominio **PangeaCo** comprende la gestión y seguimiento del despliegue de infraestructura de telecomunicaciones (cableado de edificios, tendido de fibra óptica y obras de planta externa), articulando la relación contractual y técnica entre Pangea, Telefónica del Perú y las Empresas Colaboradoras (EECC).

En el marco de la **Migración a AWS**, este dominio se restringe exclusivamente al modo **Read-Only / Consulta y Visualización Histórica**, permitiendo la auditoría, búsqueda multidimensional y trazabilidad de todos los trabajos ejecutados sin alterar registros ni continuar flujos operativos.

---

## 2. Lenguaje Ubicuo (Glosario Específico del Dominio)

| Término Ubicuo | Definición Funcional de Negocio | Regla / Contexto Asociado |
| :--- | :--- | :--- |
| **Itemplan Madre** | Código identificador macro (`M-EXT-YY-MM-XXX`) que agrupa técnica, administrativa y financieramente un conjunto de obras o despliegues derivados. Es la entidad sobre la cual se gestionan las Órdenes de Compra y las Actas de Certificación. | Entidad raíz de `HL-PAN-001`. |
| **Itemplan Hija** | Código de obra derivado (`YY-XXXXXXXXXX`) que representa un trabajo unitario o específico de campo (ej. cableado de un edificio o sector). Reporta cantidades y montos hacia su Obra Madre. | `RN-PAN-001` |
| **Jerarquía Madre/Hija** | Modelo estructural donde la Obra Madre gobierna el presupuesto y la certificación, mientras que las Hijas consolidan el avance físico y las evidencias técnicas. | `RN-PAN-001`, `RN-PAN-002` |
| **Orden de Compra (OC)** | Instrumento financiero y contractual emitido hacia la contrata para respaldar los costos de ejecución de la Obra Madre. Posee estados como `CREACIÓN`, `EDICIÓN` y `CERTIFICACIÓN`. | `RN-PAN-002` |
| **Acta de Obra** | Documento oficial formalizado que certifica la culminación de los trabajos y da sustento a la liquidación económica. | `RN-PAN-003` |
| **Aprobación Multinivel de Acta** | Circuito secuencial obligatorio de firmas digitales donde intervienen: 1) Empresa Colaboradora (`EECC`), 2) Jefatura de Obra (`Jefe TOP`), y 3) Gerencia (`Gerente TOP`). | `RN-PAN-003` |
| **Evidencia de Campo** | Fotografías, planos o documentos en formato PDF/ZIP cargados como sustento de la culminación física de un Itemplan Hijo, alojados en almacenamiento cloud. | Auditoría técnica |
| **Log de Estados** | Registro cronológico e inmutable de las transiciones operativas experimentadas por la Obra Madre o el Itemplan Hijo. | Trazabilidad E2E |
| **Orden de Pedido (PO)** | Presupuesto operativo generado dentro de una estación del Itemplan Hijo (ej. `2025-551300061`), clasificado en Materiales (`MAT`) o Mano de Obra (`MO`), que agrupa las partidas o materiales valorizados. | `RN-PAN-004` |
| **Estación (FO)** | Agrupador técnico-funcional dentro de un Itemplan Hijo (ej. Fibra Óptica `FO`) bajo el cual se estructuran los requerimientos de licencias y las Órdenes de Pedido (`MAT` y `MO`). | `HL-PAN-002` |
| **Partida Baremada** | Actividad estandarizada de construcción o instalación (ej. `PANG-CABLEADO-1: Cableado Edificios Timbrado`) valorizada mediante un factor de esfuerzo (`Baremo`) multiplicado por el preciario contractual. | `RN-PAN-004` |
| **Bitácora de Situaciones** | Historial operativo de eventos o estados técnicos reportados durante la fase `En Obra` de un Itemplan Hijo (ej. *"Terminado con Potencia"*), incluyendo comentarios y archivo de evidencia adjunto. | `HL-PAN-002` |
| **Entidad de Licencia** | Organismo municipal o concesionaria ante el cual se tramita un expediente de permiso para la ejecución de la obra en una estación y distrito determinados. | Pestaña `Licencia` |
| **Estado de Nivel de Validación** | Indicador de gobernanza técnica en la Bandeja de Validación que refleja la instancia de revisión alcanzada por una obra pre-liquidada (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`). | `RN-PAN-007` |
| **Quiebre de Obra** | Rechazo u observación crítica registrada durante la validación técnica de un Itemplan Hijo que impedía su liquidación, conservando el motivo (`motivoQuiebre`), usuario y fecha del incidente. | `RN-PAN-007` |
| **Cantidad Ejecutada Efectiva / No Efectiva** | Desglose de auditoría en el Detalle General de Partidas por PO que distingue las unidades de obra realmente reconocidas y operativas frente a las unidades ejecutadas no computables o sin efecto. | `RN-PAN-020`, `HL-PAN-003` |
| **Observación de Validación** | Anotación o comentario técnico registrado en la Bandeja de Validación sobre un Itemplan específico para dejar constancia de hallazgos durante la revisión documental. | `RN-PAN-020`, `HL-PAN-003` |
| **SolPed (Cesta)** | Solicitud de Pedido SAP registrada en la gestión administrativa de la Obra Madre como paso previo o vinculado a la emisión de la Orden de Compra (`orden_compra`). | `HL-PAN-004` |
| **Imputación Contable OPEX** | Conjunto de 4 dimensiones financieras (`CeCo` - Centro de Costo, `Cuenta` contable, `Área Funcional` y `Línea OPEX`) aplicables a las solicitudes de OC de subproyectos de gasto operativo. | `RN-PAN-010` |
| **Imputación de Inversión CAPEX** | Elementos de Plan de Estructura de Proyecto (`PEP1` y `PEP2`) aplicables a las solicitudes de OC de subproyectos de inversión de capital. | `RN-PAN-010` |
| **Fórmula Financiera `P * Q`** | Relación económica en las solicitudes de OC de Obra Madre donde `P` es el preciario unitario del contrato, `P*Q` es el costo total acumulado de la solicitud y `Q` es la cantidad equivalente calculada (`ROUND(Costo Total / P, 2)`). | `RN-PAN-009` |
| **Etapa de Firma Digital (`Estado Firma`)** | Indicador de avance del acta de certificación en su circuito de aprobación (`1` = Pendiente Jefe EECC, `2` = Pendiente Jefe de Obra, `4` = Pendiente Gerente, `5` = Firma Completada). | `RN-PAN-011` |
| **Rol por Subproyecto (`rol_x_subproyecto`)** | Matriz de gobernanza que vincula a cada usuario aprobador (Jefe EECC, Jefe de Obra o Gerente) con los subproyectos específicos cuyas actas está autorizado a visualizar y revisar. | `RN-PAN-011` |
| **Paginación Server-Side (Grilla Tabular)** | Mecanismo de consulta paginada en servidor donde el backend procesa parámetros de página, tamaño de bloque, ordenamiento y filtros multicriterio, retornando exclusivamente el segmento requerido junto con `recordsTotal` y `recordsFiltered`. | `RN-PAN-013`, `RN-GLO-001` |
| **Factor Planificado (Cantidad)** | Indicador cuantitativo asignado al Itemplan Hijo que representa el volumen proyectado de intervención (ej. cantidad de departamentos o accesos planificados en un edificio). | Operativa de obra |
| **Visor Cartográfico / Mapa Georreferenciado** | Componente cartográfico interactivo que proyecta la ubicación espacial de la obra a partir de sus coordenadas geográficas (Latitud y Longitud), posicionando un marcador centrado en el predio o edificio intervenido con zoom urbano. | `RN-PAN-017` |
| **Última Bitácora de Situación** | Evento técnico o hito operativo más reciente reportado durante los trabajos de campo de la obra (ej. *"Terminado con Potencia"*, *"Trabajos en Curso"*), visible como tarjeta destacada en la ficha técnica para rápida supervisión. | `RN-PAN-017` |
| **Comentario de Quiebre / Rechazo** | Alerta contextual destacada en la ficha técnica que se expone cuando la obra ha sufrido un rechazo técnico durante su ciclo operativo, informando la causal o motivo del incidente. | `RN-PAN-007`, `RN-PAN-017` |
| **Pestañas de Ciclo de Vida (Gestión de Obra)** | Estructura modular de navegación en la vista de detalle de obra que permite consultar el avance histórico en cuatro fases: `Licencia`, `En Obra`, `Liquidado` y `Terminado`. | `RN-PAN-018` |
| **Expediente de Licencia** | Trámite administrativo formal registrado ante una entidad pública o municipal para autorizar trabajos en una estación técnica de la obra, vinculando número de expediente, vigencia distrital y archivo de sustento digital. | `RN-PAN-018` |
| **Comprobante de Pago de Licencia** | Documento financiero que acredita la cancelación de las tasas municipales de un expediente de licencia, custodiando número de comprobante, fecha de emisión, monto en Soles y archivo digital de sustento. | `RN-PAN-018` |
| **Bandeja de Validación de Obras** | Consola especializada de supervisión y auditoría técnica que lista las obras hijas en estado pre-liquidado para verificar su nivel de validación técnica, alertas de quiebre y costo consolidado de ejecución antes de su cierre. | `RN-PAN-019`, `HL-PAN-003` |
| **Alerta de Quiebre Histórico** | Indicador visual (ícono de alerta/rayo) desplegado en la grilla que advierte sobre un rechazo técnico registrado durante la revisión de la obra, exponiendo el motivo de quiebre, el usuario responsable y la estampa cronológica del evento. | `RN-PAN-007`, `RN-PAN-019` |
| **Evidencia de Pruebas de Estación** | Archivo documental o reporte técnico en formato PDF cargado como sustento de las pruebas de reflectometría o conectividad de la estación técnica del Itemplan, disponible para descarga directa en la bandeja de validación. | `RN-PAN-019` |
| **Acta de Obra Hija (Descarga Directa)** | Archivo digital del acta de culminación o entrega de la obra hija custodiado en almacenamiento cloud, accesible mediante botón de descarga en la bandeja cuando se encuentra registrado. | `RN-PAN-019` |
| **Detalle de Posiciones de Solicitud OC** | Desglose tabular en ventana modal que exhibe las posiciones SAP asociadas a una Solicitud de Orden de Compra de Obra Madre, detallando el código de Obra Madre (`Itemplan`), subproyecto, nombre del proyecto, costo de mano de obra (`Costo MO`), número de Solicitud de Pedido (`SolPed`), número de Orden de Compra (`OC`) y número de posición (`Posición`). | `RN-PAN-021`, `HL-PAN-004` |
| **Bandeja de Aprobación de Acta - Item Madre** | Consola de gobernanza y auditoría que lista las solicitudes de certificación de Obra Madre (`CERTIFICACION OC`) junto con su etapa de firma digital (`Estado Firma`), orden de compra, costo total e imputación contable (`CeCo`, `Cuenta`, `Área Funcional`), controlada por perfil Administrador o por asignación de rol en el subproyecto. | `RN-PAN-011`, `HL-PAN-005` |

---

## 3. Catálogo de Mensajes Oficiales del Dominio (`MSG-PAN`)

* **`MSG-PAN-001`**: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
* **`MSG-PAN-002`**: *"La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."*
* **`MSG-PAN-003`**: *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."*
* **`MSG-PAN-004`**: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
* **`MSG-PAN-005`**: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
* **`MSG-PAN-006`**: *"La Obra Madre seleccionada no registra solicitudes de orden de compra ni certificaciones en el repositorio histórico."*
* **`MSG-PAN-007`**: *"Iniciando descarga segura del documento de acta oficial..."*
* **`MSG-PAN-008`**: *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."*
* **`MSG-PAN-009`**: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."*
* **`MSG-PAN-010`**: *"El Itemplan seleccionado no registra transiciones de estado en la bitácora histórica."*
* **`MSG-PAN-011`**: *"La estación seleccionada no cuenta con órdenes de pedido (PO) registradas en el repositorio histórico."*
* **`MSG-PAN-012`**: *"La orden de pedido seleccionada no registra transiciones de estado en su bitácora histórica (Log PO)."*
* **`MSG-PAN-013`**: *"La orden de pedido seleccionada no registra desglose de partidas ni materiales asociados."*
* **`MSG-PAN-014`**: *"El Itemplan seleccionado no registra evidencias de campo en el repositorio histórico."*
* **`MSG-PAN-015`**: *"Las coordenadas geográficas no se encuentran registradas para esta obra o presentan valores no válidos para su geolocalización."*
* **`MSG-PAN-016`**: *"La obra seleccionada no registra expedientes de licencias municipales en el repositorio histórico."*
* **`MSG-PAN-017`**: *"La obra seleccionada no registra situaciones reportadas en su bitácora de campo."*
* **`MSG-PAN-018`**: *"El expediente seleccionado no cuenta con comprobantes de pago de licencias registrados."*
* **`MSG-PAN-019`**: *"No se registran obras en proceso de validación técnica en el repositorio histórico."*
* **`MSG-PAN-020`**: *"El archivo de prueba técnica o acta de obra solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
* **`MSG-PAN-021`**: *"La obra seleccionada no registra órdenes de pedido ni partidas de mano de obra en el repositorio histórico."*
* **`MSG-PAN-022`**: *"La obra seleccionada no registra observaciones técnicas de validación en el repositorio histórico."*
* **`MSG-PAN-023`**: *"No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."*
* **`MSG-PAN-024`**: *"La solicitud de orden de compra seleccionada no registra posiciones detalladas en el repositorio histórico."*
* **`MSG-PAN-025`**: *"No existen actas de certificación registradas para los criterios o subproyectos asignados a su rol."*
* **`MSG-PAN-026`**: *"La Obra Madre seleccionada no registra transiciones de estado en la bitácora histórica."*
* **`MSG-PAN-027`**: *"La Obra Madre seleccionada no registra solicitudes de certificación ni eventos en el circuito de aprobación de actas."*
* **`MSG-PAN-028`**: *"La búsqueda sin filtros puede demorar unos segundos adicionales al paginar grandes volúmenes de datos históricos."*
