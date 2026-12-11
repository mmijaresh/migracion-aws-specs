# Reglas de Negocio: Dominio Más Despliegue (RN-MAS)

> **Prefijo Oficial de Reglas:** `RN-MAS-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-MAS-XXX`  
> **Flujo de Referencia:** `02_contexto/flujos/mas_despliegue/obras_despliegue.md` (`FLUJO-MAS-DESPLIEGUE`)  
> **Fuente:** Manual Operativo del Proceso de Gestión de Obras +Despliegue v1.0

---

## Catálogo Oficial de Reglas de Negocio

### `RN-MAS-001`: Validación de Campos Mandatorios para Registro de Obra
* **Descripción:** Para crear un nuevo Itemplan en el módulo `Registro Obra Pin`, el formulario exige obligatoriamente los siguientes 9 campos: `Proyecto`, `Subproyecto`, `Fase` (fase activa actual), `Contrato Padre`, `Proveedor` (EECC asignada), `Contrato Marco`, `Código Sitio` (debe existir en Site Inventory), `Descripción de Obra` y `Fecha Prev. Ejecución`.
* **Tipo:** Validación / Bloqueante.
* **Comportamiento en Fallo:** El sistema no genera el código correlativo de Itemplan y resalta los campos faltantes o inválidos.
* **Mensaje Asociado:** `MSG-MAS-001`.

### `RN-MAS-002`: Retorno por Rechazo de Cotización a la EECC
* **Descripción:** Si el gestor de Integratel rechaza la cotización económica presentada por la EECC desde el módulo `Consulta +Despliegue`, el Itemplan debe retornar automáticamente del estado `EN APROBACIÓN` al estado `REGISTRADO`, habilitando a la contratista para ajustar partidas y montos.
* **Tipo:** Transición de Estado / Flujo.
* **Comportamiento:** Se notifica a la EECC con las observaciones del rechazo para su recotización.
* **Mensaje Asociado:** `MSG-MAS-002`.

### `RN-MAS-003`: Datos Mandatorios para Atención de Creación de OC por GETEC
* **Descripción:** Para atender la solicitud de creación de OC generada por HubLean (`PDT. OC`), el archivo de carga masiva procesado por GETEC debe contener estrictamente los cuatro atributos de sincronización con SAP: `Cód. Solicitud` (formato YYYY-MM-XXXXX), `Cesta`, `Orden de Compra` y `Monto SAP`.
* **Tipo:** Integración / Consistencia de Datos.
* **Comportamiento:** La solicitud de creación cambia a `ATENDIDO` y el Itemplan pasa al estado `EN OBRA`.
* **Mensaje Asociado:** `MSG-MAS-003`.

### `RN-MAS-004`: Requisitos Integrales de Liquidación de Obra
* **Descripción:** La liquidación de una obra por la EECC requiere el cumplimiento conjunto de dos condiciones:
  1. Liquidación de POs de mano de obra con cantidades y partidas ejecutadas.
  2. Carga obligatoria de archivos de evidencia técnica y fotográfica en los formatos permitidos (`.pdf, .doc, .xlsx, .zip, .ppt`).
* **Tipo:** Validación Técnica y Documental.
* **Comportamiento:** Al cumplir ambos requisitos, el Itemplan transiciona del estado `EN OBRA` al estado `PRE-LIQUIDADO`.
* **Mensaje Asociado:** `MSG-MAS-004`.

### `RN-MAS-005`: Retorno por Rechazo de Liquidación a Estado EN OBRA
* **Descripción:** Si el gestor de Integratel rechaza la liquidación o las evidencias desde la `Bandeja Validación`, el Itemplan debe retornar del estado `PRE-LIQUIDADO` al estado `EN OBRA`, bloqueando la generación de solicitudes de edición/certificación hasta que la EECC re-liquide y subsane las observaciones.
* **Tipo:** Transición de Estado / Calidad de Obra.
* **Comportamiento:** La obra vuelve a estar disponible en `Consulta +Despliegue` para ajuste de la EECC.
* **Mensaje Asociado:** `MSG-MAS-005`.

