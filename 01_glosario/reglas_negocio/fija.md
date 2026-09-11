# Reglas de Negocio: Dominio Fija (RN-FIJ)

> **Prefijo Oficial de Reglas:** `RN-FIJ-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-FIJ-XXX`  
> **Flujos Oficiales de Referencia:** `02_contexto/flujos/fija/`  
> **Fuente Oficial:** Manuales Operativos de Procesos de Gestión de Obras Fija v1.0 (Plan Obra 2.0)

---

## 1. Reglas Generales y Filtros Transaccionales

### `RN-FIJ-001`: Validación de Ítem Plan y Estado Operativo
* **Descripción:** El `Itemplan` debe existir en el sistema y encontrarse en el estado requerido para la acción (ej: `CREADO`, `COTIZADO`, `EN OBRA`, `PRE-LIQUIDADO`).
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

---

## 2. Reglas Específicas por Subproceso Fija

### `RN-FIJ-010`: Hitos Secuenciales Obligatorios de Planta Externa (PEXT)
* **Descripción:** Para las obras de Planta Externa (`FLUJO-FIJ-PEXT`), una vez aprobada la OC (`EN OBRA`), el flujo exige estrictamente el cumplimiento secuencial de tres hitos previos a la ejecución en campo:
  $$\text{1. Aprobación de Diseño} \longrightarrow \text{2. Aprobación de Licencias Municipales/MTC} \longrightarrow \text{3. Atención de Vale de Reserva (VR)}$$
  Ninguna cuadrilla puede iniciar obra civil ni liquidar partidas sin la aprobación de estos 3 hitos en HubLean.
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

### `RN-FIJ-014`: Excepción Operativa en Emergencias (VR Inmediato sin OC)
* **Descripción:** Ante cortes masivos o eventos de fuerza mayor (`FLUJO-FIJ-EMERGENCIAS`), el sistema habilita de forma inmediata el retiro de materiales con Vale de Reserva (VR) y el inicio de obra física (`EN OBRA`) sin requerir Orden de Compra previa. La creación y atención de la OC se ejecuta como regularización presupuestaria ex-post en fase de terminación.
* **Tipo:** Excepción Operativa / Urgencia.
* **Mensaje:** `MSG-FIJ-014`.

### `RN-FIJ-015`: Asignación Mandatoria de PEP/Combinatoria y Grafo en Mayorista
* **Descripción:** En el flujo de Mayorista (`FLUJO-FIJ-MAYORISTA`), al momento de validar la cotización económica, el gestor de Integratel debe imputar obligatoriamente la estructura contable de SAP: código `PEP / Combinatoria` y código de `Grafo`. Sin estos datos, no se genera la solicitud de Creación de OC.
* **Tipo:** Validación Contable / Auditoría.
* **Mensaje:** `MSG-FIJ-015`.

### `RN-FIJ-016`: Parámetros de Diseño y Carga Masiva en Cableado de Edificios
* **Descripción:** En Cableado de Edificios (`FLUJO-FIJ-EDIFICIOS`), el alta se realiza mediante carga masiva de Código de Viabilidad (CV) y PO de diseño Media/Baja con imputación obligatoria de las partidas estándar `10001-3 / DC` (diseño y montantes verticales de fibra).
* **Tipo:** Parámetros de Diseño / Masivo.
* **Mensaje:** `MSG-FIJ-016`.

### `RN-FIJ-017`: Consolidación Jerárquica y Herencia de OC en Itemplan Grupal
* **Descripción:** En el flujo de OC Grupal (`FLUJO-FIJ-OC-GRUPAL`):
  1. La cotización de la OC Grupal (Madre) equivale exactamente a la sumatoria de las cotizaciones de los Itemplans Individuales (Hijos).
  2. Al atenderse la OC Grupal en SAP, la Cesta y el número de OC se heredan automáticamente a todas las obras hijas asociadas.
  3. La Madre no puede pasar a certificación grupal hasta que el 100% de las obras hijas estén en estado `TERMINADO` (liquidadas y aprobadas individualmente).
* **Tipo:** Jerarquía de Datos / Consolidación.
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

### `RN-FIJ-020`: Circuito Universal Jerárquico de Firmas Digitales
* **Descripción:** La suscripción del Acta de Certificación en todos los subprocesos de Fija exige el cumplimiento inmutable del orden secuencial de cuatro niveles de aprobación:
  $$\text{Nivel 1: Jefe EECC} \longrightarrow \text{Nivel 2: Supervisor Integratel} \longrightarrow \text{Nivel 3: Jefe TDP} \longrightarrow \text{Nivel 4: Gerente TDP}$$
  El sistema bloquea la firma de cualquier nivel superior si el nivel precedente no ha firmado electrónicamente.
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




