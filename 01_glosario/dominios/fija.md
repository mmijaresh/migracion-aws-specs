# Dominio de Negocio: Fija (Red Fija / Plan Obra 2.0)

> **Prefijo Oficial de Reglas:** `RN-FIJ-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-FIJ-XXX`  
> **Flujos Oficiales de Referencia:** `02_contexto/flujos/fija/`  
> **Catálogo de Reglas Formales:** [`01_glosario/reglas_negocio/fija.md`](../reglas_negocio/fija.md)

---

## 1. Alcance y Contexto del Dominio Fija

El dominio **Fija** administra la planificación, ingeniería, despliegue, mantenimiento, liquidación y certificación de la infraestructura física de telecomunicaciones de red fija, cubriendo los 9 subprocesos del negocio:
1. **Planta Externa (`FLUJO-FIJ-PEXT`):** Red de transporte, postes, ductos y tendido aéreo/subterráneo con diseño y licencias.
2. **Planta Interna (`FLUJO-FIJ-PIN`):** Centrales telefónicas, salas de datos, MDFs y racks.
3. **Rutas (`FLUJO-FIJ-RUTAS`):** Mantenimiento de troncales ópticas con cálculo automático de MO (23109-6) y 12 materiales.
4. **Sisegos (`FLUJO-FIJ-SISEGOS`):** Enlaces corporativos y circuitos B2B integrados con Web SMART y SIROPE.
5. **Emergencias (`FLUJO-FIJ-EMERGENCIAS`):** Reparación prioritaria con bifurcación por PO_MAT (VR Express sin esperar OC previa) y regularización obligatoria antes de validar la liquidación final.
6. **Mayorista (`FLUJO-FIJ-MAYORISTA`):** Compartición de fibra con imputación obligatoria de PEP/Combinatoria y Grafo.
7. **Cableado de Edificios / Crecimiento Vertical (`FLUJO-FIJ-EDIFICIOS`):** Verticalización en edificios y condominios con partidas de diseño Complejidad Media (`10001-3`) / Complejidad Baja (`DC-BAJA`), y soporte dual para Flujo Regular y Flujo de Pago de Cotización con `PO COTIZACIÓN`.
8. **Monetización (`FLUJO-FIJ-MONETIZACION`):** Adecuación y monetización de activos de infraestructura fija.
9. **Obra Pública (`FLUJO-FIJ-OBRA-PUBLICA`):** Desacoplamiento presupuestal (Madre financia diseño, Hijos ejecutan obra en tramos).

---

## 2. Glosario de Términos Operativos y Sistemas

### 2.1 Sistemas Integrados y Protocolos
* **`Web SMART`:** Plataforma corporativa externa para el ingreso, cotización y seguimiento de solicitudes de clientes B2B. Interopera con HubLean mediante tramas de datos JSON en el flujo de Sisegos.
* **`SIROPE (Sistema de Redes Ópticas y Planta Externa)`:** Plataforma de inventario y topología de red óptica donde se audita el enlace antes de liquidar: **Estado 3** (enlace físico tendido y empalmado) y **Estado 4** (potencia óptica y reflectometría conforme).
* **`Site Inventory`:** Catálogo centralizado de ubicaciones geográficas, MDFs y centrales telefónicas.
* **`SAP ERP (Módulos MM / FI / PM)`:** Sistema de gestión empresarial donde se atienden las Órdenes de Compra, adendas de edición, Vales de Reserva y códigos de certificación contable.

