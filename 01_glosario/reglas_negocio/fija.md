# Reglas de Negocio: Dominio Fija (RN-FIJ)

> **Prefijo Oficial de Reglas:** `RN-FIJ-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-FIJ-XXX`  
> **Flujos Oficiales de Referencia:** `02_contexto/flujos/fija/`  
> **Fuente Oficial:** Manuales Operativos de Procesos de Gestión de Obras Fija v1.0 (Plan Obra 2.0)

---

## 1. Reglas Generales y Filtros Transaccionales

### `RN-FIJ-001`: Validación de Ítem Plan y Estado Operativo
* **Descripción:** El `Itemplan` debe existir en el sistema y encontrarse en el estado requerido para la acción (ej: `CREADO`, `COTIZADO`, `EN OBRA`, `PRE-LIQUIDADO`).
  * **Precisión para Aprobación de VR y Pre-Aprobación de PTR/PO:** No confundir el estado de la **PTR/PO** con el estado del **ItemPlan**. Para pasar una PTR/PO a estado `"Pre-aprobado"` o aprobar su Vale de Reserva (VR), el **ItemPlan** puede encontrarse en **cualquier estado operativo que no sea posterior a `"En Obra"`** (el estado `"En Aprobación"` **no** es obligatorio). El límite operativo es `"En Obra"` debido a que al transicionar a `"Pre-Liquidado"` el sistema valida automáticamente que no existan solicitudes de VR ni materiales pendientes de aprobación.
* **Tipo:** Bloqueante funcional.
* **Mensaje:** `MSG-FIJ-001`.

### `RN-FIJ-002`: Aprobación Obligatoria de Cotización por Integratel
* **Descripción:** No se puede generar una Solicitud de Creación de OC en HubLean si la cotización presentada por la EECC no cuenta con el visto bueno explícito del gestor de Integratel.
* **Tipo:** Validación / Bloqueante.
* **Mensaje:** `MSG-FIJ-002`.

### `RN-FIJ-003`: Verificación de Tolerancia y Edición de OC
* **Descripción:** Si el monto de liquidación final validado por el gestor supera o difiere del monto cotizado original de la OC, HubLean genera automáticamente una Solicitud de `EDICIÓN OC` en estado `PENDIENTE` hacia GETEC/SAP antes de habilitar el paso a certificación.
* **Tipo:** Control Financiero / Disparo Asíncrono.
* **Mensaje:** `MSG-FIJ-003`.

### `RN-FIJ-005`: Verificación y Reserva Presupuestal de Materiales para Vales de Reserva (VR)
* **Descripción:** Toda solicitud de Vale de Reserva (VR) exige la verificación previa de disponibilidad presupuestal en la bolsa PEP de materiales asignada (`monto_temporal > 0`). Si no existe saldo suficiente, la solicitud queda retenida en estado pendiente.
* **Tipo:** Control Presupuestal / Bloqueante Funcional.
* **Mensaje:** `MSG-FIJ-005`.

### `RN-FIJ-006`: Validación de Trama Técnica SIROPE o Estudio de Campo para Aprobación de Diseño
* **Descripción:** La aprobación de la PO de diseño exige la presencia obligatoria de la trama técnica validada en SIROPE o la existencia del informe de Estudio de Campo aprobado para subproyectos de Planta Externa.
* **Tipo:** Validación Técnica / Bloqueante.
* **Mensaje:** `MSG-FIJ-006`.

### `RN-FIJ-008`: Consolidación y Jerarquía de Predios MDU en Crecimiento Vertical
* **Descripción:** En edificaciones de departamentos múltiples (MDU - Multi-Dwelling Unit), las obras se estructuran mediante una jerarquía de Itemplan Madre (que agrupa el expediente técnico y la viabilidad del predio) e Itemplans Hijas por cada vertical o montante física de fibra óptica.
* **Tipo:** Jerarquía de Dominio / Gobernanza de Estructura.
* **Mensaje:** `MSG-FIJ-008`.

---

## 2. Reglas Específicas por Subproceso Fija

### `RN-FIJ-010`: Hitos Secuenciales Obligatorios de Planta Externa (PEXT)
* **Descripción:** Para las obras de Planta Externa (`FLUJO-FIJ-PEXT`), una vez atendida la Orden de Compra de creación (`DISEÑO`), el flujo exige estrictamente el cumplimiento secuencial de tres hitos y estados previos a la ejecución en campo (`EN OBRA`):
  $$\text{1. Aprobación de Diseño (DISEÑO - PO 10001-3)} \longrightarrow \text{2. Aprobación de Licencias (EN LICENCIA - FUITT/Expediente + Voucher)} \longrightarrow \text{3. Atención de Vale de Reserva (EN APROBACIÓN - Grafo + VR)}$$
  Ninguna contratista puede iniciar obra civil ni liquidar partidas sin haber transitado y completado estos 3 hitos en HubLean (salvo excepciones explícitas configuradas como "No requiere licencia" o "No requiere material").
* **Tipo:** Compuerta Secuencial / Bloqueante.
* **Mensaje:** `MSG-FIJ-010`.

### `RN-FIJ-011`: Flujo Directo de Planta Interna (PIN)
* **Descripción:** Las obras de Planta Interna (`FLUJO-FIJ-PIN`) no requieren tramitación de licencias municipales ni afectación de vías públicas. Tras la atención de la OC en SAP, el Itemplan transiciona inmediatamente a la ejecución física y liquidación directa en sala de datos o MDF.
* **Tipo:** Optimización de Flujo.
* **Mensaje:** `MSG-FIJ-011`.

### `RN-FIJ-012`: Cálculo Automático de Partidas en Rutas por 'Cantidad de Rutas'
* **Descripción:** En el flujo de Rutas (`FLUJO-FIJ-RUTAS`), el registro del campo `Cantidad de Rutas` por el gestor dispara el cálculo automático de la cotización sin requerir carga manual de la EECC:
  - Partida de Mano de Obra: `23109-6` (multiplicada por la cantidad de rutas).
  - Paquete estandarizado de **12 materiales** con asignación automática para despacho mediante Vale de Reserva (VR).
  El Itemplan pasa directamente al estado `PDT. OC`.
* **Tipo:** Automatización / Cálculo Preconfigurado.
* **Mensaje:** `MSG-FIJ-012`.

### `RN-FIJ-013`: Protocolo Bidireccional Web SMART y Validaciones SIROPE
* **Descripción:** En el flujo de Sisegos (`FLUJO-FIJ-SISEGOS`):
  1. La solicitud ingresa automáticamente mediante trama JSON desde Web SMART con datos del cliente y ancho de banda.
  2. La validación de cotización genera un código de Carta de Liquidación (`CL`) obligatorio.
  3. Previo a la liquidación, el sistema valida la conformidad en SIROPE: **Estado 3 (Enlace Físico Construido)** y **Estado 4 (Conectividad y Potencia Óptica Conforme)**.
* **Tipo:** Integración Externa / Calidad de Servicio.
* **Mensaje:** `MSG-FIJ-013`.

### `RN-FIJ-014`: Excepción Operativa en Emergencias (VR Inmediato sin OC previa si hay PO_MAT y Bloqueo en Validación de Obra)
* **Descripción:** En obras de Emergencia (`FLUJO-FIJ-EMERGENCIAS`):
  1. Si la cotización incluye PO de Materiales (`PO_MAT`), el sistema transiciona a `EN APROBACIÓN` para asociar Grafo y asignar Vale de Reserva (VR), transitando de inmediato a `EN OBRA` para iniciar los trabajos en campo sin requerir la atención previa de la Orden de Compra (OC) en SAP.
  2. Si no registra materiales (solo Mano de Obra), se requiere la atención previa de la Creación de OC por ROBOTOC/GETEC para transicionar a `EN OBRA`.
  3. En la fase de terminación (`TERMINADO`), el sistema bloquea obligatoriamente la validación total de la obra si la solicitud de Creación de OC no ha sido atendida en SAP ERP.
* **Tipo:** Excepción Operativa / Urgencia / Control de Integración.
* **Mensaje:** `MSG-FIJ-014`.

### `RN-FIJ-015`: Asignación Mandatoria de PEP/Combinatoria y Grafo en Mayorista
* **Descripción:** En el flujo de Mayorista (`FLUJO-FIJ-MAYORISTA`), al momento de validar la cotización económica, el gestor de Integratel debe imputar obligatoriamente la estructura contable de SAP: código `PEP / Combinatoria` y código de `Grafo`. Sin estos datos, no se genera la solicitud de Creación de OC.
* **Tipo:** Validación Contable / Auditoría.
* **Mensaje:** `MSG-FIJ-015`.