### `RN-MAS-006`: Disparo Condicional de Solicitud de Edición de OC
* **Descripción:** Al validar la obra (`Terminar obra` en estado `TERMINADO`), HubLean debe comparar automáticamente el monto de la creación inicial de OC contra el monto total liquidado:
  - Si `Monto Liquidado != Monto Creación OC`: Se genera automáticamente una solicitud de tipo `EDICIÓN OC` en estado `PENDIENTE`.
  - Si `Monto Liquidado == Monto Creación OC`: No se genera solicitud de edición y el flujo continúa directamente con la certificación.
* **Tipo:** Regla Financiera / Disparo Asíncrono.
* **Mensaje Asociado:** `MSG-MAS-006`.

### `RN-MAS-007`: Secuencia Jerárquica Estricta de Firmas Digitales
* **Descripción:** En la `Bandeja de Firmas Digitales`, la suscripción del Acta de Certificación debe respetar estrictamente el orden secuencial de roles configurados en el subproyecto:
  $$\text{Paso 1: Jefe EECC} \longrightarrow \text{Paso 2: Supervisor} \longrightarrow \text{Paso 3: Jefe TDP} \longrightarrow \text{Paso 4: Gerente TDP}$$
  Ningún firmante superior puede suscribir el acta si el firmante del nivel previo no ha emitido su firma digital aprobatoria.
* **Tipo:** Autorización Jerárquica / Bloqueante.
* **Mensaje Asociado:** `MSG-MAS-007`.

### `RN-MAS-008`: Sincronización Obligatoria entre Edición de OC y Firmas para Certificar
* **Descripción:** La solicitud de certificación generada (`CERTIFICACIÓN OC`) no puede pasar al estado `PENDIENTE` ni permitir que el Itemplan cambie a `EN CERTIFICACIÓN` hasta que se cumplan simultáneamente dos condiciones:
  1. El 100% de los firmantes digitales hayan suscrito el acta de certificación.
  2. La solicitud de `EDICIÓN OC` (si fue generada por `RN-MAS-006`) haya sido atendida y cerrada en SAP por GETEC.
  Si las firmas concluyen antes de la edición, la certificación permanece en estado intermedio `PENDIENTE DE EDICIÓN`.
* **Tipo:** Orquestación / Sincronización de Procesos.
* **Mensaje Asociado:** `MSG-MAS-008`.

### `RN-MAS-009`: Normalización, Sanitización y Validación de Descripción de Obra
* **Descripción:** Al registrar o actualizar la descripción de una obra en el módulo `Registro Obra Pin`, el sistema aplica recorte automático de espacios en blanco en ambos extremos (`trim`), valida que la longitud se encuentre entre 10 y 500 caracteres, y rechaza cualquier secuencia que contenga caracteres especiales no permitidos susceptibles de inyección de código o incompatibilidad técnica.
* **Tipo:** Validación de Entrada / Integridad de Datos.
* **Comportamiento en Fallo:** El sistema resalta el campo de descripción, bloquea la persistencia y emite el mensaje correspondiente.
* **Mensaje Asociado:** `MSG-MAS-009`.

### `RN-MAS-010`: Imputación Presupuestaria Condicional y Excluyente (OPEX vs CAPEX)
* **Descripción:** La captura de datos presupuestarios en el alta de obra se rige de forma mutuamente excluyente por el `Tipo Presupuesto` derivado del Subproyecto:
  - Si es **`OPEX`**: Se exige obligatoriamente la parametrización de gasto operativo (`SISEGO`, `CECO / PEP`, `CUENTA`, `AREA FUNCIONAL`, `TIPO ESTUDIO`, `SEGMENTO`, `SERVICIO`, `VELOCIDAD`) y se inhibe el envío de datos de inversión. El identificador de producto (`id_producto`) se homologa y deriva obligatoriamente desde la tabla maestra `cuenta_x_producto` a partir de la cuenta contable asignada (aplicable a contratos marco como SBE - `id_contrato_padre = 1`).
  - Si es **`CAPEX`**: Se exige obligatoriamente la imputación de proyectos de inversión (`PEP 1` y `PEP 2`), ocultando e inhibiendo los campos operativos. El identificador de producto asignado a las órdenes de inversión proviene de la configuración canónica `config_id_producto_capex` (producto predeterminado `5000045046`).
* **Tipo:** Validación Contable / Dinamismo de Formulario.
* **Comportamiento en Fallo:** El sistema bloquea el envío transaccional si faltan atributos mandatorios de la modalidad activa o si se envían datos cruzados.
* **Mensaje Asociado:** `MSG-MAS-010`.