### 2.2 Conceptos Transaccionales y Estructuras Jerárquicas
* **`Itemplan`:** Código único correlativo asignado a toda obra de red fija (ej: `26-3510900001`).
* **`Itemplan Grupal (Madre)`:** Contenedor económico que agrupa múltiples obras individuales para tramitar una única Cesta y OC en SAP.
* **`Itemplan Individual (Hija)`:** Registro hijo vinculado a la OC Grupal que mantiene ejecución física y liquidación técnica propia.
* **`Itemplan Madre / Hijo (Obra Pública)`:** Estructura donde la Madre tramita exclusivamente el expediente de diseño de alta ingeniería (`11000-0`, `11001-9`, `11002-7`) y los Hijos ejecutan las obras físicas por tramos de interferencia vial.
* **`PEP / Combinatoria y Grafo`:** Elementos de la estructura de control de proyectos en SAP necesarios para imputar costos en obras de tipo Mayorista.
* **`VR (Vale de Reserva)`:** Mecanismo formal de reserva y retiro de materiales de los almacenes centrales para su uso en campo.
* **`Código CL (Carta de Liquidación)`:** Identificador correlativo emitido al validar la cotización en Sisegos, necesario para la facturación a clientes corporativos.
* **`Baremo`:** Catálogo maestro de precios unitarios contractuales acordados entre TDP y las Empresas Colaboradoras (EECC).
* **`Acta de Certificación Consolidada`:** Documento digital formal que contiene las 4 firmas jerárquicas requeridas para autorizar el pago a la contratista.
* **`Soft Delete (Inactivación Lógica):`** Mecanismo de persistencia que marca el registro como inactivo (`INACTIVO`) sin eliminar datos históricos, preservando la integridad referencial y contractual con las obras e Itemplans existentes.
* **`Costo Unitario MO:`** Tarifa monetaria base por unidad de mano de obra utilizada en la valorización automática de partidas y presupuestos.
* **`Excepción / Bypass SIROPE:`** Mecanismo de exclusión controlada que exime a determinados subproyectos de la validación técnica de Estados 3 y 4 en SIROPE para viabilizar su liquidación.
* **`Tipo Central:`** Clasificación del nodo o recinto de red (`MDF`, `NODO`, `EBC` - *pendiente de definición técnica completa*).
* **`Tipo Label:`** Tipología de jerarquía topológica y rotulado de planta (`CENTRAL`, `TROBA` - *pendiente de definición de topología*).
* **`Actividad Técnica Operativa:`** Tarea estandarizada de campo asociada a un subproyecto (ej. Desinstalación Cable Multipar, Desmontaje de Rack/Gabinete, Retiro de Jumper Óptico, Apagado de Equipos, Traslado de Trobas).
* **`Ámbitos de Firma EECC:`** Segmentación de permisos de firma digital para usuarios de contrata:
  - **`Despliegue:`** Autoriza firma de actas en obras de repliegue, infraestructura y modernización.
  - **`Operaciones:`** Autoriza firma de actas en mantenimiento y operación continua de planta.
  - **`Calidad Red:`** Autoriza firma de actas en proyectos de aseguramiento y monitoreo.
* **`Asignación Zonal Obligatoria:`** Modalidad de registro donde el campo de Empresa Colaboradora (EECC) queda inmutablemente bloqueado a la contrata natural asignada a la central telefónica.
* **`Asignación Flexible / Sin Restricción de Zona:`** Modalidad de registro que habilita el selector desplegable de EECC en modo editable, permitiendo reasignar la obra a una contratista distinta de la zona para balanceo de carga o atención de contingencias.
* **`Contrata Sugerida vs. Reasignada:`** En asignación flexible, la contrata sugerida es la preseleccionada automáticamente por el mapa al detectar la central; la contrata reasignada es la elegida manualmente por el gestor desde el selector desplegable.
* **`Territorio O&M:`** Demarcación macro-geográfica (ej. Lima Norte, Lima Sur, Provincias) que determina el conjunto de contratistas mantenedoras con contrato marco vigente.
* **`Pase Automático a Obra:`** Mecanismo desatendido que transiciona el Itemplan de forma inmediata a estado `EN OBRA` tras su creación para viabilizar la atención urgente de caídas de red.
* **`Proyecto Especial de Mantenimiento:`** Clasificación de obras O&M por siniestro (cortes, robos, daños, monetización) que exigen cotización previa en PDF y tarifa de mano de obra.
* **`Quiebre por Falta de Saldo SAP:`** Marca operativa asignada a una obra registrada exitosamente en BD cuando la bolsa PEP de SAP carece de disponibilidad presupuestal inmediata.
* **`Régimen Zonal vs No Zonal:`** Clasificación contractual que define si la obra se adscribe estrictamente a la central zonal (Asignación Zonal Estándar) o si aplica asignación libre por territorio (Asignación Libre Territorial).

### 2.3 Ciclo de Vida y Estados Oficiales de la PO (Mano de Obra y Materiales)

Toda Orden de Trabajo / Petición de Obra (PO / PTR), tanto para órdenes de **Mano de Obra (`MO`)** como de **Materiales (`MAT`)**, se rige estrictamente por los siguientes **8 estados operativos**:

1. **`Registrado`:** Estado inicial tras la generación y alta de la orden en el sistema.
2. **`Pre-aprobado`:** Estado técnico mandatorio para el ingreso a las bandejas de aprobación (`/liqui`, `/liquiOpex`), donde la orden cuenta con dimensionamiento y cotización previa. Toda PO que ingresa a estas bandejas se encuentra obligatoriamente en este estado.
3. **`Aprobado`:** Estado formal alcanzado tras la asignación exitosa del Vale de Reserva (VR) o aprobación formal de MO, habilitando la ejecución física y el pase a obra.
4. **`Liquidado`:** Estado tras la ejecución de los trabajos en campo y rendición técnica de partidas o metrados.
5. **`Validado`:** Estado tras la conformidad de la supervisión técnica y control de calidad de la orden.
6. **`Certificado`:** Estado contable y financiero que habilita la emisión del acta de certificación y valorización para pago a la contratista.
7. **`Pre-cancelado`:** Estado transitorio de quiebre o solicitud de anulación donde se sustenta el motivo de baja antes de su cancelación definitiva.
8. **`Cancelado`:** Estado terminal de anulación definitiva de la orden de trabajo.

> **Distinción Crítica (PO vs. ItemPlan en Bandejas de Pre-Aprobación y Aprobación VR):**  
> * **Estado de la PO / PTR:** En las bandejas de aprobación de Vale de Reserva (`/liqui`, `/liquiOpex`), la **PO/PTR** debe encontrarse **estrictamente en estado `Pre-aprobado` (SÍ O SÍ)** (`estado_po = 2`). En la bandeja de pre-aprobación (`/preAprob`), la **PO/PTR** pasa al estado `Pre-aprobado`.
> * **Estado del ItemPlan:** A diferencia de la PO/PTR, para aprobar un VR o pasar una PTR/PO a `Pre-aprobado`, el **ItemPlan NO requiere encontrarse obligatoriamente en estado `En Aprobación`**. El ItemPlan puede encontrarse en **cualquier estado operativo que no sea posterior a `En Obra`** (ej. `Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`), reflejándose en la columna `ESTADO PLAN`. Al pasar el ItemPlan a **`Pre-Liquidado`** (o estados posteriores), el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación. En el dominio Fija, **no existe ningún estado de ItemPlan denominado "Pre-Aprobado"** (este estado pertenece exclusivamente al ciclo de vida de la PTR/PO).

### 2.4 Catálogos Maestros de Subproyectos y Proyectos Fija
* **Catálogo de 28 Estaciones Operativas:**  
  `1: DISEÑO`, `2: COAXIAL`, `3: OC COAXIAL`, `4: FUENTE`, `5: FO`, `6: OC FO`, `7: ENERGIA`, `8: MULTIPAR`, `9: INST. TROBA`, `10: INTEGRACION TROBA`, `11: PIN`, `12: PART. OPTICA`, `13: UM`, `14: AT. CLIENTE`, `15: FO_ALIM`, `16: FO_DIST`, `17: ODF`, `18: RETIRO_CABLE`, `19: RUTA FO`, `20: LICENCIA`, `21: ADICIONALES_EXTRA`, `22: MANTENIMIENTO`, `23: RUTA COAX`, `24: TRANSPORTE`, `25: POSTE`, `26: INFRAESTRUCTURA`, `27: SIN TAPA`, `28: TAPA DAÑADA`.
* **Catálogo de 11 Capas de Red:**  
  `1: CALIDAD Y ACCESO FIJO`, `2: FIJA`, `3: MOVIL`, `4: OBRA PUBLICA`, `5: PLANTA EXTERNA`, `6: REDES IP`, `7: SISTEMAS`, `8: TRANSPORTE`, `9: APAGADO`, `10: O&M`, `11: CALIDAD CORE Y BACKHAUL`.
* **Catálogo de 10 Promotores de Proyecto:**  
  `TECNOLOGÍA`, `B2B`, `MAYORISTA`, `CONCESION`, `HFC`, `PLANIFICACION`, `TRANSPORTE`, `FITEL`, `ADMINISTRACION`, `STC`.