### `RN-FIJ-016`: Parámetros de Diseño y Carga Masiva en Cableado de Edificios / Crecimiento Vertical (CV)
* **Descripción:** En Cableado de Edificios / Crecimiento Vertical (`FLUJO-FIJ-EDIFICIOS`):
  1. El alta inicial se realiza mediante carga masiva de Itemplans por el Gestor de Integratel (empresa asociada TDP).
  2. En la fase de Ejecución de Diseño, la EECC debe clasificar y cargar la ingeniería seleccionando la complejidad: Complejidad Media (partida estándar `10001-3`) o Complejidad Baja (partida/código estándar `DC-BAJA`).
  3. Si la cotización es rechazada en la validación, el Itemplan original transiciona a `CANCELADO` y se habilita el Flujo para el Pago de Cotización mediante un nuevo Itemplan con `PO COTIZACIÓN`.
* **Tipo:** Parámetros de Diseño / Masivo / Flujos de Proceso.
* **Mensaje:** `MSG-FIJ-016`.

### `RN-FIJ-017`: [MOVIDO A INSUMOS] Consolidación Jerárquica y Herencia de OC en Itemplan Grupal
* **Descripción:** *(Regla fuera de alcance del dominio Fija. El flujo `FLUJO-FIJ-OC-GRUPAL` fue movido a `insumos/oc_grupal.md` por pertenecer a un dominio no mapeado).*
* **Tipo:** Insumo Externo / No Mapeado.
* **Mensaje:** `MSG-FIJ-017`.

### `RN-FIJ-018`: Desacoplamiento de Diseño y Obra en Obra Pública
* **Descripción:** En Obra Pública (`FLUJO-FIJ-OBRA-PUBLICA`):
  - El **Itemplan Madre** financia y tramita exclusivamente las partidas de diseño de alta ingeniería (`11000-0` Expediente Técnico, `11001-9` Estudio de Suelos y `11002-7` Permisos Especiales MTC).
  - Los **Itemplans Hijos** se generan por cada tramo físico afectado para ejecutar y liquidar las partidas de obra civil y materiales (MO y MAT).
* **Tipo:** Desacoplamiento de Procesos / Jerarquía.
* **Mensaje:** `MSG-FIJ-018`.

### `RN-FIJ-019`: Los 4 Puntos de Control Obligatorios para Liquidar Obra
* **Descripción:** Ninguna obra de red fija puede transicionar del estado `PRE-LIQUIDADO` al estado `TERMINADO` sin que el gestor de Integratel valide en `Bandeja Validación`:
  1. Conformidad de metrados y partidas en POs de mano de obra.
  2. Carga completa de evidencias documentales y fotográficas As-Built.
  3. Cierre y devolución de materiales sobrantes de Vales de Reserva (VR).
  4. Conciliación económica final frente al monto de la OC inicial.
* **Tipo:** Calidad de Cierre / Bloqueante.
* **Mensaje:** `MSG-FIJ-019`.

### `RN-FIJ-020`: Circuito Universal Jerárquico de Firmas Digitales en Solicitud de Certificación
* **Descripción:** El proceso de Firma Digital o Firma de Acta consiste en la aprobación, validación o rechazo explícito de la **Solicitud de Orden de Compra (OC) de tipo Certificación (`codigo_solicitud`)** asociada a un Itemplan. En todos los subprocesos de Fija, la aprobación de dicha solicitud exige el cumplimiento inmutable del orden secuencial de cuatro niveles:
  $$\text{Nivel 1: Jefe EECC} \longrightarrow \text{Nivel 2: Supervisor Integratel} \longrightarrow \text{Nivel 3: Jefe TDP} \longrightarrow \text{Nivel 4: Gerente TDP}$$
  El sistema bloquea la firma de la Solicitud de Certificación para cualquier nivel superior si el nivel precedente no ha firmado electrónicamente.
* **Tipo:** Seguridad / Gobernanza de Firmas.
* **Mensaje:** `MSG-FIJ-020`.


---

## 3. Reglas de Mantenimiento de Maestros y Configuración de Subproyectos

### `RN-FIJ-021`: Normalización, Sanitización y Validación de Texto en Subproyectos
* **Descripción:** Al registrar o actualizar la denominación de un Subproyecto, el sistema aplica recorte automático de espacios en blanco al inicio y al final (`trim`), valida codificación de caracteres estándar (UTF-8) y restringe caracteres no imprimibles o secuencias malformadas para garantizar interoperabilidad entre plataformas y servicios de búsqueda.
* **Tipo:** Validación de Entrada / Calidad de Datos.
* **Mensaje:** `MSG-FIJ-021`.

### `RN-FIJ-022`: Inactivación Lógica y Bloqueo de Edición en Estado Inactivo
* **Descripción:** Los Subproyectos no se eliminan físicamente del sistema para preservar la integridad histórica y contractual de las obras asociadas. La inactivación requiere confirmación explícita del usuario y transiciona el subproyecto al estado `INACTIVO`. Todo subproyecto en estado `INACTIVO` tiene deshabilitada y oculta la opción de edición de parámetros; para modificar su configuración debe ser previamente reactivado al estado `ACTIVO`.
* **Tipo:** Ciclo de Vida / Integridad Referencial.
* **Mensaje:** `MSG-FIJ-022`.

### `RN-FIJ-023`: Control Bloqueante de Cupos de Obra por Fase Anual
* **Descripción:** Para la fase anual activa (año en curso / 2026 en adelante), el sistema valida en tiempo real la cantidad de obras creadas, excluyendo aquellas canceladas o anuladas. Si la cantidad de obras registradas alcanza o supera el cupo planificado para el subproyecto, se bloquea la creación de nuevas obras hasta que un usuario autorizado amplíe el cupo planificado. Las fases anuales históricas (2017 a 2025) permanecen en modo de solo lectura para auditoría.
* **Tipo:** Control Presupuestal / Regla Bloqueante.
* **Mensaje:** `MSG-FIJ-023`.

### `RN-FIJ-024`: Condicionamiento y Exclusión Dinámica de Firma Jefe EECC en Actas
* **Descripción:** El parámetro de gobernanza de firmas de contratista define el circuito de suscripción del Acta de Certificación:
  - **Habilitado (Requiere Firma EECC):** La firma del Jefe de la Empresa Colaboradora es obligatoria como Nivel 1 en el flujo jerárquico.
  - **Deshabilitado (Omite Firma EECC):** El circuito omite el escalón de la contrata e inicia directamente con la revisión y firma del Supervisor de Red Fija de la operadora, manteniendo intacta la jerarquía superior de aprobación.
* **Tipo:** Gobernanza de Firmas / Flujo Dinámico.
* **Mensaje:** `MSG-FIJ-024`.

### `RN-FIJ-025`: Auditoría y Trazabilidad Transaccional Delta de Modificaciones
* **Descripción:** Toda operación de alta, modificación de parámetros o cambio de estado de un subproyecto genera un registro inmutable en la bitácora de auditoría. El registro almacena identificador del subproyecto, marca temporal oficial, usuario responsable, tipo de operación, canal/IP de procedencia y la estructura diferencial (delta) detallando los valores previos y nuevos de cada campo modificado.
* **Tipo:** Trazabilidad / Auditoría Regulatoria.
* **Mensaje:** `MSG-FIJ-025`.

### `RN-FIJ-026`: Orquestación y Gobernanza de Banderas de Automatización Operativa
* **Descripción:** Las banderas de configuración del subproyecto rigen el comportamiento automático de los motores de ejecución:
  1. **Aprobación Automática de VR:** Permite la aprobación desatendida del Vale de Reserva de materiales sin requerir validación manual de almacén.
  2. **Adjudicación Automática:** Asigna automáticamente la contratista de campo según la matriz de capacidades y zonificación territorial.
  3. **Modalidad Paquetizado:** Define si el subproyecto opera bajo el modelo estándar o bajo el modelo paquetizado de actividades.
  4. **Tipo de Financiamiento (OPEX / CAPEX):** Establece el esquema de imputación contable (Combinatoria presupuestal vs. Código PEP).
  5. **Atención Robotizada OC:** Habilita el procesamiento automático y desatendido de órdenes de compra mediante agentes RPA en el ERP corporativo.
  6. **Bypass de Calidad SIROPE:** Determina si el subproyecto requiere o está exento de la verificación de red en SIROPE (`RN-FIJ-029`).
* **Tipo:** Automatización Operativa / Configuración de Negocio.
* **Mensaje:** `MSG-FIJ-026`.

### `RN-FIJ-027`: Candado de Protección en Desvinculación de Estaciones con Obras Activas
* **Descripción:** Durante la edición de un subproyecto, el sistema prohíbe desvincular o remover una estación si existen obras o posiciones de orden de trabajo en curso vinculadas a dicha estación. El sistema notifica al usuario y bloquea la remoción hasta que no existan obras dependientes activas.
* **Tipo:** Integridad Operativa / Regla Bloqueante.
* **Mensaje:** `MSG-FIJ-027`.

### `RN-FIJ-028`: Asignación Automática de Partidas por Nivel de Complejidad y Kit de Licencias
* **Descripción:** Al configurar un subproyecto:
  1. Según el nivel de complejidad seleccionado (Baja, Media, Alta, Sin Diseño o Genérico), el sistema asocia automáticamente el catálogo estándar de partidas y actividades técnicas correspondientes a dicho baremo.
  2. Si se incluye la estación de Licencias en el subproyecto, el sistema incorpora de manera automática el kit de partidas estandarizadas de gestión de permisos municipales y gubernamentales.