### `RN-MAS-011`: Asociación Jerárquica Condicional a Itemplan Grupal (OC Grupal)
* **Descripción:** Si el usuario activa la casilla de verificación `¿OC Grupal?`, el campo `Ítem Plan Grupal` pasa a ser estrictamente obligatorio y debe vincularse a un Itemplan Madre preexistente que se encuentre activo y homologado en el catálogo. La desactivación del control desvincula la relación jerárquica y limpia el campo dependiente.
* **Tipo:** Jerarquía de Datos / Consistencia Transaccional.
* **Comportamiento en Fallo:** El sistema bloquea el registro indicando la obligatoriedad del Itemplan Madre.
* **Mensaje Asociado:** `MSG-MAS-011`.

### `RN-MAS-012`: Integración Desacoplada con Site Inventory para Validación de Código Sitio vía HTTP
* **Descripción:** Si la opción `Código Sitio` (o `Código de Sitio`) se encuentra marcada/activa en la configuración del subproyecto móvil, la creación de cualquier Itemplan vinculado exige obligatoriamente la validación y existencia del código de sitio contra el sistema maestro externo *Site Inventory*. El contrato de integración debe desacoplar el cliente REST subyacente mediante una interfaz/adaptador de puerto de infraestructura, permitiendo migraciones de protocolo o mensajería asíncrona sin impactar las capas de dominio y aplicación de Más Despliegue.
* **Tipo:** Integración Externa / Validación Bloqueante.
* **Comportamiento:** Si el código de sitio no existe en Site Inventory o el servicio no responde, se bloquea la creación del Itemplan.
* **Mensaje Asociado:** `MSG-MAS-012`.

### `RN-MAS-013`: Agrupación y Reglas de Presupuesto en OC Bolsa Móvil
* **Descripción:** Cuando la opción `OC Bolsa` (Orden de Compra Bolsa) se encuentra habilitada en el subproyecto móvil, el sistema opera bajo una modalidad de contenedor presupuestal que centraliza un único Itemplan principal como bolsa presupuestaria que agrupa y financia múltiples ítems hijos o actividades asociadas. Esta estructura se diferencia estrictamente del flujo de Obra Pública Madre/Hijo porque la OC Bolsa gobierna límites de consumo y liquidación bajo una única cesta/presupuesto bolsa sin exigir la emisión de órdenes de compra individuales por cada ítem derivado.
* **Tipo:** Regla Financiera / Estructura de Obra.
* **Comportamiento:** Los ítems derivados consumen el saldo disponible del Itemplan contenedor de bolsa.
* **Mensaje Asociado:** `MSG-MAS-013`.

### `RN-MAS-014`: Control de Cupos Bloqueante de Itemplans por Fase Anual Activa
* **Descripción:** En la tabla de parametrización de capacidad por fase anual del subproyecto móvil, la fase del año en curso (fase activa, actualmente 2026) permite ingresar y modificar la `Cantidad Planificada`. Durante la operación de registro de obras en Más Despliegue, el sistema valida en tiempo real la capacidad disponible:
  $$\text{Si } \text{Cantidad Registrada} \ge \text{Cantidad Planificada} \implies \text{Bloqueo Transaccional}$$
  Se restringe la creación de nuevos Itemplans en dicha fase hasta que un usuario con rol Administrativo amplíe formalmente la cuota planificada. Las fases históricas o pasadas permanecen en modo de solo lectura estricto (`-`).
* **Tipo:** Control de Capacidad / Bloqueante Transaccional.
* **Comportamiento:** Deniega el alta de obra y emite alerta de cupo presupuestal agotado.
* **Mensaje Asociado:** `MSG-MAS-014`.

### `RN-MAS-015`: Firma de EECC (Habilitación o Exención de Firma de Contrata en Certificación)
* **Descripción:** La opción `Permite Firma de Jefe EECC` condiciona el circuito de firmas digitales del Acta de Certificación:
  - Si se encuentra **marcada / activa**: El flujo exige obligatoriamente la firma digital del Jefe de Empresa Colaboradora (`idRol = 3`) como Nivel 1 antes de dar paso a los aprobadores de Integratel/TDP.
  - Si se encuentra **desmarcada / inactiva**: La obra no requiere la firma de la contrata en el acta de certificación (exención de firma de EECC por necesidad imperiosa); el sistema omite el Nivel 1 (Jefe EECC) e inicia la suscripción directamente en el Nivel 2 (Supervisor Integratel/TDP).
  *Nota de distinción funcional:* Esta configuración gobierna la obligatoriedad de firma en el acta y es estrictamente independiente de la opción `Sin Contrata` (la cual define si un Itemplan nace desvinculado de una empresa colaboradora).