* **Catálogo de 5 Niveles de Complejidad:**  
  `1: MEDIA`, `2: ALTA`, `3: SIN DISEÑO`, `4: GENÉRICO`, `5: BAJA`.
* **Catálogo de 6 Factores de Medición:**  
  `1: UIP`, `2: TROBA`, `3: CTO`, `4: OBRA`, `5: DEPARTAMENTO`, `99: SIN FACTOR DE MEDICION`.
* **Catálogo de 10 Gerencias Institucionales:**  
  `1: Despliegue y Modernización`, `2: PEX`, `3: Calidad de Redes`, `4: Proveedores`, `5: Gestión de Redes`, `6: STC Provincias`, `7: STC Lima`, `8: Planta Externa y Despliegue`, `9: Tecnología`, `10: STC y Acceso Fijo`.
* **Catálogo de 9 Contratistas Homologadas (EECC):**  
  `COBRA`, `COMFICA`, `DOMINION`, `ERICSSON`, `HF TELECOM`, `HUAWEI`, `INDRA`, `LARI`, `LITEYCA`.

---

## 3. Catálogo Oficial de Mensajes del Sistema (`MSG-FIJ`)

| Código | Tipo | Texto Oficial del Mensaje | Regla Asociada | Contexto de Aplicación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-001` | Error | `El Ítem Plan no existe o no se encuentra en el estado requerido para ejecutar esta acción.` | `RN-FIJ-001` | Transiciones de estado |
| `MSG-FIJ-002` | Error | `La cotización no ha sido aprobada por el gestor de Integratel; no se puede generar la solicitud de OC.` | `RN-FIJ-002` | Validación de cotización |
| `MSG-FIJ-003` | Info | `Se ha generado una Solicitud de EDICIÓN OC por diferencia entre el monto liquidado y el monto de la OC inicial.` | `RN-FIJ-003` | Liquidación vs Cotización |
| `MSG-FIJ-010` | Error | `Para Planta Externa es obligatorio contar con Diseño Aprobado, Licencias y Vale de Reserva antes de ejecutar obra.` | `RN-FIJ-010` | Hitos PEXT |
| `MSG-FIJ-012` | Info | `Se calculó automáticamente la partida MO 23109-6 y el paquete de 12 materiales según la Cantidad de Rutas ingresada.` | `RN-FIJ-012` | Alta de Rutas |
| `MSG-FIJ-013` | Error | `No se puede liquidar el Sisego; se requiere la validación conforme de los Estados 3 y 4 en SIROPE y Código CL.` | `RN-FIJ-013` | Liquidación Sisegos |
| `MSG-FIJ-014` | Error | `No se puede validar la obra de Emergencia: la Solicitud de Creación de OC debe estar atendida en SAP ERP.` | `RN-FIJ-014` | Validación de Emergencia |
| `MSG-FIJ-015` | Error | `Debe ingresar el código PEP / Combinatoria y el Grafo de imputación contable para validar la cotización Mayorista.` | `RN-FIJ-015` | Cotización Mayorista |
| `MSG-FIJ-016` | Error | `Debe registrar los parámetros de diseño válidos (Complejidad Media 10001-3 o Baja DC-BAJA).` | `RN-FIJ-016` | Cableado de Edificios / Crecimiento Vertical |
| `MSG-FIJ-017` | Alerta | `La OC Grupal Madre no puede certificarse hasta que el 100% de las obras hijas asociadas estén validadas.` | `RN-FIJ-017` | Cierre OC Grupal |
| `MSG-FIJ-018` | Info | `El Itemplan Madre financia el expediente de diseño; las obras físicas se ejecutarán en los Itemplans Hijos por tramo.` | `RN-FIJ-018` | Obra Pública |
| `MSG-FIJ-019` | Error | `Liquidación incompleta: debe conciliar POs, evidencias As-Built, Vales de Reserva y montos antes de terminar la obra.` | `RN-FIJ-019` | Puntos de control liquidación |
| `MSG-FIJ-020` | Error | `Secuencia de firmas inválida. Se requiere la firma previa del firmante de nivel anterior.` | `RN-FIJ-020` | Bandeja de Firmas Digitales |
| `MSG-FIJ-021` | Error | `El nombre del subproyecto contiene caracteres inválidos o espacios redundantes. Aplique formato UTF-8 válido.` | `RN-FIJ-021` | Mantenimiento de Subproyectos |
| `MSG-FIJ-022` | Error | `No se puede editar un subproyecto en estado INACTIVO. Debe reactivarlo previamente para modificar sus parámetros.` | `RN-FIJ-022` | Mantenimiento de Subproyectos |
| `MSG-FIJ-023` | Error | `Cupo de Itemplan excedido para la fase {fase}. Cantidad registrada ({cant_reg}) ha alcanzado el límite planificado ({cant_plan}).` | `RN-FIJ-023` | Creación de Obras / Cupos Fase |
| `MSG-FIJ-024` | Info | `Configuración de firmas actualizada: Se omite la firma de Jefe EECC para este subproyecto en el Acta de Certificación.` | `RN-FIJ-024` | Firmas de Certificación |
| `MSG-FIJ-025` | Info | `Registro de auditoría delta guardado exitosamente para el subproyecto {subproyecto_id}.` | `RN-FIJ-025` | Auditoría de Modificaciones |
| `MSG-FIJ-026` | Alerta | `Banderas de automatización actualizadas. El comportamiento de VR, Robot OC y adjudicación ha sido reconfigurado.` | `RN-FIJ-026` | Configuración Operativa |
| `MSG-FIJ-027` | Error | `No se puede eliminar la estacion '{estacionDesc}', ya que existen obras con más de 1 PO asociada.` | `RN-FIJ-027` | Candado de Estaciones con POs |
| `MSG-FIJ-028` | Info | `Partidas de complejidad y kit de licencias inyectadas automáticamente en el subproyecto.` | `RN-FIJ-028` | Inyección de Partidas |
| `MSG-FIJ-029` | Info | `Excepción SIROPE actualizada para el subproyecto {subproyecto_id}.` | `RN-FIJ-029` | Bypass SIROPE |
| `MSG-FIJ-030` | Error | `El nombre del proyecto es obligatorio, debe ser único y contener caracteres válidos en codificación UTF-8.` | `RN-FIJ-030` | Mantenimiento de Proyectos |
| `MSG-FIJ-031` | Info | `Parámetros de proyecto guardados exitosamente: Tipos de Central, Tipos de Label y Gerencias asociadas actualizadas.` | `RN-FIJ-031` | Configuración de Proyecto |
| `MSG-FIJ-032` | Info | `Actividad técnica asignada/actualizada correctamente para el subproyecto {subproyecto}.` | `RN-FIJ-032` | Matriz de Actividades |
| `MSG-FIJ-033` | Info | `Permisos y ámbitos del firmante EECC {usuario} actualizados correctamente.` | `RN-FIJ-033` | Padrón de Firmantes EECC |
| `MSG-FIJ-034` | Alerta | `El módulo de registro de obras se encuentra temporalmente en mantenimiento. No se pueden procesar solicitudes.` | `RN-FIJ-034` | Kill-Switch Módulo Registro |
| `MSG-FIJ-035` | Error | `Las coordenadas geográficas se encuentran fuera de los límites del territorio nacional del Perú. Verifique los valores de Latitud (entre -18.350000 y -0.038000) y Longitud (entre -81.330000 y -68.650000).` | `RN-FIJ-035` | Validación Bounding Box Perú |
| `MSG-FIJ-036` | Info | `Central asignada: Zonal {zonal} y Jefatura {jefatura} configuradas automáticamente.` | `RN-FIJ-036` | Cascada Central → Zonal/EECC |
| `MSG-FIJ-037` | Alerta | `La Empresa Colaboradora seleccionada tiene restricciones operativas para esta central y no puede ser asignada a obras de campo.` | `RN-FIJ-037` | Restricción EECC por Central |
| `MSG-FIJ-038` | Info | `Registro exitoso de Itemplan {itemplan}: Obra formalizada correctamente en estado inicial {estado_inicial}.` | `RN-FIJ-038` | Confirmación Registro Itemplan |
| `MSG-FIJ-038A` | Error | `Cupo preventivo agotado: El subproyecto {subproyecto} no cuenta con capacidad planificada disponible en la fase {fase}. Cupo planificado: {cantPlanificada} / Cupo registrado: {cantRegistrada}.` | `RN-FIJ-038` | Control Cupo Preventivo Frontend |
| `MSG-FIJ-038B` | Info | `Fecha prevista de ejecución calculada automáticamente ({fecha_prevista}) en base al SLA de {dias} días del subproyecto seleccionado.` | `RN-FIJ-038` | Cálculo SLA Fecha Prevista |
| `MSG-FIJ-038C` | Error | `Error de formalización: El archivo de sustento adjunto ({nombre_archivo}) excede el límite máximo permitido de 40 MB.` | `RN-FIJ-038` | Restricción Sustento 40 MB |
| `MSG-FIJ-039` | Error | `Acceso denegado: El usuario no cuenta con el Permiso 405 de Gestión O&M para registrar obras de mantenimiento.` | `RN-FIJ-039` | Verificación Permiso 405 |
| `MSG-FIJ-040` | Info | `Territorio actualizado: Empresas colaboradoras filtradas para la jurisdicción {territorio}.` | `RN-FIJ-040` | Asignación EECC por Territorio |
| `MSG-FIJ-041` | Error | `Cotización requerida: Los Proyectos Especiales de O&M (Daños/Cortes/Robos) exigen adjuntar el archivo de cotización PDF.` | `RN-FIJ-041` | Cotización PDF Obligatoria |
| `MSG-FIJ-042` | Info | `Pase automático ejecutado: El Itemplan {itemplan} ha sido derivado directamente a estado EN OBRA para la restitución del servicio.` | `RN-FIJ-042` | Pase Automático EN OBRA |
| `MSG-FIJ-043` | Info | `Umbral económico: Importe de mano de obra (S/ {monto}) no supera el mínimo de S/ 30.00. Se omite emisión de solicitud de OC en SAP.` | `RN-FIJ-043` | Umbral Mínimo OC S/ 30.00 |
| `MSG-FIJ-044` | Alerta | `Alerta presupuestal: Obra {itemplan} registrada correctamente en estado de Quiebre Presupuestal por falta de saldo en SAP.` | `RN-FIJ-044` | Quiebre Saldo SAP |
| `MSG-FIJ-045` | Info | `Modalidad No Zonal activada: Catálogo nacional de Empresas Colaboradoras liberado para asignación flexible O&M.` | `RN-FIJ-045` | Liberación No Zonal O&M |
| `MSG-FIJ-045A` | Info | `Auditoría geográfica registrada: Obra O&M {itemplan} persistida bajo régimen de asignación libre territorial.` | `RN-FIJ-045` | Auditoría No Zonal Libre |

---

## 4. Catálogo Oficial de Perfiles Operativos del Dominio Fija (Glosario SSOT)

> **Regla de Frontera:** Define las responsabilidades y atribuciones de negocio de los perfiles funcionales del dominio **Fija**, sin referencias a sintaxis SQL, tablas ni DDL de base de datos.

### 4.1 Gestión y Supervisión (TDP / Integratel)
* **`TELEFONICA` / `TELEFONICA DUO`:** Usuario corporativo con atribuciones de consulta, seguimiento y aprobación general de obras fijas.
* **`GESTOR` / `GESTOR DE OBRA`:** Operador responsable del ciclo de vida integral de obras de red fija (alta, asignación, seguimiento, liquidación).
* **`GESTOR VIP` / `OPERACION VIP`:** Gestor preferencial para proyectos de alta prioridad, cuentas corporativas y clientes VIP.
* **`JEFE DE OBRA TDP`:** Responsable técnico institucional de Telefónica; aprueba hitos de despliegue y firma técnica en actas.
* **`GERENTE DE OBRA`:** Nivel directivo de TDP que otorga el cierre formal y firma ejecutiva final del Acta de Certificación.
* **`OWNER`:** Propietario de proyectos fija con control de cartera y priorización estratégica.
* **`GESTOR OO.PP`:** Gestor dedicado a interferencias viales, proyectos municipales y obras públicas.
* **`GESTOR GETEC` / `GESTOR GETEC PLANI`:** Gestor de Gestión Económica y Técnica responsable de emisión y atención de órdenes de compra.
* **`CONTROLLER CAP` / `CAP` / `ADM CAP`:** Analista financiero de control presupuestal para inversiones de capital (CAPEX).
* **`GESTOR DE QUIEBRES`:** Especialista en análisis y destrabe de bloqueos presupuestales y operativos (quiebres) que impiden generar OC.

### 4.2 Empresas Colaboradoras (EECC / Contratas)
* **`EECC` / `EECC DUO` / `EECC INTEGRAL`:** Contratista externa encargada de cotizar partidas de baremo, tramitar licencias y ejecutar obra fija.
* **`EECC PIN` / `GESTOR EECC PIN`:** Contratista o gestor especializado en proyectos de Planta Interna.
* **`EECC DISENO`:** Personal técnico de la contrata enfocado en ingeniería de detalle y levantamiento de campo.
* **`EECC BUSCADOR`:** Personal de campo para prospección técnica de rutas ópticas y predios.
* **`EECC MANTENIMIENTO`:** Cuadrillas asignadas al mantenimiento preventivo y correctivo de planta externa.
* **`JEFE DE OBRA EECC`:** Autoridad técnica de la contrata que emite la primera firma de conformidad en el Acta de Certificación.
* **`JEFE DE CUADRILLA` / `CUADRILLA`:** Personal operativo que lidera las labores de tendido y empalme en vía pública.
* **`TECNICO` / `TRACKING` / `DESPACHADOR`:** Técnicos de campo, logística y despacho de materiales para ejecución física.

### 4.3 Diseño, Planificación e Ingeniería
* **`DISENO` / `DISENO MAN. PLANTA` / `DISENO OPERACIONES`:** Ingeniero responsable del diseño de red óptica, validación de trazas y generación de POs de diseño.
* **`GESTOR SISEGO`:** Operador de cotización y diseño para enlaces corporativos y clientes B2B.
* **`COTIZADOR RED`:** Especialista en valorización de partidas de baremo de mano de obra y materiales.
* **`GESTOR LICENCIA` / `GESTOR VR`:** Gestor encargado de permisos municipales y de la gestión de Vales de Reserva de materiales.

### 4.4 Presupuesto, Certificación y Análisis Económico
* **`PRESUPUESTO` / `GESTOR PRESUPUESTAL` / `GESTOR PRESUPUESTO MANT.`:** Analistas de disponibilidad de fondos, bolsas PEP y aprobación presupuestal.
* **`GESTOR OPEX`:** Analista de control de gastos operativos y partidas corrientes.
* **`CERTIFICACION` / `GESTOR CERTIFICACION` / `CERTIFICATION SUPPORT`:** Equipo de auditoría final de liquidación contable y generación de actas.
* **`ANALISIS_ECONOMICO`:** Analista de rentabilidad, costos unitarios y control de variaciones económicas.
* **`GESTOR DE PAGOS`:** Responsable del seguimiento a la conformidad de pago a contratas tras certificación formal.

### 4.5 Validación, Inspección y Calidad
* **`APROBADORES` / `VALIDADOR TDP` / `VALIDADOR DE OBRA` / `VALIDADOR PQT`:** Inspectores encargados de auditar evidencias fotográficas y metrados liquidados.
* **`INSPECCION` / `INSPECTION TDP` / `INSPECCION2`:** Supervisores de calidad técnica y seguridad de obra.
* **`GESTOR VALIDADOR` / `VALD MAN PLANTA`:** Gestor de validación técnica de trabajos de mantenimiento y obras paquetizadas.

### 4.6 Averías y Mantenimiento (O&M)
* **`REGISTRADOR AVERIAS`:** Mesa de ayuda para registro de incidencias y tickets de falla de red.
* **`GESTOR AVERIAS`:** Coordinador de asignación y despacho de cuadrillas de averías.
* **`TECNICO AVERIAS`:** Técnico especialista en reparación de cortes y empalmes de fibra óptica.
* **`GESTOR POSTES`:** Gestor de infraestructura aérea y postes compartidos.
* **`ADMINISTRADOR MNTTO` / `HUBLEAN MANTENIMIENTO` / `OC MANTENIMIENTO`:** Administradores de contratos y órdenes de compra para O&M.

### 4.7 Cuentas de Servicio, Automatización y Soporte
* **`ROBOT SAP` / `ROBOT OC` / `LIBERADOR RPA OC` / `SIOM`:** Cuentas de automatización para interfaz con SAP ERP y SIOM.
* **`ADMINISTRADOR` / `ADMIN HFC` / `SOPORTE` / `SUPPORT CHANNEL`:** Administradores y soporte de plataforma HubLean.