* **Tipo:** Automatización de Ingeniería / Regla de Negocio.
* **Mensaje:** `MSG-FIJ-028`.

### `RN-FIJ-029`: Excepción y Gobierno de Validación de Red en SIROPE
* **Descripción:** La exigencia de verificación técnica de planta externa en SIROPE (conformidad de empalmes ópticos y niveles de atenuación) se gobierna mediante la política de excepción del subproyecto:
  - **Requisito Exigible:** El subproyecto exige la validación formal de estados de red en SIROPE como condición previa para liquidar obras.
  - **Excepción / Bypass Autorizado:** El subproyecto queda formalmente exento de dicha validación, permitiendo avanzar al cierre técnico de forma directa para despliegues especiales o de mantenimiento menor.
* **Tipo:** Integración de Red / Gobernanza de Calidad.
* **Mensaje:** `MSG-FIJ-029`.

---

## 4. Reglas de Maestros de Proyectos, Actividades Técnicas y Padrón de Firmantes

### `RN-FIJ-030`: Normalización, Sanitización UTF-8 y Unicidad en Denominación de Proyectos
* **Descripción:** Al crear o modificar la denominación de un Proyecto en el maestro central, el sistema aplica sanitización obligatoria (`trim` en ambos extremos), valida codificación estándar UTF-8 y rechaza caracteres de control o incompatibles para evitar inconsistencias en consultas multi-plataforma. Asimismo, valida la no existencia previa de otro proyecto activo con la misma denominación normalizada.
* **Tipo:** Validación de Entrada / Integridad de Datos.
* **Mensaje:** `MSG-FIJ-030`.

### `RN-FIJ-031`: Parametrización Multi-Atributo de Infraestructura y Gerencia en Proyectos
* **Descripción:** Todo proyecto debe registrar de forma obligatoria y consistente su asignación a:
  1. Uno o más **Tipos de Central** (`MDF`, `NODO`, `EBC`).
  2. Uno o más **Tipos de Label** (`CENTRAL`, `TROBA`).
  3. Una o más **Gerencias Responsables** dentro del catálogo institucional de 10 gerencias autorizadas.
  La actualización de estos parámetros se aplica de manera atómica para todas las obras que se creen a partir de la confirmación del cambio.
* **Tipo:** Configuración de Dominio / Integridad Estructural.
* **Mensaje:** `MSG-FIJ-031`.

### `RN-FIJ-032`: Matriz Operativa M:N de Actividades Técnicas por Subproyecto
* **Descripción:** La vinculación entre Subproyectos y Actividades Técnicas de campo opera bajo un modelo de relación múltiple (M:N). Cada asignación permite asociar una tarea estandarizada (ej. Desinstalación Cable Multipar, Desmontaje de Rack/Gabinete, Retiro de Jumper Óptico, Apagado de Equipos, Traslado de Trobas) a un subproyecto específico para gobernar las opciones disponibles en la ejecución operativa. La reasignación o desvinculación actualiza el catálogo disponible sin alterar las actividades ya liquidadas en obras históricas.
* **Tipo:** Parametrización Operativa / Relación M:N.
* **Mensaje:** `MSG-FIJ-032`.

### `RN-FIJ-033`: Gobernanza de Firmantes EECC con Segmentación por Ámbitos y Edición Inline
* **Descripción:** El padrón de firmantes de Empresas Colaboradoras (EECC) autoriza a usuarios específicos de contratistas para suscribir digitalmente Actas de Certificación. Cada firmante debe contar con asignación explícita de Tipo de Planta (`PLANTA EXTERNA` / `PLANTA INTERNA`) y una o más banderas de ámbito operativo:
  - **Despliegue:** Habilita la firma de actas en obras de repliegue, infraestructura y modernización.
  - **Operaciones:** Habilita la firma de actas en el circuito de mantenimiento y operación de planta.
  - **Calidad Red:** Habilita la firma de actas en proyectos de aseguramiento y monitoreo.
  La interfaz permite edición directa en grilla (inline); al guardar, el sistema valida la coherencia de los ámbitos asignados y actualiza los permisos de firma en tiempo real.
* **Tipo:** Gobernanza de Seguridad / Autorización de Firmas.
* **Mensaje:** `MSG-FIJ-033`.

## 5. Reglas del Proceso de Registro Individual de Itemplan

### `RN-FIJ-034`: Modo Mantenimiento Transaccional del Módulo de Registro
* **Descripción:** El módulo de Registro Individual de Itemplan cuenta con un mecanismo de bloqueo operativo (Kill-Switch) controlado por una bandera de estado en la configuración del sistema. Cuando dicha bandera se activa por el administrador:
  1. El interceptor de backend rechaza toda petición de creación de nuevo Itemplan, devolviendo respuesta de servicio no disponible.
  2. La interfaz de usuario detecta el estado de mantenimiento al cargar el formulario y deshabilita todos los controles de entrada, mostrando el aviso correspondiente.
  3. El administrador es el único perfil autorizado para activar y desactivar el modo mantenimiento del módulo.
  Adicionalmente, el selector de Proyectos en el formulario de alta filtra únicamente proyectos activos con subproyectos paquetizados de Planta Externa, excluyendo de forma sistémica las gerencias no elegibles configuradas (ej. gerencias de tipo administrativo que no gestionan obras de campo), asegurando que el gestor solo vea proyectos válidos para su ámbito operativo.
* **Tipo:** Control Operativo / Kill-Switch de Módulo.
* **Mensaje:** `MSG-FIJ-034`.

### `RN-FIJ-035`: Geocercado Bounding Box Perú para Coordenadas Geográficas
* **Descripción:** Todo Itemplan de Red Fija que requiera asociación geográfica debe registrar las coordenadas del punto de intervención en formato decimal WGS84. El sistema valida en el servidor que las coordenadas ingresadas se encuentren dentro del bounding box oficial del territorio nacional del Perú:
  - **Latitud (Coordenada Y) permitida:** entre `-18.350000` y `-0.038000` (norte y sur del territorio continental e insular).
  - **Longitud (Coordenada X) permitida:** entre `-81.330000` y `-68.650000` (occidente e hinterland amazónico).
  Si el punto geográfico indicado por el usuario (ya sea mediante entrada numérica directa o mediante selección de pin en el visor cartográfico interactivo) no cumple ambos rangos simultáneamente, el sistema rechaza el registro emitiendo el error correspondiente antes de ejecutar cualquier persistencia.
* **Tipo:** Validación Geoespacial / Bloqueante.
* **Mensaje:** `MSG-FIJ-035`.

### `RN-FIJ-036`: Cascada Reactiva Determinística: Central → Zonal, Jefatura y Nombre de Plan; y Factor de Medición Dinámico por Subproyecto
* **Descripción:** Esta regla gobierna dos mecanismos reactivos del formulario de registro:

  **A. Cascada Determinística por Central:**
  Al seleccionar la Central (MDF) — ya sea de forma manual desde el catálogo o mediante selección del punto en el mapa interactivo por proximidad geográfica — el sistema resuelve automáticamente y sin intervención del usuario los siguientes campos:
  1. `Zonal`: Campo de solo lectura autocompletado con la zonal asociada de forma permanente a la central.
  2. `Jefatura`: Campo oculto (`hidden`) inyectado automáticamente con la clasificación territorial de la central (`LIMA` = 1, `PROVINCIA` = 2), utilizado internamente para el costeo diferencial de mano de obra.
  3. `Empresa Colaboradora (EECC)`: Preselección automática de la contratista natural asignada a la central, con posibilidad de cambio manual dentro del listado permitido.
  4. `Nombre del Plan`: Campo de texto autocompuesto con el Indicador de sitio más la descripción de la Central seleccionada. El gestor puede editar el nombre resultante antes de confirmar el registro.

  **B. Factor de Medición Dinámico por Subproyecto:**
  Al seleccionar el Subproyecto, el formulario consulta el factor de medición configurado para dicho subproyecto y muestra o oculta el campo de cantidad específico según corresponda:
  - `Factor 1 (UIP) / Factor 2 (TROBA) / Factor 3 (CTO) / Factor 4 (OBRA) / Factor 5 (DEPARTAMENTO)`: No requiere campo adicional en el formulario de alta; flujo estándar.
  - `Factor Rutas (identificador de Rutas)`: Muestra el campo `Cantidad de Rutas` como obligatorio.
  - `Factor DSLAM (Apagado Tecnología)`: Muestra el campo `Cantidad de Líneas` como obligatorio.
  - `Factor Cotizaciones B2B (Crecimiento Vertical)`: Muestra el campo `Cantidad de Cotizaciones` como obligatorio.
  - `Sin Factor de Medición (99)`: No muestra campos adicionales; flujo estándar.
  Adicionalmente, según los atributos del subproyecto, el formulario muestra u oculta los controles de `Infraestructura Coaxial`, `Infraestructura FO` y activa la `Adjudicación Automática de EECC` si el subproyecto tiene dicha bandera habilitada (`RN-FIJ-026`).