* **Tipo:** Gobernanza de Aprobaciones / Bifurcación de Circuito.
* **Comportamiento:** Ajusta dinámicamente la secuencia de firmantes del acta de certificación según la tipología del subproyecto.
* **Mensaje Asociado:** `MSG-MAS-015`.

### `RN-MAS-016`: Forzado Invariable de Posición de Ítem (PO = 1)
* **Descripción:** Cuando la opción `Posición del Item (PO = 1)` se encuentra marcada/activa en las opciones adicionales del subproyecto móvil, el sistema fuerza e indexa de manera invariable todas las posiciones de órdenes de compra asociadas al valor ordinal fijo `1`, independientemente del número de partidas o desglose interno del Itemplan, garantizando compatibilidad con esquemas de liquidación consolidada en SAP.
* **Tipo:** Regla de Negocio / Integración SAP.
* **Comportamiento:** Fija la posición en `1` para todas las solicitudes y órdenes tramitadas hacia GETEC/SAP.
* **Mensaje Asociado:** `MSG-MAS-016`.

### `RN-MAS-017`: Inicialización del Correlativo Base para Estructura Presupuestal PEP 2
* **Descripción:** El correlativo base de la estructura presupuestal PEP 2 para subproyectos de Más Despliegue se inicializa de forma predeterminada en `001`. El sistema exige que el campo mantenga un formato numérico estricto de tres dígitos con relleno de ceros a la izquierda (`001`, `002`, etc.) para asegurar la integridad de la jerarquía WBS en SAP.
* **Tipo:** Integridad Presupuestal / Formato de Datos.
* **Comportamiento:** Inicializa en `001` y valida formato numérico de 3 dígitos.
* **Mensaje Asociado:** `MSG-MAS-017`.

### `RN-MAS-018`: Unicidad de PO Activa de Mano de Obra por Itemplan en Cotización
* **Descripción:** Un Itemplan u obra en Más Despliegue solo puede poseer **una única Orden de Compra / PO de Mano de Obra (MO) activa** registrada. Durante el proceso de creación de PO en la estación móvil (`REGISTRO PO / ITEMPLAN`), el sistema valida la existencia de POs previas:
  - Si ya existe una PO de MO activa (en estado no cancelado: por ejemplo, en aprobación, aprobada, etc.), el sistema bloquea cualquier nuevo intento de registro para prevenir duplicidad presupuestaria.
  - Si la PO previa se encuentra en estado cancelado (`Cancelado`), el sistema no la contabiliza como activa y permite registrar y tramitar una nueva cotización de PO.
* **Tipo:** Integridad Transaccional / Control Presupuestario Bloqueante.
* **Comportamiento en Fallo:** El sistema deniega el registro de la PO y notifica que la obra ya cuenta con una PO activa.
* **Mensaje Asociado:** `MSG-MAS-021`.

### `RN-MAS-019`: Validación de Partidas por Contrato Marco y Cálculo Económico por Baremo
* **Descripción:** Al exportar y procesar la plantilla de partidas (`partidas.xlsx`) para la estación móvil de Más Despliegue:
  1. El kit de partidas descargable (`1) Exportar Partidas`) se genera dinámicamente filtrando las partidas de Mano de Obra autorizadas para la combinación de `Contrato Marco` y `Contrata (EECC)` asignada a la obra.
  2. Al procesar el archivo (`2) Procesar Partidas`), el sistema valida que las partidas cargadas pertenezcan estrictamente al catálogo contratado vigente y que la columna `CANTIDAD INGRESADA` contenga valores numéricos mayores a cero para las partidas a cotizar.
  3. El cálculo económico de cada partida se determina mediante la fórmula:
     $$\text{Total Fila} = \text{Costo} \times \text{Baremo} \times \text{Cantidad Ingresada}$$
  4. El importe total de cotización de la PO es la sumatoria de todos los subtotales de fila calculados:
     $$\text{Total Cotización} = \sum_{i=1}^{n} \text{Total Fila}_i$$
