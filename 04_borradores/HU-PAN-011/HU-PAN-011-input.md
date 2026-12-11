---
id: HU-PAN-011
title: Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-017
  - RN-GLO-002
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra)  
> **Fecha de Traspaso:** 2026-11-12  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-011`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-002`: Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas).*
- **Título de la Historia:** Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo  
  *(✅ Título formalizado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión de Obra / Detalle Consulta Individual  
  *(✅ Módulo indicado en la consola operativa de gestión de obras).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea / Supervisor Técnico**: Para acceder a una vista panorámica integral e individual de un Itemplan Hijo específico, consultando sus datos maestros de planificación (identificador de obra, fechas de registro y cambio de estado, subproyecto, estado actual, factor planificado de accesos/departamentos, fase, fecha de inicio y fecha prevista de ejecución), supervisando de forma inmediata la descripción de la última situación operativa reportada en campo (así como posibles observaciones de validación o comentarios de quiebre/rechazo) y visualizando la geolocalización espacial exacta del inmueble intervenido sobre un mapa interactivo para corroborar el emplazamiento físico de la obra.  
  - Como **Ingeniero de Campo / Supervisor de Planta Externa**: Para verificar las coordenadas geográficas (Latitud y Longitud) asignadas al predio, validar visualmente el entorno urbano del proyecto a través del visor cartográfico interactivo y cotejar la coherencia entre la ubicación real de la intervención y los datos técnicos reportados por la contrata.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para revisar la ficha técnica consolidada de las obras adjudicadas a su empresa, verificando los plazos de ejecución vigentes, las observaciones registradas por la supervisión de Pangea y la ubicación georreferenciada asignada.  
  - Como **Auditor Técnico / Control de Calidad**: Para fiscalizar los datos de origen de la obra, la coherencia de fechas cronológicas entre el registro inicial y el último estado operativo, la persistencia de alertas de quiebre y el posicionamiento cartográfico sin riesgo de alteraciones accidentales en los datos históricos.  
  *(✅ Roles validados en la Matriz RACI y RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Disponer de una pantalla dedicada y optimizada de Detalle Consulta Individual que, al ser invocada desde la fila de un Itemplan Hijo en la bandeja principal mediante la acción "Ingresar", presente de forma estructurada y en modalidad estrictamente de solo lectura la Ficha Técnica con los datos maestros del plan, una tarjeta destacada con la descripción de la última situación registrada en la bitácora de campo (junto a observaciones de validación y comentarios de quiebre si existieran), un panel de ubicación con métricas de coordenadas y proveedor acompañado de un visor cartográfico interactivo posicionado automáticamente con marcador en las coordenadas geográficas de la obra con nivel de zoom urbano, manejando un estado vacío informativo si la obra no registra coordenadas válidas, y sirviendo a su vez como contenedor anfitrión para la navegación contextual entre las pestañas del ciclo de vida de la obra; garantizando un entorno 100% idempotente, libre de efectos secundarios de escritura en base de datos y sin controles de edición, mutación o recálculo de costos.  
  *(✅ Elicitado a partir de la funcionalidad legacy y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Centralizar la supervisión técnica, temporal y geográfica de cada obra en una única interfaz ejecutiva de alta fidelidad, erradicando discrepancias de ubicación en campo, agilizando la toma de decisiones técnicas, garantizando la inmutabilidad de la información histórica y eliminando las anomalías del sistema anterior donde la simple consulta de un registro provocaba transiciones de estado descontroladas en la base de datos.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En las operaciones de despliegue de redes FTTH y cableado de edificios de PangeaCo, cada Itemplan Hijo representa una unidad de ejecución física e individual que atraviesa un ciclo de vida con múltiples hitos (diseño, gestión de licencias municipales, ejecución en obra, pre-liquidación, liquidación técnica y certificación final). Los supervisores de obra, ingenieros de planta externa y auditores requieren consultar frecuentemente el expediente individual de una obra para analizar de forma exhaustiva sus especificaciones de ingeniería, sus tiempos programados frente a las fechas reales, las incidencias o situaciones críticas reportadas en campo y su emplazamiento geográfico real en el mapa urbano. En el sistema actual, esta vista integraba de manera acoplada la ficha técnica, un mapa interactivo y un conjunto de pestañas operativas que incluían formularios de mutación, zonas de subida de archivos pesados y modales de edición de órdenes de pedido. Además, un hallazgo crítico detectado en el sistema legacy demostró que la simple apertura de esta pantalla ejecutaba una actualización silenciosa que pasaba automáticamente las obras a estado `TERMINADO` si cumplían ciertas condiciones de planta externa. Para el nuevo sistema, la funcionalidad se rediseña como una vista integral y desacoplada de solo lectura, garantizando absoluta idempotencia, preservando la trazabilidad de la última situación de bitácora y proyectando el mapa interactivo sobre las coordenadas registradas de la obra sin ejecutar mutaciones de datos ni geolocalizar erróneamente sobre el dispositivo del usuario.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra posicionado en la Bandeja Principal de Consulta Server-Side de Itemplans Hijos (`HU-PAN-007`), habiendo realizado una búsqueda específica o aplicado filtros por proyecto, subproyecto o estado. En la columna de acciones ("ACCIÓN") de la fila correspondiente a la obra deseada, pulsa el botón con ícono de portapapeles ("Ingresar"), abriéndose la vista detallada de la obra en una pestaña contextual o mediante navegación directa.
- **Paso posterior en la operación (✅ Entregado):**  
  Desde la pantalla de detalle, el usuario revisa los datos maestros, inspecciona la última situación técnica reportada y explora el mapa georreferenciado con controles de paneo y zoom. Si requiere auditar el desglose de licencias municipales, consultar el historial completo de situaciones de campo, revisar el estado de liquidación o auditar las partidas de cierre, interactúa con la sección inferior de pestañas del ciclo de vida (`HU-PAN-012`). Para regresar a la búsqueda general de obras, hace clic en el enlace "Consulta Obra" de la miga de pan superior.
- **Premisa de Estado Operativo:**  
  La consulta de la ficha técnica individual y el mapa interactivo está permitida para todas las obras hijas existentes en el repositorio histórico, independientemente de su estado actual (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN OBRA`, `LIQUIDADO`, `TERMINADO` o `CERTIFICADO`). Si la obra no registra coordenadas geográficas de latitud y longitud o estas se encuentran fuera del rango territorial admisible, la ficha técnica se despliega en su totalidad y el contenedor del mapa muestra un estado vacío informativo con el mensaje oficial `MSG-PAN-015`. La visualización está estrictamente restringida por la segregación multitenant (`RN-GLO-002`): un usuario de Empresa Colaboradora solo puede consultar el detalle de obras asignadas a su contrata; los perfiles de supervisión central, jefatura y auditoría cuentan con cobertura nacional. La operación es 100% de solo lectura (`RN-PAN-005`), garantizando cero alteraciones de estado y cero escrituras en la base de datos.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Disparador: Botón "Ingresar"** | Botón de acción con ícono de portapapeles | **Sí** | Ubicado en la columna Acción de la bandeja principal de consulta de obras hijas (`HU-PAN-007`). Al pulsarlo, captura el identificador de la obra y abre la pantalla de Detalle Consulta Individual. | ✅ Dato entregado. |
| **Miga de Pan (Breadcrumb)** | Navegación jerárquica con enlaces | **Sí** | Presenta la ruta jerárquica: `Bienvenido > Consulta Obra > Detalle Consulta`. El ítem "Consulta Obra" es interactivo y permite retornar a la bandeja principal. | ✅ Dato entregado. |
| **Encabezado: Título de Pantalla** | Título principal de página | **Sí** | Despliega en la cabecera superior el texto en mayúsculas "DETALLE CONSULTA" con el subtítulo aclaratorio "Info. Detalle". | ✅ Dato entregado. |
| **Panel Info. Obra: Cabecera con Código Itemplan** | Encabezado de panel / Texto destacado | **Sí** | Muestra en la barra superior del panel izquierdo el código de la obra hija consultada: `itemplan: {código}` (ej. "25-5592500052"). | ✅ Dato entregado. |
| **Panel Info. Obra: "Fecha Registro"** | Métrica temporal / Texto de fecha y hora | **Sí** | Expone la estampa cronológica en la que se dio de alta originalmente la obra en el sistema (`YYYY-MM-DD HH:mm:ss`). | ✅ Dato entregado. |
| **Panel Info. Obra: "Fecha Último Estado"** | Métrica temporal / Texto de fecha y hora | **Sí** | Expone la fecha y hora de la transición operativa más reciente registrada para la obra (`YYYY-MM-DD HH:mm:ss`). | ✅ Dato entregado. |
| **Panel Info. Obra: Campo "NOMBRE PLAN"** | Texto descriptivo de solo lectura | **Sí** | Muestra la denominación técnica o comercial asignada al despliegue (ej. "CABLEADO EDIFICIO SAN ISIDRO SUR"). Si no dispone de nombre, muestra un guion descriptivo ('-'). | ✅ Dato entregado. |
| **Panel Info. Obra: Campo "SUBPROYECTO"** | Texto descriptivo de solo lectura | **Sí** | Muestra el subproyecto específico al que pertenece la obra (ej. "FTTH EDIFICIOS"). | ✅ Dato entregado. |
| **Panel Info. Obra: Campo "ESTADO PLAN"** | Badge / Etiqueta de estado | **Sí** | Muestra el estado operativo actual de la obra con su distintivo de color característico (ej. "EN OBRA", "LIQUIDADO", "TERMINADO", "CERTIFICADO"). | ✅ Dato entregado. |
| **Panel Info. Obra: Campo "CANTIDAD"** | Texto numérico entero | **Sí** | Muestra el factor planificado asignado a la obra (ej. cantidad de departamentos o accesos proyectados: "48"). | ✅ Dato entregado. |
| **Panel Info. Obra: Campo "FASE"** | Texto descriptivo / Año de proyecto | **Sí** | Muestra el año o fase del plan de despliegue asignado a la obra (ej. "2024"). | ✅ Dato entregado. |
| **Panel Info. Obra: Campo "FECHA INICIO"** | Texto de fecha | **Sí** | Muestra la fecha de inicio programada o efectiva de los trabajos en formato fecha (`YYYY-MM-DD`). | ✅ Dato entregado. |
| **Panel Info. Obra: Campo "FECHA PREV. EJECUCIÓN"** | Texto de fecha | **Sí** | Muestra la fecha comprometida o prevista para la culminación de la obra en formato fecha (`YYYY-MM-DD`). | ✅ Dato entregado. |
| **Tarjeta: "Descripción última bitácora"** | Tarjeta de estado / Texto libre destacado | **Sí** | Ubicada debajo del panel de Info. Obra. Muestra en tipografía destacada la descripción de la situación técnica más reciente reportada en la bitácora de campo (ej. "TERMINADO CON POTENCIA"). Si la obra no registra situaciones, muestra "Sin situaciones registradas". | ✅ Dato entregado. |
| **Tarjeta: "Observación" (Validación Técnica)** | Tarjeta informativa / Texto libre | No | Expone las observaciones técnicas registradas durante la revisión o supervisión de la obra. Si no existen observaciones registradas, el bloque se oculta o expone un guion ('-'). | ✅ Dato entregado. |
| **Panel Ubicación: Cabecera "Ubicación de la Obra"** | Encabezado de panel | **Sí** | Muestra el título "Ubicación de la Obra" con el subtítulo contextual "Coordenadas en el mapa". | ✅ Dato entregado. |
| **Panel Ubicación: Métrica "Latitud"** | Métrica geográfica / Valor numérico decimal | **Sí** | Muestra la coordenada geográfica de latitud con formato decimal con signo (ej. "-12.096845"). Si no está registrada, expone un guion ('-'). | ✅ Dato entregado. |
| **Panel Ubicación: Métrica "Longitud"** | Métrica geográfica / Valor numérico decimal | **Sí** | Muestra la coordenada geográfica de longitud con formato decimal con signo (ej. "-77.034512"). Si no está registrada, expone un guion ('-'). | ✅ Dato entregado. |
| **Panel Ubicación: Métrica "Proveedor"** | Métrica informativa / Razón social | **Sí** | Muestra el nombre comercial o razón social de la Empresa Colaboradora (`EECC`) asignada a la ejecución de la obra (ej. "COBRA PERU S.A."). | ✅ Dato entregado. |
| **Panel Ubicación: Métrica "ZONAL"** | Métrica informativa / Texto de zona geográfica | No | Muestra la demarcación o zonal geográfica asignada (ej. "LIMA METROPOLITANA"). | ✅ Dato entregado. |
| **Panel Ubicación: Métrica "CÓDIGO CENTRAL"** | Métrica informativa / Código alfanumérico | No | Muestra el código de la central de telecomunicaciones o nodo ancla vinculado a la obra (ej. "CENTRAL SAN ISIDRO"). | ✅ Dato entregado. |
| **Panel Ubicación: Visor Cartográfico Interactivo** | Contenedor de mapa interactivo | **Sí** | Renderiza un mapa interactivo (servicio cartográfico corporativo) centrado automáticamente en las coordenadas de la obra (`Latitud`, `Longitud`) con nivel de zoom urbano (14-16), posicionando un marcador geográfico con etiqueta de la obra y controles de acercamiento y desplazamiento. | ✅ Dato entregado. |
| **Panel Ubicación: Estado Vacío Informativo por Coordenadas** | Contenedor con mensaje de aviso | No | Si la obra carece de coordenadas geográficas o presentan valores fuera de rango, el visor de mapa se reemplaza por un contenedor centrado con el mensaje oficial `MSG-PAN-015`, sin bloquear la ficha técnica. | ✅ Dato entregado. |
| **Panel Ubicación: "Comentario de rechazo" / Quiebre** | Tarjeta de alerta / Texto destacado de quiebre | No | Se activa de forma condicional cuando la obra presenta condición de rechazo o quiebre activo (`hasQuiebre = true`), desplegando en franja destacada el comentario explicativo del quiebre. | ✅ Dato entregado. |
| **Contenedor Inferior: "Gestionar Obra"** | Cabecera de sección y contenedor maestro | **Sí** | Franja de título inferior con ícono de estado y textos "Gestionar Obra - Situación actual de la obra", que alberga el contenedor de navegación entre las pestañas del ciclo de vida. | ✅ Dato entregado. |
| **Pestañas de Ciclo de Vida: Navegación Contextual** | Pestañas de navegación (Tabs) | **Sí** | Barra de pestañas que permite alternar entre: `Licencia`, `En Obra`, `Liquidado` y `Terminado`. El sistema selecciona por defecto la pestaña correspondiente al estado actual del plan. El contenido específico de cada pestaña se detalla en `HU-PAN-012`. | ✅ Dato entregado. |
| **Control de Acceso Multitenant por Contrata (EECC)** | Validación transparente de seguridad | **Sí** | Valida de forma transparente que el usuario pertenezca a la Empresa Colaboradora asignada a la obra consultada (`RN-GLO-002`). Si el usuario no tiene autorización, se rechaza la consulta con mensaje de error (`MSG-ERR-001`). | ✅ Dato entregado. |
| **Inmutabilidad y Cero Efectos Secundarios** | Invariante de arquitectura de lectura | **Sí** | La consulta de la pantalla es estrictamente idempotente (`RN-PAN-005`), garantizando que la lectura no actualice silenciosamente el estado de la obra en base de datos (erradicando la anomalía legacy de pase automático a Terminado). | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Contenido operativo interno de las pestañas del ciclo de vida (`Licencia` con expedientes y comprobantes, `En Obra` con historial de situaciones y subida de archivos, `Liquidado` con carga de evidencias y `Terminado` con desglose de partidas por estación) -> Corresponde a `HU-PAN-012` en modalidad de solo lectura.
> - Formulario o modal de edición de Órdenes de Pedido (`PO`), agregar partidas, modificar cantidades iniciales/finales o recálculo de costos (mecanismos de mutación legacy excluidos).
> - Botones operativos de "Agregar Entidad" o registro de expediente municipal de licencia.
> - Formulario o modal para registro de comprobantes de pago de licencias.
> - Modal de "Ejecutar Diseño" y cargador de expedientes RAR/ZIP de ingeniería.
> - Modal de "Cargar Evidencias" y zona de arrastre de archivos para liquidación.
> - Acciones de cancelación de obra o cancelación de órdenes de pedido.
> - Geolocalización basada en el dispositivo o GPS del navegador del usuario (se erradica la anomalía detectada en el código legacy que alteraba las coordenadas de la obra).
> - Efecto secundario legacy de actualización silenciosa del estado de la obra a `TERMINADO` al consultar la pantalla.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Todo Itemplan Hijo consultado en detalle pertenece a una Obra Madre rectora, conservando el vínculo de trazabilidad técnica y presupuestaria. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La apertura de la vista de Detalle Consulta Individual y la navegación por sus paneles son 100% idempotentes y de solo lectura; bajo ninguna circunstancia debe disparar cambios automáticos de estado en la base de datos ni escrituras secundarias. | ✅ Validado. |
| **`RN-PAN-017`** | **Ficha Técnica de Detalle Individual, Última Bitácora y Renderizado Georreferenciado en Mapa del Itemplan Hijo** | La vista de detalle individual expone los datos maestros de la obra, la tarjeta destacada con la descripción de la última situación de bitácora de campo (así como la observación técnica o el comentario de quiebre/rechazo si estuvieran activos) y el visor cartográfico interactivo posicionado en las coordenadas geográficas (Latitud y Longitud) de la obra con marcador urbano. Si la obra carece de coordenadas válidas, se sustituye el visor por el estado vacío informativo (`MSG-PAN-015`) sin afectar el resto de la ficha. Se elimina la geolocalización basada en el dispositivo del usuario y se erradica cualquier transición silenciosa de estado. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario pertenece a una Empresa Colaboradora, únicamente puede consultar la ficha técnica y mapa de las obras asignadas a su empresa. Los roles centrales de supervisión y auditoría tienen visibilidad nacional. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica (la pantalla es una interfaz de visualización y consulta histórica de solo lectura que no realiza transacciones de guardado ni mutaciones de estado).
- **Mensaje de Confirmación (Modal):** No aplica (operación de consulta y lectura directa sin efectos secundarios).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-015`: *"Las coordenadas geográficas no se encuentran registradas para esta obra o presentan valores no válidos para su geolocalización."* (Mensaje informativo en el contenedor del mapa cuando la obra no cuenta con coordenadas válidas).
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* (Denegación por control de seguridad multitenant por contrata).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* (Alerta por degradación de conectividad o demora en respuesta del servidor).
  - `MSG-PAN-001`: *"No se encontró la obra solicitada o el código de Itemplan no existe en el repositorio histórico."* (Alerta ante intento de consulta de un código inexistente o corrupto).
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente. El catálogo oficial cubre la totalidad de eventos de visualización, estados vacíos y restricciones de seguridad.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Disparador de Detalle Individual en Bandeja Principal de Consulta de Itemplan As-Is
* **Archivo local:** [`assets/listado_gestion_obra_pangeaco.png`](assets/listado_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la bandeja principal de Consulta de Itemplan (`HU-PAN-007`). En la columna de acciones ("ACCIÓN"), cada fila correspondiente a una obra hija presenta la botonera operativa donde se ubica el botón con ícono de portapapeles ("Ingresar"). Al hacer clic sobre este control, se captura el identificador de la obra y se navega hacia la pantalla de Detalle Consulta Individual (`HU-PAN-011`).
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener la ubicación del disparador en la columna de acciones de la bandeja tabular, preservando la coherencia visual con las acciones complementarias de log de estados, estaciones y evidencias.

### Referencia Visual 02: Vista Integral de Detalle Consulta con Ficha Técnica, Última Bitácora y Mapa Georreferenciado As-Is
* **Archivo local:** [`assets/detalle_consulta_individual_gestion_obra_pangeaco.png`](assets/detalle_consulta_individual_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Pantalla de Detalle Consulta Individual desplegada para un Itemplan Hijo específico. Expone en la columna izquierda el panel "Info. Obra" con los datos maestros (código de obra, fecha de registro, fecha de último estado, nombre del plan, subproyecto, estado, factor planificado/cantidad, fase, fecha de inicio y fecha prevista de ejecución) y debajo la tarjeta destacada con la "Descripción última bitácora" y la "Observación" de validación. En la columna derecha expone el panel "Ubicación de la Obra" con las métricas de Latitud, Longitud y Proveedor, acompañado del contenedor del mapa interactivo con marcador geográfico posicionado en las coordenadas de la obra. En la sección inferior se aprecia el contenedor de pestañas del ciclo de vida ("Gestionar Obra - Situación actual de la obra") que actúa como marco de navegación hacia `HU-PAN-012`.
* **Comportamiento esperado en el nuevo sistema:**  
  Reproducir la disposición responsiva en dos columnas superiores (Ficha Técnica a la izquierda y Mapa Georreferenciado a la derecha) con un diseño moderno, claro y responsivo, garantizando la carga fluida de las coordenadas, el centrado exacto del mapa sobre el punto de la obra y la presentación de guiones o estados vacíos elegantes ante datos no informados, asegurando que la carga sea estrictamente de solo lectura y libre de efectos colaterales de escritura.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be del nuevo sistema si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getDetalleConsulta`  
- **Jira / Ticket Origen:** `HL-PAN-002 / REQ-PAN-011`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 12, `HU-PAN-011`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)  