* **Tipo:** Automatización de Formulario / Interacción Reactiva.
* **Mensaje:** `MSG-FIJ-036`.

### `RN-FIJ-037`: Asignación, Restricción y Flexibilidad de Empresa Colaboradora (EECC) por Zona y Trazabilidad Geográfica
* **Descripción:** Esta regla gobierna la asignación y restricción de Empresas Colaboradoras (EECC) según la modalidad de registro operativa:

  **A. Asignación y Restricción de EECC por Modo de Operación:**
  - **Escenario Con Restricción de Zona (Por Defecto):** El campo `EMPRESA COLABORADORA` se presenta como un dato de solo lectura bloqueado (`disabled`), fijado inmutablemente a la contrata natural de la central telefónica (MDF).
  - **Escenario Sin Restricción de Zona (Asignación Flexible):** El campo `EMPRESA COLABORADORA` se desbloquea como un selector desplegable activo (dropdown editable). Al posicionar el pin en el mapa, el sistema muestra por defecto la contrata natural como sugerencia inicial, otorgando al gestor la facultad de reasignar libremente la obra a cualquier otra contrata homologada activa.
  - **Exclusión Mandatoria de EECC ID 11:** En todas las modalidades de registro, la EECC con ID 11 (`NO ASIGNADA` / `RESTRINGIDA`) se presenta con el atributo `disabled="disabled"`, impidiendo de forma inalterable su selección para obras de campo.

  **B. Auditoría de Trazabilidad Geográfica por Zona:**
  Toda creación de Itemplan genera, además del log transaccional principal (`RN-FIJ-025`), un registro complementario de trazabilidad geográfica (Log de Zona) que vincula el nuevo Itemplan con su clasificación territorial:
  - `Asignación Zonal Estándar`: El Itemplan fue registrado en el contexto de una central con asignación zonal inalterable.
  - `Asignación Libre (Sin Restricción Zonal)`: El Itemplan fue registrado en modalidad sin restricción zonal (asignación flexible de contratista).
  Este registro inmutable permite auditar retrospectivamente la distribución geográfica de obras y la correcta asignación territorial de contratas.
* **Tipo:** Gobernanza de Asignación / Trazabilidad Geográfica.
* **Mensaje:** `MSG-FIJ-037`.

### `RN-FIJ-038`: Control Preventivo de Cupo por Fase, Proyección de Fecha por SLA y Estado Inicial Variable según Tipología
* **Descripción:** Esta regla agrupa tres comportamientos del sistema que condicionan el resultado del proceso de alta de Itemplan:

  **A. Control Preventivo de Cupo por Fase Anual (acción en frontend):**
  Al seleccionar el Subproyecto, el formulario de registro consulta en tiempo real el cupo disponible del subproyecto en la fase anual activa, comparando `cantRegistrada` vs. `cantPlanificada`. Si `cantRegistrada >= cantPlanificada`, el botón de confirmación queda bloqueado en la interfaz de usuario mostrando `MSG-FIJ-038A` **antes de intentar enviar** la petición al servidor. Esta validación preventiva en frontend complementa el control bloqueante de `RN-FIJ-023` que opera en el servidor, reduciendo peticiones fallidas y mejorando la experiencia de usuario. Si el cupo está disponible, el botón permanece habilitado.

  **B. Proyección Automática de Fecha Prevista de Ejecución:**
  Al ingresar o modificar la `Fecha de Inicio` del Itemplan, el formulario calcula automáticamente la `Fecha Prevista de Ejecución` sumando los días del SLA de ejecución configurado para el Subproyecto seleccionado:
  - SLA de 30 días: Fecha Prevista = Fecha Inicio + 30 días calendario.
  - SLA de 60 días: Fecha Prevista = Fecha Inicio + 60 días calendario.
  - SLA de 90 días: Fecha Prevista = Fecha Inicio + 90 días calendario.
  - SLA de 180 días: Fecha Prevista = Fecha Inicio + 180 días calendario.
  El sistema muestra el resultado calculado en el campo de fecha prevista con una notificación informativa (`MSG-FIJ-038B`). El gestor puede ajustar manualmente la fecha calculada si es necesario.

  **C. Estado Inicial Variable según Configuración de Subproyecto y Tipología de Obra:**
  El estado en que nace el Itemplan al ser creado no es fijo; depende de la configuración del subproyecto y la tipología de obra:
  - **PRE-REGISTRO (estándar):** Estado por defecto para la mayoría de subproyectos de Planta Externa, Planta Interna, Sisegos, Mayorista, Cableado de Edificios y Obra Pública.
  - **PRE-DISEÑO:** Para subproyectos de Planta Interna que inician con una etapa de diseño en sala de datos antes de tramitar la OC.
  - **PDT. OC (Pendiente de OC):** Para Rutas, donde el cálculo automático de MO y materiales permite saltar directamente a la solicitud de OC sin cotización manual de la EECC.
  - **EN OBRA (pase automático):** Para subproyectos que tienen configurada la bandera de pase automático (`getIdEstadoPlanCambio`), el Itemplan nace directamente en estado `EN OBRA` omitiendo las etapas de pre-registro y aprobación.
  - **PRE-REGISTRO (emergencias con cotización):** Para Emergencias (`FLUJO-FIJ-EMERGENCIAS`), el Itemplan se registra en `PRE-REGISTRO`, y tras cotización y validación, transiciona a `EN APROBACIÓN` $\rightarrow$ `EN OBRA` con Vale de Reserva express si registra `PO_MAT` (sin esperar OC previa), o a `EN OBRA` tras atenderse la OC si es solo MO (`RN-FIJ-014`).
* **Tipo:** Control Preventivo de UI / Automatización de Fechas / Máquina de Estados.
* **Mensajes:** `MSG-FIJ-038A` (cupo agotado), `MSG-FIJ-038B` (fecha calculada).

---

## 6. Reglas del Proceso de Registro de Operaciones y Mantenimiento (O&M / OIM)

### `RN-FIJ-039`: Restricción Exclusiva de Gerencias Institucionales O&M y Permiso 405
* **Descripción:** El acceso al formulario de registro de Itemplans de O&M exige la presencia activa del Permiso 405 en el token JWT / sesión del usuario. Asimismo, el selector de proyectos restringe obligatoriamente la lista a las tres gerencias institucionales autorizadas de mantenimiento:
  1. Gerencia de Operaciones y Mantenimiento Planta Externa (PEX).
  2. Gerencia de Territorio STC Lima.
  3. Gerencia de Planta Externa y Despliegue.
  Cualquier otra gerencia corporativa queda excluida del selector para prevenir errores de imputación.
* **Tipo:** Control de Acceso RBAC / Filtro de Dominio.
* **Mensaje:** `MSG-FIJ-039`.

### `RN-FIJ-040`: Asignación y Adjudicación de Contratista por Territorio Macro y Validación Tecnológica Coax/FO
* **Descripción:** En el módulo O&M, la Empresa Colaboradora (EECC) ejecutante no se supedita a la central física MDF; se resuelve a partir del selector macro de Territorio, desplegando únicamente contratistas con contrato marco de mantenimiento vigente en dicha jurisdicción. El sistema valida la presencia de tecnología Coaxial (HFC) o Fibra Óptica (FO) en el subproyecto para delimitar las actividades técnicas de reparación autorizadas.
* **Tipo:** Gobernanza Territorial / Validación Tecnológica.
* **Mensaje:** `MSG-FIJ-040`.

### `RN-FIJ-041`: Motor de Tipificación Operativa O&M y Reglas de Cotización
* **Descripción:** Todo Itemplan registrado en O&M se clasifica en una de tres tipologías operativas:
  - **Proyectos Especiales (Daños, Cortes, Robos, Emergencias, Monetización):** Exigen cotización previa obligatoria, carga obligatoria de archivo PDF de cotización y tarifa de mano de obra previa activa.
  - **Rutas de Mantenimiento (Capex / Opex):** Exentas de cotización previa, requieren ingresar una `Cantidad de Rutas` mayor a cero y calculan automáticamente la mano de obra y materiales.
  - **Proyectos Ordinarios OPEX:** Exentos de cotización previa, imputan directamente el gasto operativo según el costo unitario del subproyecto.
* **Tipo:** Tipificación Operativa / Regla de Cotización.
* **Mensaje:** `MSG-FIJ-041`.

### `RN-FIJ-042`: Máquina de Estados O&M y Pase Automático Desatendido a EN OBRA para Restitución de Servicio
* **Descripción:** Para atender averías masivas e interrupciones de servicio sin paradas administrativas:
  - **Pase Automático Activo:** Si el subproyecto tiene configurada la bandera de pase automático (`getIdEstadoPlanCambio`), la obra nace en estado `PRE-DISEÑO` y transiciona de forma inmediata y desatendida al estado `EN OBRA` en la misma transacción atómica, escribiendo el log de auditoría correspondiente.
  - **Sin Pase Automático (Flujo Ordinario):** Obras con cotización nacen en `PRE-REGISTRO`; obras sin cotización nacen en `PRE-DISEÑO` y ejecutan auto-adjudicación automática a la contrata según los días de SLA asignados.