* **Tipo:** Validación de Entrada / Integridad Financiera.
* **Comportamiento en Fallo:** Si se detectan partidas ajenas al contrato o cantidades no válidas, el sistema resalta los errores y bloquea el guardado de la PO.
* **Mensaje Asociado:** `MSG-MAS-022`.

### `RN-MAS-020`: Transición de Estado Condicional de Itemplan Bolsa al Registrar Cotización de Itemplan Hijo
* **Descripción:** Cuando una obra hija (`Itemplan Hijo`) vinculada a un contenedor presupuestario de tipo `Itemplan Bolsa` (modalidad OC Bolsa / Itemplan Madre) registra y crea exitosamente su cotización de PO de Mano de Obra:
  1. El sistema evalúa el estado operativo del `Itemplan Bolsa` asociado.
  2. Si el `Itemplan Bolsa` se encuentra en estado `REGISTRADO`, transiciona automáticamente al estado `EN APROBACIÓN`.
  3. **Disparo Único (One-off Execution):** Esta transición de estado del Itemplan Bolsa ocurre **una sola vez**. Dado que un Itemplan Bolsa puede agrupar $N$ ítems hijos, basta con que el **primer hijo** registre su cotización para promover el Itemplan Bolsa a `EN APROBACIÓN`. Los registros de cotización de los hijos posteriores mantendrán al Itemplan Bolsa en su estado actual sin reinicializar el flujo ni disparar transiciones redundantes.
* **Tipo:** Orquestación de Estados / Relación Jerárquica Madre-Hijo.
* **Comportamiento:** Actualiza el estado del contenedor macro de bolsa a `EN APROBACIÓN` con trazabilidad de auditoría.
* **Mensaje Asociado:** `MSG-MAS-023`.

### `RN-MAS-021`: Fast-Track y Asignación Directa de OC Bolsa / Itemplan Hijo en Aprobación de Cotización
* **Descripción:** Al validar y aprobar la cotización de una obra (`validar`), el sistema evalúa la tipología estructural del Itemplan:
  - Si la obra opera bajo modalidad de **OC Bolsa** (`RN-MAS-013`) o se encuentra tipificada como **Itemplan Hijo** vinculado a un Itemplan Bolsa contenedor:
    1. Se omite la generación de una solicitud de creación externa de Orden de Compra ante SAP/GETEC (`PDT. OC`).
    2. El Itemplan hereda de manera automática la Orden de Compra y el código de Cesta asignados previamente a la bolsa contenedora.
    3. El estado de la Orden de Compra se registra directamente como **ATENDIDO**.
    4. El Itemplan transiciona de forma inmediata y automática desde `EN APROBACIÓN` hacia el estado **`EN OBRA`** (Ruta Fast-Track / Bypass de Solicitud de OC), habilitando a la Empresa Colaboradora para iniciar la ejecución física y posterior liquidación.
  - En obras estándar no asociadas a bolsa, el sistema aplica el flujo regular, generando la solicitud de compra y pasando al estado `PDT. OC`.
* **Tipo:** Transición de Estado / Optimización Transaccional Fast-Track.
* **Comportamiento:** Asigna OC de bolsa y promueve directamente a `EN OBRA`.
* **Mensaje Asociado:** `MSG-MAS-028`.

### `RN-MAS-022`: Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco
* **Descripción:** Previo a la aprobación de cualquier cotización de obra en el módulo `Consulta +Despliegues`, el sistema ejecuta tres controles bloqueantes concurrentes:
  1. **Vigencia del Contrato Marco:** Verifica que el Contrato Marco suscrito con la Empresa Colaboradora (EECC) asignada a la obra se encuentre en estado **Activo / Vigente**. Si el contrato está vencido o inactivo, se bloquea la validación.
  2. **Costo Mínimo de Solicitud:** En obras sujetas a emisión de Orden de Compra estándar, el monto total cotizado debe ser superior al umbral mínimo parametrizado de S/ 30.00 (salvo que el subproyecto cuente con exención formal de costo mínimo configurada).
  3. **Disponibilidad Presupuestal:**
     - En modalidad **CAPEX**: Valida la existencia de saldo presupuestal suficiente en la bolsa o elemento PEP imputado. Si no existe saldo suficiente en SAP, se bloquea la aprobación y la obra es derivada a la gestión de quiebres presupuestales (Quiebre por falta de presupuesto aprobado).
     - En modalidad **OPEX**: Valida la disponibilidad de saldo proyectado en la bolsa financiera asociada a la combinación de Subproyecto, Fase y EECC, vinculada al CECO, Cuenta y Área Funcional.
* **Tipo:** Validación Financiera / Control Presupuestal Bloqueante.
* **Comportamiento en Fallo:** Deniega la aprobación y notifica el motivo específico de bloqueo presupuestal o contractual.
* **Mensaje Asociado:** `MSG-MAS-025`, `MSG-MAS-026`, `MSG-MAS-027`.

### `RN-MAS-023`: Tolerancia de Costos y Exención de Moneda Extranjera en Atención Masiva de OC
* **Descripción:** Durante el pre-procesamiento del archivo de carga masiva (`2) Procesar Obras`) en el módulo de actualización de creación de OC por GETEC, el sistema audita la consistencia entre el costo de la solicitud registrada en web (`Costo Web`) y el monto reportado por SAP ERP (`COSTO SAP`):
  - **Moneda Nacional (`PEN`):** La diferencia absoluta entre ambos importes no debe superar una tolerancia máxima de una unidad ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$). Si la discrepancia es superior a 1.00, la fila es rechazada y clasificada como no apta para asignación.
  - **Moneda Extranjera (`USD`):** Si el contrato marco o la solicitud opera en Dólares, el sistema exime automáticamente la validación de tolerancia de costo debido a las fluctuaciones cambiarias del tipo de cambio contable entre la cotización y la emisión de la OC.
  - En cualquier caso, el `COSTO SAP` debe ser un valor numérico estrictamente mayor a cero (`> 0`).
* **Tipo:** Integridad Financiera / Control de Discrepancias.
* **Comportamiento en Fallo:** Marca la fila con observación descriptiva de inconsistencia en costo SAP y bloquea la asignación de dicha obra.
* **Mensaje Asociado:** `MSG-MAS-030`.

### `RN-MAS-024`: Unicidad de Orden de Compra y Control de Quiebres Presupuestales en Carga Masiva
* **Descripción:** Para autorizar la atención formal y asignación de la Orden de Compra (`3) Asignar OC`):
  1. **Unicidad de Orden de Compra:** El número alfanumérico de Orden de Compra ingresado no debe encontrarse previamente asociado ni registrado en ningún otro Itemplan en el sistema (garantía de no colisión presupuestal).
  2. **Estado de Solicitud Mandatorio:** La solicitud de creación de OC debe encontrarse estrictamente en estado **`PENDIENTE`** y vinculada a un único Itemplan activo.
  3. **Ausencia de Quiebres Presupuestales:** La obra no debe registrar quiebres presupuestales activos o no resueltos.
  4. **Transición Transaccional:** Al confirmarse la asignación, la solicitud pasa de forma atómica al estado **`ATENDIDO`**, se asigna la OC, Cesta y Monto SAP al Itemplan y a su PO de Mano de Obra (`ptr_planta_interna`), y el Itemplan transiciona automáticamente del estado `PDT. OC` al estado **`EN OBRA`**.
* **Tipo:** Integridad Transaccional / Transición de Estado.
* **Comportamiento en Fallo:** Bloquea la fila en la grilla previa si la OC ya existe o la solicitud no está pendiente.
* **Mensaje Asociado:** `MSG-MAS-031`, `MSG-MAS-SUC-004`.