* **Tipo:** Máquina de Estados / Transición Desatendida.
* **Mensaje:** `MSG-FIJ-042`.

### `RN-FIJ-043`: Umbral Mínimo Financiero de Emisión de Orden de Compra (> S/ 30.00)
* **Descripción:** Las solicitudes automáticas de Creación de Orden de Compra en SAP para obras O&M se procesan únicamente si el importe acumulado de mano de obra supera el umbral de **S/ 30.00**. Importes iguales o inferiores omiten el trámite en el ERP para evitar la saturación con peticiones micro-económicas.
* **Tipo:** Control Financiero / Umbral de Emisión.
* **Mensaje:** `MSG-FIJ-043`.

### `RN-FIJ-044`: Control de Quiebre Presupuestal SAP por Insuficiencia de Saldo sin Aborto Transaccional
* **Descripción:** Si al intentar registrar la solicitud de OC en SAP la consulta de disponibilidad presupuestal reporta falta de saldo en la bolsa PEP asignada, el sistema **no revierte** la transacción de creación de la obra. El Itemplan se persiste exitosamente en la base de datos y se asigna con la marca de `Quiebre Presupuestal` (`idMotivoQuiebre = 85`) para su destrabe posterior por la célula de quiebres.
* **Tipo:** Resiliencia Transaccional / Control de Quiebres.
* **Mensaje:** `MSG-FIJ-044`.

### `RN-FIJ-045`: Asignación Territorial de EECC en O&M y Excepción Libre en Modalidad No Zonal
* **Descripción:** En el módulo O&M, la Empresa Colaboradora (EECC) se asigna por defecto filtrando únicamente las contratistas homologadas con contrato marco en la jurisdicción del Territorio seleccionado (`RN-FIJ-040`). Al acceder en modalidad "Sin Restricción de Zona" (No Zonal O&M), el sistema libera el selector desplegable desplegando el catálogo nacional completo de EECCs activas, permitiendo adjudicar la obra a cualquier contrata del territorio nacional. La operación preserva estrictamente los demás controles de seguridad, gerencias, tipificación O&M, pase a obra y quiebres presupuestales SAP, registrando la transacción bajo régimen de asignación libre territorial en el log de auditoría geográfica.
* **Tipo:** Gobernanza de Asignación / Asignación Libre Territorial.
* **Mensaje:** `MSG-FIJ-045`.

### `RN-FIJ-046`: Parametrización del Catálogo Maestro de Motivos de Quiebre (NoBot) y Regla de Liberación Masiva
* **Descripción:** El catálogo maestro de motivos de quiebre recopila las causales manuales (NoBot) de interrupción de obras e Itemplans. Cada motivo exige definir su descripción funcional, el área o rol responsable de la resolución (`GETEC`, `Despliegue` o `Despliegue y GETEC`) y el indicador de `Liberación Masiva`. Cuando un motivo tiene activa la liberación masiva, el motor de presupuestos permite destrabar de forma automática y en lote todas las obras asociadas una vez detectada disponibilidad de saldo presupuestal en las bolsas PEP.
* **Tipo:** Gobernanza de Catálogos / Automatización Operativa.
* **Mensaje:** `MSG-FIJ-046`.

### `RN-FIJ-047`: Mapeo de Equivalencias y Nomenclatura Robot RPA vs. Motivo de Quiebre e Indicador de Excepción
* **Descripción:** La matriz de tipificaciones del robot RPA vincula la `Nomenclatura del Robot` (descripción literal emitida por el bot durante el procesamiento automático) con un `Motivo de Quiebre` maestro del sistema. Cada registro de tipificación de robot debe especificar obligatoriamente si la discrepancia detectada gatilla una interrupción bloqueante a nivel de `Itemplan` o a nivel de `Orden de Compra (OC)`. Cualquier inconsistencia en el mapeo impide que el bot encause automáticamente las obras en quiebre.
* **Tipo:** Parametrización de Integración / Control RPA.
* **Mensaje:** `MSG-FIJ-047`.

### `RN-FIJ-048`: Parametrización del Porcentaje de Tolerancia y Umbral de Variación de OC / Mano de Obra
* **Descripción:** El parámetro de porcentaje de tolerancia de Mano de Obra (MO) fija el límite porcentual máximo permitido de incremento en el costo de solicitudes de Orden de Compra (OC) respecto al monto base adjudicado. Cuando la evaluación de una solicitud de OC detecta que el porcentaje de variación excede el umbral configurado (ej. mayor a 5.00%), la transacción se interrumpe y se desvía automáticamente al flujo de quiebre presupuestal para aprobación expresa del área de Finanzas / GETEC.
* **Tipo:** Gobernanza Presupuestal / Control de Variación de OC.
* **Mensaje:** `MSG-FIJ-048`.

### `RN-FIJ-049`: Prerrequisitos de Firma Final Gerente en Solicitud de OC de Certificación (CAPEX / OPEX)
* **Descripción:** La aprobación de la firma digital de Nivel 4 (Gerente) sobre la **Solicitud de Orden de Compra de tipo Certificación (`codigo_solicitud`)** exige estrictamente como condición previa la presencia de la firma aprobada del Nivel 3 (Jefe TDP) y la firma independiente del Nivel 1 (Jefe EECC). Si la regla `RN-FIJ-024` de exención de firma EECC está activa para el subproyecto, la firma del Gerente se habilita únicamente con la aprobación previa del Jefe TDP. Al completarse la firma de la solicitud por el Gerente, el Itemplan asociado conmuta desatendidamente al estado `22` (`PRE-CERTIFICADO` / `PENDIENTE OC`).
* **Tipo:** Seguridad / Compuerta de Firma Jerárquica.
* **Mensaje:** `MSG-FIJ-020C`.

### `RN-FIJ-050`: Protocolo de Rechazo Motivado de Solicitud de OC de Certificación y Devolución
* **Descripción:** Cualquier nivel firmante (Supervisor, EECC, Jefe TDP, Gerente) tiene la facultad de rechazar la **Solicitud de Orden de Compra de tipo Certificación (`codigo_solicitud`)**. El rechazo exige el registro obligatorio de un comentario/motivo de sustento no vacío. La confirmación del rechazo marca la Solicitud de Certificación como cancelada (`idEstadoFirma = 6`, `estado = 3`), revierte el Itemplan asociado al estado `PRE-LIQUIDADO` y notifica al gestor solicitante.
* **Tipo:** Control Transaccional / Devolución de Flujo.

### `RN-FIJ-051`: Unicidad de Relación Partida Paquetizada por Estación, Tipo Preciario y Módulo
* **Descripción:** En la consola de Mantenimiento de Preciarios (`FLUJO-FIJ-MANT-SUBPROYECTOS`), el sistema garantiza la unicidad de las relaciones entre Partidas Paquetizadas (PQT), Tipo de Preciario, Estación Técnica y Módulo de Aplicación. Queda estrictamente prohibido registrar o modificar una combinación duplicada de `PARTIDA PQT` + `ESTACIÓN` + `TIPO PRECIARIO` + `MÓDULO` activa. La inserción exige validar que no exista una tupla idéntica antes de la persistencia transaccional.
* **Tipo:** Gobernanza de Catálogos / Control de Unicidad.
* **Mensaje:** `MSG-ERR-051`.

### `RN-FIJ-052`: Restricción de Borrado de Partidas Paquetizadas por Uso en Obras Activas
* **Descripción:** Se establece la restricción bloqueante de eliminación para las relaciones de partidas paquetizadas x estación. Si una partida paquetizada se encuentra en uso o asignada a al menos un Itemplan en estado `EN OBRA`, `PRE_LIQUIDADO` o con Orden de Compra (OC) activa, la acción de borrado en el catálogo es denegada automáticamente por el sistema, preservando la integridad histórica y contable de las liquidaciones de obra.
* **Tipo:** Integridad Referencial / Bloqueante de Eliminación.
* **Mensaje:** `MSG-ERR-052`.

### `RN-FIJ-053`: Restricción Bloqueante de Pre-Cancelación / Eliminación de PO por Solicitud de Exceso Pendiente
* **Descripción:** Al solicitar la pre-cancelación o eliminación de una Orden de Pedido (PO/PTR) en la consola de Detalle de Obra (`FLUJO-FIJ-DETALLE-OBRA`), el sistema consulta la existencia de solicitudes de exceso de obra (`solicitud_exceso_obra`) asociadas al Itemplan que se encuentren pendientes de validación (`estado_valida IS NULL`). Si existe al menos una solicitud de exceso en estado pendiente, el proceso se interrumpe de forma bloqueante impidiendo la anulación y emitiendo el mensaje de advertencia correspondiente (*"Tiene una solicitud de exceso pendiente, verificar."*).
* **Tipo:** Gobernanza Presupuestal / Control Bloqueante de Anulación.
* **Mensaje:** `MSG-FIJ-053`.