### `RN-MAS-025`: Control de Liquidación de PO de Mano de Obra: Upsert de Partidas y Costo Positivo
* **Descripción:** Durante el proceso de liquidación de la obra en el módulo `Consulta +Despliegues` (`EDITAR PO`), la Empresa Colaboradora (`ROLE_EECC`) puede declarar la ejecución final mediante:
  1. **Ajuste de Partidas Existentes:** Modificación del campo `CANTIDAD FINAL` para reflejar el volumen real de obra ejecutado en campo.
  2. **Adición de Nuevas Partidas:** Incorporación de actividades complementarias autorizadas desde el catálogo (`Agregar Actividades`) vinculadas al contrato marco y contrata.
  3. **Cálculo y Validación de Costo Positivo:** El sistema recalcula el total de cada partida mediante $\text{Total Fila} = \text{Precio} \times \text{Baremo} \times \text{Cantidad Final}$. El costo final acumulado de la PO de Mano de Obra debe ser estrictamente mayor a cero ($\text{Costo Final MO} > 0.00$).
  4. **Trazabilidad de Edición:** Si el monto total final liquidado difiere del monto inicial de la Orden de Compra, el sistema registra la marca de modificación para desencadenar posteriormente la adenda de Edición de OC (`RN-MAS-006`).
* **Tipo:** Integridad Financiera / Liquidación de Partidas.
* **Comportamiento en Fallo:** Bloquea el guardado de la PO si la cantidad final es nula o si el costo total es menor o igual a cero.
* **Mensaje Asociado:** `MSG-MAS-032`.

### `RN-MAS-026`: Requisitos de Archivo, Nomenclatura y Avance al 100% en Carga de Evidencias
* **Descripción:** Para completar la liquidación documental de la obra en campo (`CARGAR EVIDENCIA`):
  1. **Formatos y Capacidad Admitida:** El contratista debe adjuntar un archivo contenedor de evidencias (informe fotográfico, guías, protocolo de pruebas, planillas de certificación) en formato comprimido `.zip` o documentos individuales `.pdf, .doc, .docx, .xlsx, .xls, .ppt, .pptx`, con un tamaño máximo consolidado de hasta **10 MB**.
  2. **Estandarización de Nomenclatura:** El sistema almacena el objeto digital bajo la convención estructurada `{itemplan}-{idEstacion}.{extension}` en el repositorio seguro de almacenamiento de objetos.
  3. **Registro de Avance al 100%:** La confirmación de la carga de evidencias registra automáticamente el 100% de avance físico en la estación y obra (`porcentaje = 100`).
  4. **Condición de POs de Equipos en OPEX:** Si la obra opera bajo modalidad presupuestaria `OPEX` y posee órdenes de compra de equipos asociadas, estas deben encontrarse previamente en estado aprobado para autorizar la liquidación integral.
  5. **Cierre de Pre-Liquidación:** El cumplimiento conjunto de la PO de mano de obra liquidada (`RN-MAS-025`) y el respaldo de evidencias aprobado transiciona automáticamente el Itemplan del estado `EN OBRA` al estado **`PRE-LIQUIDADO`** (`RN-MAS-004`).
* **Tipo:** Validación Documental / Transición de Estado.
* **Comportamiento en Fallo:** Rechaza archivos no admitidos o que superen el límite de peso, y bloquea el pase a `PRE-LIQUIDADO` si faltan evidencias o POs de equipos pendientes.
* **Mensaje Asociado:** `MSG-MAS-033`, `MSG-MAS-034`, `MSG-MAS-SUC-005`.

### `RN-MAS-027`: Auditoría Obligatoria y Verificación Previa de Evidencias en Bandeja de Validación
* **Descripción:** En la consola `Bandeja de Validación` del módulo `Procesos + Despliegues`, el Gestor Integratel (`ROLE_GESTOR_INTEGRATEL`) audita la liquidación técnico-documental de las obras en estado `PRE-LIQUIDADO`:
  1. **Obligatoriedad de Revisión Previa de Evidencias:** Para procesar una validación unitaria manual (no masiva), el sistema audita de manera estricta que el gestor haya interactuado previamente con la acción de descarga/apertura del archivo de evidencias fotográficas (`Evidencias`), impidiendo aprobaciones a ciegas. *(Nota Arquitectónica: Se erradica formalmente el bypass legacy del usuario hardcodeado 265).*
  2. **Bloqueo por Solicitudes Pendientes:** Si el Itemplan registra solicitudes de edición de Orden de Compra pendientes de resolución o atención presupuestal previa, el sistema bloquea cualquier intento de validación hasta que el flujo pendiente sea regularizado.
  3. **Visualización de Partidas:** Mediante la acción `Editar PTR`, el gestor validador puede auditar las partidas ejecutadas, baremos y cantidades finales conciliadas por la contrata.