### `RN-FIJ-054`: Matriz de Tratamiento para la Pre-Cancelación y Eliminación de PO según Estado Operativo
* **Descripción:** La acción de pre-cancelar o eliminar una PO dentro de la consola de Detalle de Obra se rige estrictamente por la máquina de estados de la Orden de Pedido (`estado_po`):
  1. **Estado `PO_REGISTRADO` (Estado Initial):**
     - Si la PO es de Mano de Obra (MO) y no pertenece a la Estación de Diseño: Se ejecuta la eliminación lógica del registro (`deletePOMONoDiseno`), se desactiva en el Log de PO (`flg_eliminar = 1`) y se inserta auditoría transaccional en el Log de Planobra.
     - Si la PO es de Materiales o pertenencia a Diseño: Se ejecuta la eliminación de la PO (`deletePO`), desactivación en Log de PO y auditoría en Log de Planobra.
  2. **Estados `PO_PREAPROBADO` o `PO_LIQUIDADO`:**
     - La PO conmuta automáticamente al Estado 8 (`PRE_CANCELADO`), registrando la traza histórica en el Log de PO y la persistencia en la tabla oficial de cancelaciones (`po_cancelar`).
  3. **Estado `PO_APROBADO`:**
     - El sistema exige de manera obligatoria la selección de un motivo de quiebre/pre-cancelación dentro del catálogo parametrizado oficial de motivos (`IDs: 11, 28, 39, 42, 80, 165, 40, 41, 47, 50, 57, 78`). La PO pasa a estado pre-cancelado una vez registrado el motivo de sustento.
* **Tipo:** Control Transaccional / Máquina de Estados PO.
* **Mensaje:** `MSG-FIJ-054`.

### `RN-FIJ-055`: Recálculo y Actualización Automática de Costo Unitario de Materiales por Pre-Cancelación
* **Descripción:** Al confirmar la pre-cancelación o eliminación de una PO de tipo Materiales (`flg_tipo_area = 1`), la transacción re-evalúa en tiempo real el costo total de POs de materiales de la obra (`getCostoTotalPOMAT`) y el costo por exceso (`getCostoMatExceso`). Si el recálculo resulta válido, se actualiza automáticamente el costo unitario de materiales (`costo_unitario_mat`) en el registro maestro del Itemplan antes de confirmar el `commit` transaccional. Si el costo resulta inconsistente (< 0), la transacción se revierte (`rollback`) notificando la anomalía.
* **Tipo:** Integridad Financiera / Recálculo Transaccional.
* **Mensaje:** `MSG-FIJ-055`.

### `RN-FIJ-056`: Automatización y Sincronización de Vales de Reserva (VR) con SAP ERP
* **Descripción:** Al generar una Orden de Pedido de Materiales (PO MAT), el sistema evalúa si el subproyecto requiere emisión de Vale de Reserva (VR) o VR Robot. De estar habilitado, se transmite la solicitud de reserva a SAP ERP asignando el almacén origen configurado y actualizando el estado del vale en la consola Detalle de Obra.
* **Tipo:** Integración ERP / Transacción Asíncrona.
* **Mensaje:** `MSG-FIJ-037`.

### `RN-FIJ-057`: Control de Imputación Presupuestal por Elemento PEP y Fondo Fijo
* **Descripción:** La creación de POs en cada estación requiere la existencia previa y validada de un Elemento PEP (CAPEX/OPEX) activo asignado al proyecto/subproyecto. El sistema verifica la disponibilidad presupuestal en SAP ERP antes de autorizar la emisión de órdenes de trabajo.
* **Tipo:** Control Presupuestal / Validación Financiera.
* **Mensaje:** `MSG-FIJ-038`.

### `RN-FIJ-058`: Validación de Catálogo SAP y Estructura de Materiales por Estación
* **Descripción:** En la carga masiva (CSV) o registro individual de PO Materiales (MAT), el sistema valida en tiempo real que los códigos SAP ingresados pertenezcan al catálogo maestro de materiales vigentes y estén autorizados para la estación técnica seleccionada.
* **Tipo:** Validación de Entrada / Integridad Referencial.
* **Mensaje:** `MSG-FIJ-033`.

### `RN-FIJ-059`: Automatización de Solicitud de VR Robot para POs de Materiales
* **Descripción:** Si el subproyecto cuenta con la bandera de automatización VR Robot activa (`RN-FIJ-026`), el registro exitoso de la PO MAT desencadena la generación desatendida del Vale de Reserva sin requerir intervención manual del almacenero.
* **Tipo:** Automatización Operativa / RPA.
* **Mensaje:** `MSG-FIJ-031`.

### `RN-FIJ-060`: Validación de Preciario y Baremo en PO Mano de Obra (MO)
* **Descripción:** Al registrar o cargar masivamente (CSV) posiciones de Mano de Obra (MO), el sistema broad-checks las partidas con el preciario activo homologado para la contrata y estación, recalculando el costo total y aplicando la validación de rango de tolerancia (`RN-FIJ-048`).
* **Tipo:** Control Financiero / Preciario.
* **Mensaje:** `MSG-FIJ-060`.

### `RN-FIJ-061`: Cotización y Aprobación de PO Mano de Obra por Tipo de Red
* **Descripción:** En subproyectos que requieren cotización de mano de obra (ej. O&M, Daños, Proyectos Especiales), la PO MO debe incluir el sustento en PDF y contar con la aprobación del Gestor de Integratel previo al despacho de la orden de trabajo.
* **Tipo:** Control de Calidad / Aprobación Manual.
* **Mensaje:** `MSG-FIJ-061`.

### `RN-FIJ-062`: Gobernanza de Itemplan Madre CV Integral en Condominios y Predios Múltiples
* **Descripción:** En condominios y proyectos inmobiliarios masivos de Crecimiento Vertical, se habilita la creación de un Itemplan Madre CV Integral que consolida las cotizaciones, licencias y montantes de múltiples torres o bloques, permitiendo la asignación de una única contrata responsable y el seguimiento unificado en la consola de control.
* **Tipo:** Gobernanza Operativa / Proyectos Complejos.
* **Mensaje:** `MSG-FIJ-062`.

### `RN-FIJ-063`: Filtrado Mandatorio por Sistema en Bandeja Multidominio (Fija / +Despliegue)
* **Descripción:** Para visualizar registros en la pestaña "PLANOBRA FIJA / +DESPLIEGUE" de los módulos de Firma Digital (Capex y Opex), la tabla permanece inicialmente vacía y exige obligatoriamente la aplicación de filtros a través del modal flotante. El campo `Sistema` ("Plan Obra" o "+ Despliegue") es estrictamente obligatorio. Sin la selección de procedencia del sistema, el sistema bloquea la consulta e impide la carga de información en la grilla.
* **Tipo:** Control Operativo / Bloqueante de Consulta.
* **Mensaje:** `MSG-FIJ-002` ("Debe seleccionar el sistema").

### `RN-FIJ-064`: Carga Automática sin Filtros para Itemplan Madre en Firma Digital
* **Descripción:** En la pestaña "ITEMPLAN MADRE" de Firma Digital, la grilla no requiere la aplicación de filtros ni la selección del sistema de procedencia. Al acceder a la pestaña, el sistema consulta y carga automáticamente las solicitudes pendientes de firma asociadas al usuario conectado según su rol RBAC (Supervisor, Jefe de Obra, Jefe EECC, Gerente). Esto obedece a que las obras de tipo Itemplan Madre pertenecen exclusivamente al dominio de Red Fija (Plan Obra 2.0), eliminando la ambigüedad con +Despliegue.
* **Tipo:** Optimización Operativa / Carga Desatendida por Rol.
* **Mensaje:** `MSG-FIJ-064`.

### `RN-FIJ-065`: Confirmación Emergente Mandatoria para Aprobación y Rechazo de Firmas
* **Descripción:** Toda acción de validación (Check) o rechazo (X) de una solicitud de firma digital ejecutada sobre un Itemplan exige una confirmación emergente previa por parte del usuario. La transacción de actualización de estado de firma y registro inmutable en auditoría (`log_valida_firma` / `log_bandeja_quiebre`) solo se efectúa y persiste en base de datos una vez que el usuario presione explícitamente "Aceptar" en la ventana modal de confirmación.
* **Tipo:** Integridad Transaccional / Poka-Yoke Operativo.
* **Mensaje:** `MSG-FIJ-065`.

### `RN-FIJ-066`: Gobierno y Visibilidad de Motivos de Quiebre No Robot según Estado (Activo / Inactivo)
* **Descripción:** Los motivos de quiebre operacional (No Robot) registrados en estado `INACTIVO` quedan automáticamente excluidos de las listas desplegables en las bandejas de Órdenes de Compra (Fija 2.0 y Móvil 2.1). Esta restricción impide que los gestores asignen causales inhabilitadas a nuevas solicitudes de Itemplan al enviarlas a la bandeja de quiebres, manteniendo visible únicamente el catálogo activo.
* **Tipo:** Regla de Negocio / Control de Visibilidad y Catálogo.
* **Mensaje:** `MSG-FIJ-066`.