* **Tipo:** Control Operativo / Auditoría de Conformidad.
* **Comportamiento en Fallo:** Bloquea la acción de aprobación y muestra alerta indicando la necesidad de revisar evidencias o resolver solicitudes pendientes.
* **Mensaje Asociado:** `MSG-MAS-035`, `MSG-MAS-036`.

### `RN-MAS-028`: Bifurcación de Solicitudes y Transición de Estados Post-Validación (TERMINADO vs. EN CERTIFICACIÓN)
* **Descripción:** Al ejecutarse la acción `Aprobar Validación` (`MSG-MAS-CNF-007`), el sistema valida la Orden de Compra de Mano de Obra y bifurca de forma automática el ciclo de vida de la obra y las solicitudes contractuales según la existencia de variaciones económicas:
  1. **Caso Con Edición de PO MO (`flg_solicitud_edic = 1` - Discrepancia de Monto en Liquidación):**
     - **Generación de Solicitud de Edición de OC (Tipo 2):** Se crea automáticamente en estado `PENDIENTE`. En obras OPEX se registra la solicitud OPEX; en obras CAPEX se evalúa el costo incrementado contra el saldo disponible de la PEP 1 SAP. Si el presupuesto es insuficiente, la obra se deriva a la bandeja de quiebres (`FALTA PRESUPUESTO - PEP1`) y se rechaza la transición.
     - **Generación de Solicitud de Certificación de OC (Tipo 3):** Se crea de forma paralela en estado inicial `EN ESPERA DE ACTA / PENDIENTE`.
     - **Transición de Estado del Itemplan:** La obra pasa automáticamente del estado `PRE-LIQUIDADO` al estado **`TERMINADO`**. Permanece en este estado durante la tramitación paralela de la adenda de edición en SAP (GETEC) y el circuito de firmas digitales (`HL-119`).
  2. **Caso Sin Edición de PO MO (`flg_solicitud_edic = 0` - Monto Liquidado Igual al Inicial):**
     - **Generación Exclusiva de Solicitud de Certificación de OC (Tipo 3):** Se crea la solicitud de certificación en estado `EN ESPERA DE ACTA / PENDIENTE`.
     - **Transición de Estado del Itemplan:** La obra transiciona directamente del estado `PRE-LIQUIDADO` al estado **`EN CERTIFICACIÓN`**, al no requerir regularización previa de adenda en SAP ERP, quedando habilitada inmediatamente para la suscripción de firmas digitales.
  3. **Caso de Rechazo de Validación:** Si el gestor selecciona `Rechazar`, se exige el ingreso de un comentario/motivo de rechazo, y el Itemplan retorna al estado **`EN OBRA`** para que la contrata corrija partidas o evidencias.
  4. **Notificación Desacoplada a Site Inventory:** Si la obra posee código de desmontaje o solicitud de baja de sitio, el sistema publica un evento asíncrono en Kafka hacia Site Inventory notificando el estado final (`TERMINADO`), ejecutado fuera de la transacción de base de datos.
* **Tipo:** Máquina de Estados / Gestión Financiera y Contractual.
* **Comportamiento en Fallo:** Detiene la transición y deriva a quiebre presupuestal si no hay saldo en SAP para CAPEX.
* **Mensaje Asociado:** `MSG-MAS-037`, `MSG-MAS-CNF-007`, `MSG-MAS-CNF-008`, `MSG-MAS-SUC-006`.

### `RN-MAS-029`: Control de Quiebre por Exceso de Porcentaje en Edición de Obra
* **Descripción:** Durante la aprobación de la validación con incremento de costo:
  1. Si el Itemplan no corresponde a un subproyecto hijo (`flg_hijo = 0`) y el incremento porcentual del monto final sobre el monto original cotizado excede el umbral de tolerancia paramétrica configurado para el contrato/proyecto, el sistema detiene la aprobación estándar.
  2. Desvía automáticamente la obra a la **Bandeja de Quiebre por Porcentaje de Edición**, requiriendo una revisión y dictamen por una jefatura con atribución superior antes de liberar la solicitud de edición.
* **Tipo:** Control Presupuestal / Gestión de Quiebres.
* **Comportamiento en Fallo:** Bloquea la transición directa a Terminado y asigna el Itemplan a la bandeja de quiebres correspondiente.
* **Mensaje Asociado:** `MSG-MAS-038`.