### `RN-FIJ-067`: Habilitación de Liberación Masiva en Quiebres No Robot
* **Descripción:** Define si una causal de quiebre operacional cuenta con la bandera de liberación masiva activa (`flg_liberacion_masiva = 1`). Al encontrarse habilitada, permite que las solicitudes de Itemplan retenidas bajo dicho motivo puedan ser procesadas y destrabadas en lote a través del archivo exportable de liberación masiva desde la bandeja de quiebres.
* **Tipo:** Parámetro Operacional / Procesamiento por Lote.
* **Mensaje:** `MSG-FIJ-067`.

### `RN-FIJ-068`: Co-Responsabilidad en Quiebres No Robot (GETEC y DESPLIEGUE)
* **Descripción:** En la parametrización del motivo de quiebre No Robot, la responsabilidad de destrabe se asigna mediante casillas de verificación independientes para `GETEC` y `DESPLIEGUE`, permitiendo la asignación individual o simultánea (co-responsabilidad). Esta configuración determina la visibilidad y derivación del caso hacia las bandejas operativas correspondientes.
* **Tipo:** Gobernanza de Responsabilidad / Enrutamiento de Quiebres.
* **Mensaje:** `MSG-FIJ-068`.

### `RN-FIJ-069`: Homologación Determinista de Mensajes RPA SAP a Motivos Traducidos Robot
* **Descripción:** Todo código o texto de error retornado por los procesos de automatización RPA en SAP ERP durante la atención de solicitudes de OC debe asociarse de forma unívoca a una tipificación traducida estandarizada (con prefijo `"ROBOT - ..."`). El sistema utiliza este catálogo para traducir la nomenclatura técnica de SAP y presentar una descripción inteligible en las bandejas de seguimiento de obras.
* **Tipo:** Homologación de Datos / Integración RPA.
* **Mensaje:** `MSG-FIJ-069`.

### `RN-FIJ-070`: Excepción Operativa para Tipificación 'Transacción Exitosa' (¿Es un quiebre? = No)
* **Descripción:** En la parametrización de la relación entre Nomenclatura Robot y Motivo, el indicador `¿Es un quiebre?` debe establecerse obligatoriamente en `No` de manera exclusiva para la respuesta de confirmación `"Transacción exitosa"`. Esto indica que la solicitud fue atendida y cerrada favorablemente en SAP sin representar una paralización de obra. Cualquier otra respuesta o error de SAP debe registrarse con `¿Es un quiebre? = Sí`.
* **Tipo:** Regla de Negocio / Parámetro de Clasificación RPA.
* **Mensaje:** `MSG-FIJ-070`.

### `RN-FIJ-071`: Inyección Automática y Bloqueo de Selección Manual para Motivos Robot
* **Descripción:** Los motivos de quiebre clasificados bajo la categoría Robot (`"ROBOT - ..."`) son inyectados y asignados exclusivamente por los robots de automatización RPA al detectar inconsistencias o fallas en SAP ERP. El sistema prohíbe y bloquea la selección manual de estos motivos por parte de los usuarios en los menús desplegables de las bandejas de Órdenes de Compra.
* **Tipo:** Control Bloqueante / Gobernanza de Catálogo.
* **Mensaje:** `MSG-FIJ-071`.

### `RN-FIJ-072`: Exclusividad de Procesos RPA y Quiebres Robot en Red Fija (Plan Obra 2.0)
* **Descripción:** La integración y traducción de quiebres vía robots de automatización RPA en SAP ERP aplica exclusivamente para el ecosistema de Red Fija (Plan Obra 2.0). El entorno +Despliegue (Móvil 2.1) no utiliza procesos de RPA para la atención de Órdenes de Compra, prescindiendo de catálogo de quiebres robotizados y de segmentación por pestañas de dominio en este submódulo.
* **Tipo:** Regla de Negocio / Arquitectura de Integración.
* **Mensaje:** `MSG-FIJ-072`.

### `RN-FIJ-073`: Obligatoriedad de Criterio de Filtrado en Consulta sobre Bandeja de Atención de Solicitudes VR
* **Descripción:** Para ejecutar la consulta sobre la bandeja de atención de solicitudes VR (`getBandejaAtencionSolicitud`), es mandatorio que el usuario aplique al menos un (1) filtro de búsqueda (`Jefatura`, `EECC`, `Fase`, `Tipo de Solicitud`, `Estado de Atención` o `ItemPlan`). Si se presiona el botón CONSULTAR sin filtros aplicados, el sistema no trae datos (retorna grilla vacía / `No data available in table`). Esta medida es mandatoria debido a la alta volumetría de la tabla `solicitud_vale_reserva` y la complejidad de sus consultas relacionales (uniones con tablas de partidas, materiales y obras), salvaguardando el motor de base de datos de sobrecargas y bloqueando escaneos masivos no indexados.
* **Tipo:** Regla Bloqueante / Optimización de Rendimiento y Queries.
* **Mensaje:** `MSG-FIJ-623` / Comportamiento preventivo de grilla vacía.

### `RN-FIJ-074`: No Concurrencia de Solicitudes VR Pendientes en Bandeja Solicitud Vale Reserva
* **Descripción:** Al colocar el `ItemPlan` o seleccionar una PTR/PO en el módulo de Solicitud VR (`getSolicitudVR`), el sistema evalúa si la obra o PTR registra una solicitud previa de Vale de Reserva en estado pendiente de validación en la `Bandeja Solicitud Vale Reserva`. De existir una solicitud en curso, se bloquea la carga de la grilla de materiales y se despliega la alerta modal bloqueante `MSG-FIJ-641` ("TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN \"BANDEJA SOLICITUD VALE RESERVA\"."). Ninguna orden puede tramitar solicitudes concurrentes sin que la previa haya sido resuelta por Integratel (TDP) o Logística.
* **Tipo:** Regla Bloqueante / Prevención de Concurrencia e Integridad Operativa.
* **Mensaje:** `MSG-FIJ-641`.

### `RN-FIJ-075`: Resolución Determinística de Centro PR02 y Almacén Logístico por Cruce EECC y Jefatura
* **Descripción:** En la cabecera operativa del formulario de Solicitud de Vale de Reserva (`getSolicitudVR`), el Centro logístico se fija determinísticamente en `PR02` (Planta Fija), y el código de Almacén se autocompleta de manera bloqueada (`readonly`) derivándose automáticamente del cruce entre la Empresa Colaboradora (`EECC`) y la `Jefatura` territorial asignada al ItemPlan conforme al Catálogo Maestro de Almacenes, impidiendo la digitación o alteración manual por parte de la contrata.
* **Tipo:** Regla de Dominio / Asignación Determinística de Almacén.
* **Mensaje:** `MSG-FIJ-037`.

### `RN-FIJ-076`: Bloqueo Transaccional por Solicitud de Exceso Pendiente en Solicitud VR
* **Descripción:** Al presionar el botón "Aceptar" al pie de la grilla en el formulario de Solicitud de Vale de Reserva (`getSolicitudVR`), el sistema valida si la orden de trabajo (PTR/PO) o Itemplan cuenta previamente con una Solicitud de Exceso de Obra en estado pendiente de aprobación por el Gestor TDP. De existir dicha solicitud en curso, se bloquea la persistencia de cambios y se despliega la ventana modal informativa bloqueante `MSG-FIJ-647` (Texto Oficial TO BE: *"No se pueden aplicar los cambios debido a que cuenta con una solicitud de exceso pendiente de aprobación."*, saneando la errata gramatical heredada del legacy *"debido ah"*).
* **Tipo:** Regla Bloqueante / Integridad Presupuestal.
* **Mensaje:** `MSG-FIJ-647`.

### `RN-FIJ-077`: Generación de Solicitud de Exceso de Obra con Sustento Excel de 40 MB y Justificación Técnica
* **Descripción:** Si las variaciones configuradas en la grilla de materiales hacen que el nuevo monto total de la orden supere el monto cotizado inicial aprobado, el sistema bloquea el registro directo y habilita la emisión obligatoria de una Solicitud de Ampliación de Costo de Obra (Exceso). El modal presenta el desglose financiero exacto (monto excedido, cotizado, consumido y nuevo total) y exige adjuntar obligatoriamente el archivo de sustento en formato Excel (`.xlsx`/`.xls` hasta 40 MB persistido en S3) y la justificación técnica en el campo de comentario antes de permitir la confirmación.
* **Tipo:** Control Presupuestal / Flujo Excepcional de Ampliación.
* **Mensaje:** `MSG-FIJ-648`.

### `RN-FIJ-078`: Obligatoriedad de Criterio de Filtrado en Bandeja Solicitud VR (getBandejaSolicitudVr)
* **Descripción:** Para ejecutar la consulta sobre la bandeja de solicitudes VR (`getBandejaSolicitudVr`), es mandatorio que el usuario aplique al menos un (1) filtro de búsqueda (`Jefatura`, `EECC`, `Fase`, `Tipo de Solicitud`, `Estado de Atención` o `ItemPlan`). Si se presiona el botón CONSULTAR sin filtros seleccionados ni digitados, el sistema no ejecuta la consulta masiva y no retorna datos (la tabla permanece vacía con el indicador `No data available in table`). Esta medida es mandatoria debido a la alta volumetría histórica de la tabla de solicitudes y la pesadez computacional de los cálculos de tiempos de atención y estados RPA, evitando sobrecargas en la base de datos y bloqueando escaneos completos no indexados.
* **Tipo:** Regla Bloqueante / Optimización de Rendimiento y Queries.
* **Mensaje:** Comportamiento preventivo de grilla vacía (`No data available in table`) / `MSG-FIJ-VR-002`.

### `RN-FIJ-079`: Restricción Exclusiva de Visibilidad y Ejecución para Edición de VR ROBOT (btnEditarVrRobot)
* **Descripción:** En la columna `ACCIÓN` de la grilla principal de la Bandeja Solicitud VR (`getBandejaSolicitudVr`), la visualización y operación del botón inferior `btnEditarVrRobot` (herramienta para editar el Vale de Reserva del robot RPA) está estrictamente restringida en el sistema legacy (AS-IS) a dos (2) usuarios específicos autorizados en base de datos (`JROMERO` y `AROMANI`), independientemente del perfil general asignado. Para el resto de gestores con acceso a la bandeja, únicamente se renderiza el botón superior `btnGestionarMateriales`. Para la arquitectura destino Cloud (TO-BE), se documenta este hallazgo como restricción de negocio AS-IS y se recomienda sustituir la lista blanca nominal por un scope/permiso RBAC formal (`fija:vr:robot:update` o perfil de soporte técnico avanzado), quedando sujeta la decisión a la definición oficial del equipo de producto/negocio de Integratel.
* **Tipo:** Seguridad y Autorización / Segregación de Privilegios Especiales.
* **Mensaje:** Restricción condicional de renderizado UI (`*hasPermission` / Directiva de autorización).

### `RN-FIJ-080`: Depuración de Columnas Redundantes TIPO y ESTADO en Bandeja Cancelación PO (cancelPO)
* **Descripción:** En la grilla principal y reportes exportables de la Bandeja de Cancelación PO (`cancelPO`), las columnas `TIPO` (siempre fija en `MAT`) y `ESTADO` (siempre fija en `Pre-cancelado`) presentes en el sistema legacy (AS-IS) quedan expresamente eliminadas en el diseño objetivo (TO-BE), reduciendo la grilla de 15 a 13 columnas operativas. Dado que el 100% de las órdenes que ingresan a este módulo pertenecen al recurso materiales y se encuentran en estado pre-cancelado por condición de encolamiento, la visualización de ambas columnas resulta redundante, sobrecarga la interfaz y no aporta valor operativo.
* **Tipo:** Optimización UI / Racionalización de Datos TO-BE.
* **Mensaje:** Grilla limpia y optimizada sin columnas invariantes redundantes.

### `RN-FIJ-081`: Encolamiento Exclusivo de PO de Materiales en Pre-cancelado para Aprobación TDP (cancelPO)
* **Descripción:** A diferencia de las órdenes de Mano de Obra (MO) que pueden anularse directamente según su regla de flujo, toda solicitud de anulación de una PO de materiales emitida desde el Detalle del ItemPlan transiciona automáticamente al estado operativo intermedio `Pre-cancelado` y se encola en la Bandeja de Cancelación PO (`cancelPO`), exigiendo obligatoriamente motivo formal y observación técnica para su auditoría y aprobación definitiva por parte de un Gestor de Integratel (TDP).
* **Tipo:** Regla de Negocio / Máquina de Estados y Gobernanza de Cancelación.
* **Mensaje:** `MSG-FIJ-608`.












### `RN-FIJ-009`: Herencia de Clonación
* **Descripción:** Si `CLON = SI`, el sistema debe mostrar obligatoriamente la referencia al `IP CLON` correspondiente para mantener la trazabilidad de la obra clonada.
* **Tipo:** Validación documental / Trazabilidad.
* **Mensaje:** `MSG-FIJ-009` ("Referencia de IP Clon validada exitosamente.").


### `RN-FIJ-004`: Motor de Banderas de Automatización
* **Descripción:** Gobernanza de banderas e indicadores de automatización para la integración con bots RPA (`flg_robot`), plataformas SIOM (`flg_siom`), SIROPE (`flg_sirope`) y Paquetizado PQT (`flg_paquetizado`).
* **Tipo:** Validación de Integración y Banderas Transaccionales.
* **Mensaje:** `MSG-FIJ-004` ("Banderas de automatización validadas.").

### `RN-FIJ-007`: Control de Integridad y Validación de Datos de Entrada
* **Descripción:** Valida la completitud, formato y unicidad de los parámetros obligatorios requeridos antes de autorizar la persistencia de transacciones en la plataforma Fija / HubLean.
* **Tipo:** Bloqueante Funcional y Control de Calidad de Datos.
* **Mensaje:** `MSG-FIJ-007` ("Verificación de integridad de datos procesada.").


### `RN-FIJ-OP-01`: Consistencia Territorial de Contrata en Ruta Estándar de Obras Públicas
* **Descripción:** En la ruta estándar `/getRegItemOp`, al procesar un nuevo Itemplan Hijo de Obra Pública, la Empresa Colaboradora (EECC) resuelta geoespacialmente por coordenadas debe ser estrictamente idéntica a la EECC titular del ItemPlan Madre asociado (`eecc_hijo == eecc_madre`). Si se detecta discrepancia territorial, el sistema bloquea preventivamente el registro desplegando la alerta `MSG-FIJ-702` ("La EECC no coincide con la del Itemplan Madre").
* **Tipo:** Control Bloqueante de Consistencia Territorial.
* **Mensaje:** `MSG-FIJ-702`.


### `RN-FIJ-OP-02`: Excepción de Asignación Libre de Contrata en Ruta Sin Restricción de Zona
* **Descripción:** En la ruta operativa sin restricción territorial `/getRegItemOp?zona=true` (habilitada bajo permiso específico `423`), la validación bloqueante de concordancia territorial de contrata queda desactivada. El sistema renderiza un selector interactivo libre (`cboEmpresaColaboradora`), facultando al gestor autorizado a seleccionar manualmente cualquier EECC activa del catálogo corporativo.
* **Tipo:** Regla de Excepción Operativa / Flexibilidad Territorial.
* **Mensaje:** `MSG-FIJ-037`.


### `RN-FIJ-OP-03`: Validación Bloqueante de Cronograma No Retroactivo
* **Descripción:** La `FECHA DE INICIO` programada para el nuevo Itemplan Hijo debe ser estrictamente mayor o igual que la fecha actual del sistema (`fechaInicio >= fechaActual`). Si el usuario ingresa una fecha pretérita o anterior al día en curso, el sistema interrumpe el procesamiento transaccional emitiendo el mensaje bloqueante `MSG-FIJ-701` ("Verificar la fecha ingresada, no puede ser anterior a la actual").
* **Tipo:** Control Bloqueante de Calidad de Datos / Cronograma.
* **Mensaje:** `MSG-FIJ-701`.


### `RN-FIJ-OP-04`: Estructura Canónica, Estado Inicial y Pase Automático a DISEÑO
* **Descripción:** Al persistir un nuevo Itemplan Hijo de Obra Pública, el sistema autogenera un código unívoco de 10 dígitos precedido por la fase anual activa (`[FASE]-[10 DÍGITOS]`). La persistencia transaccional se ejecuta en dos etapas inmediatas: nace formalmente en estado `PRE-REGISTRO` y transiciona de manera automática y desatendida al estado `DISEÑO`, desplegando la confirmación modal con check verde y conteo exitoso `MSG-FIJ-703`.
* **Tipo:** Ciclo de Vida de Estados / Automatización Transaccional.
* **Mensaje:** `MSG-FIJ-703`.


### `RN-FIJ-OP-05`: Filtrado Exclusivo de ItemPlan Madre Elegibles en Selector de Registro
* **Descripción:** En el formulario de alta de Obras Públicas, el selector reactivo de expedientes macro (`cboItemplanMadre`) lista única y exclusivamente los ItemPlan Madre que cumplan simultáneamente con tres condiciones bloqueantes: (1) Pertenecer al mismo subproyecto seleccionado (`subproyecto_id == subproyecto_seleccionado`), (2) Encontrarse en estado operativo activo (`estado != 'CANCELADO'`), y (3) No registrar certificación final (`estado != 'CERTIFICADO'`).
* **Tipo:** Filtro de Integridad de Catálogo y Dependencia Jerárquica.
* **Mensaje:** `MSG-FIJ-007`.

