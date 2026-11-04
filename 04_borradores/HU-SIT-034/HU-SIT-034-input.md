---
id: HU-SIT-034
title: Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda
epic: Gestión y Consulta Individual de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
  - HU-SIT-033
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-168
  - RN-SIT-169
  - RN-SIT-170
  - RN-SIT-171
  - RN-SIT-172
  - RN-SIT-173
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-12  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el requerimiento funcional o verificada en la evidencia visual As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-034`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` posterior a la edición individual de celdas HU-SIT-033).*
- **Título de la Historia:** Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda.  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy).  
  *(✅ Identificado en el contexto operativo y evidencias visuales As-Is).*
- **Módulo Funcional:** Cell Inventory > Listado de Celdas > Log de Auditoría de Celda (Ruta funcional: `/cell-inventory/logdetails/:codigoCelda`).  
  *(✅ Módulo indicado en el borrador funcional).*
- **Rol de Usuario (Como):** Usuario autenticado que cuente con un rol o perfil con el permiso o acceso explícito `Visualizar Log Auditoria Cell` (como `Administrador` o perfil de auditoría técnica autorizado según `permisos_perfiles.md`).  
  *(✅ Confirmado por el funcional: La visualización del log se gobierna estrictamente por contar con el permiso `Visualizar Log Auditoria Cell`. Perfiles externos como `TORRERO` o `CONTRATISTA` no poseen dicho permiso en la matriz oficial de seguridad, por lo que no tienen acceso de consulta al log bajo ninguna circunstancia, sin importar la titularidad del sitio).*
- **Acción / Necesidad (Quiero):** Consultar el historial detallado de eventos de auditoría (creación, actualización o cambios) de una celda seleccionada, con opción de filtrado por usuario y fecha, visualizando los valores anteriores y nuevos de sus parámetros técnicos.  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Conocer con exactitud qué usuario ejecutó cada acción, qué valores técnicos de radiofrecuencia e infraestructura fueron modificados, en qué fecha/hora exacta ocurrió la operación, y respaldar la trazabilidad técnica ante incidencias o discrepancias operativas en la red.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la gestión del inventario celular, las celdas sufren reconfiguraciones continuas (modificaciones de tilt, potencia, azimuth, modelo de antena, frecuencias, etc.). El negocio necesita una bitácora inmutable por celda para fiscalizar cambios no autorizados, deslindar responsabilidades operativas y auditar el historial de ajustes técnicos.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales válidas y rol operativo asignado.
  2. En el menú de navegación lateral izquierdo (sidebar), selecciona la opción **"CELL INVENTORY"**, ingresando a la vista de listado general de celdas (`HU-SIT-013`).
  3. El usuario utiliza los filtros de búsqueda rápida o avanzada para localizar la celda que requiere auditar.

- **Paso a paso del flujo funcional (✅ Entregado):**  
  1. El usuario navega hacia el módulo de `Cell Inventory`.
  2. Localiza la celda requerida en la tabla de celdas (identificada por columnas como Cód. Celda, Propietario [servicio], Cód. Único, Nombre Estación).
  3. En la columna "Acción", hace clic en el botón de menú contextual con tres puntos verticales (`...`).
  4. En el menú desplegable, selecciona la opción con ícono de historial: `"Ver Log"`.
  5. El sistema abre la vista detallada de auditoría de la celda seleccionada (ruta funcional `/cell-inventory/logdetails/:codigoCelda`), presentando el código de la celda en la cabecera, la barra de filtros y las tarjetas de eventos ordenadas cronológicamente.
  6. Opcionalmente, el usuario puede filtrar los registros indicando un usuario específico y/o una fecha, haciendo clic en el botón `"FILTRAR"`.
  7. El usuario navega por las páginas del historial a través del paginador inferior.

- **Paso posterior en la operación (✅ Entregado):**  
  El usuario analiza los cambios detectados para validar autorizaciones técnicas, auditar procesos de carga masiva o coordinar ajustes con el área de despliegue móvil.

- **Premisa de Estado Operativo y Seguridad (✅ Entregado):**  
  - La celda debe existir previamente en el inventario activo de celdas. Si el parámetro de ruta no existe, el sistema deniega la carga con `MSG-SIT-ERR-070`.
  - La pantalla de log es de **solo lectura e inmutable** (no permite alterar, editar ni purgar eventos históricos) (`RN-SIT-169`).
  - El acceso a la opción "Ver Log" y a su ruta está restringido por autorización basada en roles y permisos (`RN-SIT-168`). Si el usuario carece de permiso, la opción se oculta en la tabla y se deniega el acceso a la ruta con estado `HTTP 403 Forbidden` (`MSG-SIT-ERR-121`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Punto de Entrada: Grilla Principal de Celdas (Cell Inventory)

| Componente / Control | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador / As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Columna "Acción"** | Botón Popover (Ícono `...` / `⋮`) | **Sí** | Ubicado en la grilla de celdas. Despliega menú contextual con acciones sobre el registro. | ✅ [Dato Entregado]. Comportamiento estándar de tabla. |
| **Opción "Editar celda"** | Ítem de menú (Ícono lápiz) | No | Abre la modal de edición individual de celdas (`HU-SIT-033`). | ✅ [Dato Entregado]. |
| **Opción "Ver Log"** | Ítem de menú (Ícono reloj/historial) | **Sí** | Redirige al usuario hacia la vista de log de auditoría `/cell-inventory/logdetails/:codigoCelda` (`RN-SIT-168`). | ✅ [Dato Entregado]. Visible solo si el usuario posee permiso de auditoría. |

---

### 3.2 Cabecera y Barra de Filtros (`/cell-inventory/logdetails/:codigoCelda`)

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento / Regla Visual As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Breadcrumb** | Navegación jerárquica | No | Muestra la ruta de navegación `Inicio / Cell Inventory`. Permite retorno a la grilla general. | ✅ [Dato Entregado]. |
| **Título Principal** | Texto estático / Cabecera | N/A | Texto de cabecera en formato `LOG CELDA: {codigo_celda}` (ejemplo observado: `LOG CELDA: C000193381`). | ✅ [Dato Entregado]. |
| **Campo de Filtro "Usuario"** | Input de texto con botón clear `(X)` | No | Permite ingresar el nombre exacto del usuario a buscar. No soporta autocompletado reactivo ni sugerencias dinámicas; opera por concordancia exacta del nombre digitado. Cuenta con botón individual `(X)` para limpiar el valor. | ✅ [Confirmado por el Funcional]: No admite autocompletado ni sugerencias; se debe colocar el nombre exacto del usuario. |
| **Campo de Filtro "Fecha"** | Input Datepicker con botón clear `(X)` | No | Permite seleccionar una fecha calendario para acotar los eventos en formato `DD/MM/YYYY`. La validación se restringe únicamente al formato sintáctico de calendario (no bloquea fechas futuras). Cuenta con botón individual `(X)` para limpiar el valor. | ✅ [Confirmado por el Funcional]: Validación restringida al formato sintáctico; no bloquea fechas futuras. Limpieza mediante botón `(X)`. |
| **Botón "EXPORTAR" (To-Be)** | Botón de Acción Secundario | No | Permite exportar y descargar el historial completo o filtrado de cambios de la celda a formatos CSV o Excel. | ✅ [Confirmado por el Funcional]: Requerimiento oficial adaptado e incorporado para el sistema To-Be. |
| **Botón "FILTRAR"** | Botón de Acción Primario | **Sí** | Dispara la consulta filtrada en servidor con los criterios ingresados. Si se presiona sin criterios, reinicia el listado completo (`RN-SIT-173`). | ✅ [Dato Entregado]. |

---

### 3.3 Lista de Eventos de Auditoría (Tarjetas / Timeline)

Cada registro de log se representa como una tarjeta contenedora individual ordenada cronológicamente en forma descendente (`RN-SIT-170`):

| Sección de Tarjeta | Elemento | Tipo de Control | Comportamiento Funcional As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :--- | :--- | :--- |
| **Encabezado del Evento** | Ícono de Evento | Ícono decorativo | Ícono circular con flecha de retorno/modificación técnica. | ✅ [Dato Entregado]. |
| **Encabezado del Evento** | Timestamp | Texto con formato | Fecha y hora exacta de ejecución en formato `DD/MM/YYYY HH:mm:ss` (ej: `12/10/2026 11:22:00`). | ✅ [Dato Entregado]. |
| **Encabezado del Evento** | Metadatos de Acción | Texto con formato | Cadena con formato `acción: {accion} \| usuario acción: {nombre_completo_usuario}` (acciones admitidas: `actualizacion`, `creacion`, `eliminacion`). | ✅ [Dato Entregado]. |
| **Cuerpo del Evento** | Columna "Valores antiguos" | Lista de pares clave-valor | Muestra los atributos previos a la acción. Si un campo no tenía valor, se muestra vacío o comillas vacías (`""`). En evento `creacion`, permanece vacía (`RN-SIT-171`). | ✅ [Dato Entregado]. |
| **Cuerpo del Evento** | Columna "Valores nuevos" | Lista de pares clave-valor | Muestra los atributos resultantes tras la acción. En evento `actualizacion`, detalla únicamente los campos modificados (delta). En `creacion`, lista la totalidad de atributos (`RN-SIT-171`). | ✅ [Dato Entregado]. |

---

### 3.4 Matriz de Atributos Auditables Soportados en el Historial

El motor de auditoría registra las variaciones sobre los siguientes 27 atributos técnicos y operacionales de la celda:

| # | Atributo Auditable | Tipo de Dato | Bloque Técnico | Comportamiento en Comparativa de Cambios | ⚠️ Estado de Auditoría |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `codigo_unico_id` | Alfanumérico | Identificación / Sitio | Registra el Código Único portante del sitio. | ✅ [Dato Entregado]. |
| 2 | `sector_fisico` | Entero | Red / Sectorización | Posición física del sector en la estructura soportante. | ✅ [Dato Entregado]. |
| 3 | `sector_logico` | Entero | Red / Sectorización | Sector lógico configurado en la unidad base. | ✅ [Dato Entregado]. |
| 4 | `ci_sac` | Numérico | Red / Identificadores | Cell Identifier / Service Area Code. | ✅ [Dato Entregado]. |
| 5 | `tilt_mecanico` | Decimal | Antena / RF | Inclinación mecánica del soporte físico en grados. | ✅ [Dato Entregado]. |
| 6 | `tilt_electrico` | Decimal | Antena / RF | Inclinación eléctrica del lóbulo de radiación. | ✅ [Dato Entregado]. |
| 7 | `altura_antena` | Decimal | Antena / Infraestructura | Altura del centro de radiación sobre el terreno (m). | ✅ [Dato Entregado]. |
| 8 | `azimuth` | Entero / Decimal | Antena / RF | Orientación geográfica angular `[0 a 360]`. | ✅ [Dato Entregado]. |
| 9 | `jumper_id` | Entero / Catálogo | Conectividad / Cableado | Identificador de catálogo del cable puente coaxial. | ✅ [Dato Entregado]. |
| 10 | `longitud_jumper` | Entero / Decimal | Conectividad / Cableado | Longitud física del jumper en metros. | ✅ [Dato Entregado]. |
| 11 | `perdida_conector` | Decimal | Conectividad / RF | Atenuación del conector en dB. | ✅ [Dato Entregado]. |
| 12 | `estado_servicio_id` | Entero / Catálogo | Operatividad | Estado operativo de la celda (En servicio / Fuera de servicio). | ✅ [Dato Entregado]. |
| 13 | `fecha_puesta_servicio` | Fecha (`DD/MM/YYYY`) | Hito Temporal | Fecha de entrada en producción / puesta en servicio. | ✅ [Dato Entregado]. |
| 14 | `modelo_antena_id` | Entero / Catálogo | Antena / Hardware | Modelo de antena de transmisión homologada. | ✅ [Dato Entregado]. |
| 15 | `nombre_nodo` | Texto | Identificación | Nombre identificador del nodo técnico de red. | ✅ [Dato Entregado]. |
| 16 | `lac_tac` | Entero | Red / Identificadores | Local Area Code / Tracking Area Code. | ✅ [Dato Entregado]. |
| 17 | `enode_b` | Entero / Numérico | Red / Identificadores | Identificador de estación eNodeB (LTE). | ✅ [Dato Entregado]. |
| 18 | `potencia` | Decimal | Antena / RF | Potencia de transmisión nominal en Watts/dBm. | ✅ [Dato Entregado]. |
| 19 | `origen` | Texto | Auditoría / Ingesta | Modalidad de cambio ("Carga masiva", "Manual", etc.). | ✅ [Dato Entregado]. |
| 20 | `amplitud_beam` | Decimal | Ingeniería RF | Ancho del haz horizontal derivado por modelo y banda. | ✅ [Dato Entregado]. |
| 21 | `ganancia_antena` | Decimal | Ingeniería RF | Ganancia nominal derivada en dBi. | ✅ [Dato Entregado]. |
| 22 | `pire` | Decimal | Ingeniería RF | Potencia Isótropa Radiada Equivalente calculada. | ✅ [Dato Entregado]. |
| 23 | `id` | Entero / Long | Sistema | Identificador primario relacional del registro. | ✅ [Dato Entregado]. |
| 24 | `codigo` | Alfanumérico | Identificación | Código asignado a la celda (ej: `C000193381`). | ✅ [Dato Entregado]. |
| 25 | `Tecnologia` | Catálogo / Texto | Red / Frecuencia | Tecnología de acceso radio (`GSM`, `UMTS`, `LTE`, etc.). | ✅ [Dato Entregado]. |
| 26 | `banda_frecuencia` | Catálogo / Texto | Red / Frecuencia | Banda operativa asignada (`850`, `1900`, `AWS`, etc.). | ✅ [Dato Entregado]. |
| 27 | `modelo_equipo` | Catálogo / Texto | Hardware | Modelo de equipo de unidad base (ej: `BBU5900`). | ✅ [Dato Entregado]. |
| 28 | `subtipo_ebc` | Catálogo / Texto | Clasificación | Subtipo de estación base (`MACRO-CELDA`, `MICRO-CELDA`, etc.). | ✅ [Dato Entregado]. |

---

### 3.5 Control de Paginación

| Componente | Tipo de Control | Comportamiento Funcional As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :--- | :--- |
| **Paginador Inferior** | Barra de Controles | Ubicado al pie de la lista de tarjetas de eventos. | ✅ [Dato Entregado]. |
| **Botón Anterior (`<`)** | Botón de Paginación | Navega a la página inmediata anterior. Deshabilitado en página 1. | ✅ [Dato Entregado]. |
| **Botones Numéricos** | Botones de Página | Muestra números de página con resaltado visual de página activa. | ✅ [Dato Entregado]. |
| **Botón Siguiente (`>`)** | Botón de Paginación | Navega a la página inmediata posterior. Deshabilitado en última página. | ✅ [Dato Entregado]. |
| **Tamaño de Página** | Regla de Paginación | Bloques fijos de **10 registros por página** gestionados por backend (`RN-SIT-172`). | ✅ [Dato Entregado]. |

---

### 3.6 Fuera de Alcance para esta Historia

> 🚫 **Fuera de Alcance Funcional:**  
> 1. **Edición o Eliminación de Registros de Log:** Los eventos de auditoría son inmutables; no se proveen acciones para alterar, depurar o borrar entradas de la bitácora (`RN-SIT-169`).  
> 2. **Reversión Automática de Cambios (Rollback):** La pantalla de log es de consulta analítica y no permite revertir configuraciones técnicas de celdas a valores anteriores de forma automática.  
> 3. **Exportación de Log Multi-Celda Consolidado:** La exportación desde esta vista está acotada exclusivamente al historial de la celda en consulta (`codigoCelda`); las descargas consolidadas masivas a nivel de todo el parque celular corresponden al módulo de repositorio de reportes (`RN-SIT-174` / `RN-SIT-175`). *(Nota: Para el sistema To-Be se incluye formalmente la exportación individual de la celda consultada en CSV/Excel).*
> 4. **Auditoría de Códigos Únicos:** La bitácora de auditoría de sitios y predios cuenta con su propio módulo de consulta.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas formalmente en el catálogo oficial `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código Oficial | Nombre de la Regla | Condición Funcional | Homologación Input | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación por Empresa** | El acceso a los recursos de auditoría de celdas está regido estrictamente por la matriz RBAC oficial. Los roles de contratistas externos (`TORRERO`, `CONTRATISTA`) carecen del permiso `Visualizar Log Auditoria Cell` en la matriz oficial (`permisos_perfiles.md`), quedando restringido su acceso de forma absoluta. | Regla transversal de seguridad | ✅ Confirmado por el funcional. No autorizados para ver log de auditoría. |
| **`RN-SIT-168`** | **Control de Acceso y Autorización para Visualización del Log de Celdas** | La visualización del log está reservada exclusivamente a usuarios que posean un rol/perfil con el permiso explícito `Visualizar Log Auditoria Cell` (según `permisos_perfiles.md`). De carecer de él, la opción "Ver Log" se oculta en la grilla y el backend deniega con `HTTP 403 Forbidden` (`MSG-SIT-ERR-121`). | `RN-SIT-LOG-001` | ✅ Confirmado por el funcional. Restringido por rol y permiso exacto. |
| **`RN-SIT-169`** | **Inmutabilidad del Registro de Auditoría de Celdas** | La bitácora y eventos de auditoría son estrictamente de solo lectura e inmutables. Bajo ninguna circunstancia pueden modificarse, sobrescribirse o eliminarse desde la interfaz o por API. No se habilitan acciones de reversión directa. | `RN-SIT-LOG-002` | ✅ Validado. Garantía de no repudio. |
| **`RN-SIT-170`** | **Ordenamiento Cronológico Descendente por Defecto** | Los eventos de auditoría se ordenan por defecto de forma cronológica descendente (el cambio más reciente en la parte superior). Cada entrada detalla fecha/hora en formato `DD/MM/YYYY HH:mm:ss`, acción y usuario responsable. En fallas de consulta emite `MSG-SIT-ERR-119`. | `RN-SIT-LOG-003` | ✅ Validado. |
| **`RN-SIT-171`** | **Cálculo y Visualización Delta en Eventos de Actualización** | En eventos de "actualización", el sistema presenta exclusivamente el diferencial de atributos técnicos modificados comparando "Valores antiguos" vs "Valores nuevos". En eventos de "creación", la columna antigua se presenta vacía y la nueva detalla todos los atributos iniciales. | `RN-SIT-LOG-004` | ✅ Validado. Optimización de lectura de cambios. |
| **`RN-SIT-172`** | **Paginación Obligatoria a Nivel de Servidor en Log de Celdas** | La consulta de auditoría debe paginarse a nivel de servidor con un límite fijo de 10 eventos por página para garantizar desempeño y estabilidad operativa. | `RN-SIT-LOG-005` | ✅ Validado. |
| **`RN-SIT-173`** | **Filtrado Multicriterio Combinado y Acumulativo de Eventos de Log** | Los filtros de Usuario y Fecha son independientes, opcionales y acumulativos. El filtro de Usuario exige el nombre exacto (sin autocompletado). La fecha valida únicamente sintaxis `DD/MM/YYYY` (sin bloqueo de fechas futuras). Cada campo posee su botón individual `(X)` de limpieza. Si no hay coincidencias emite `MSG-SIT-INF-013`. | `RN-SIT-LOG-006` | ✅ Confirmado por el funcional. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mapeados formalmente en `01_glosario/dominios/sites_inventory.md`)*

- **Mensaje Informativo (Sin registros):**
  - `MSG-SIT-INF-013` *(Homologa `MSG-INF-050`)*: *"No se encontraron registros de auditoría para la celda seleccionada con los criterios aplicados."*  
    *(✅ Desplegado en el contenedor de tarjetas cuando la celda no registra eventos con los filtros aplicados o la bitácora se encuentra vacía - `RN-SIT-173`).*

- **Mensajes de Error y Validación:**
  - `MSG-SIT-ERR-119` *(Homologa `MSG-ERR-050`)*: *"Ocurrió un error al obtener el historial de auditoría de la celda. Por favor, intente nuevamente."*  
    *(✅ Notificación o alerta desplegada cuando la llamada asíncrona al microservicio de auditoría falla por indisponibilidad o timeout - `RN-SIT-170`).*
  - `MSG-SIT-ERR-120` *(Homologa `MSG-ERR-051`)*: *"El formato de la fecha seleccionada no es válido."*  
    *(✅ Alerta de validación en frontend cuando el usuario introduce una fecha que no cumple la sintaxis `DD/MM/YYYY` o es una fecha inexistente - `RN-SIT-173`).*
  - `MSG-SIT-ERR-121` *(Homologa `MSG-ERR-403`)*: *"No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas."*  
    *(✅ Alerta de seguridad y denegación de acceso cuando un usuario intenta ingresar a la ruta `/cell-inventory/logdetails/:codigoCelda` sin el permiso asignado - `RN-SIT-168`).*
  - `MSG-SIT-ERR-070`: *"La celda con código {codigo_celda} no existe o no se encuentra disponible."*  
    *(✅ Validación al intentar consultar el log de una celda inexistente o eliminada concurrentemente del inventario).*

- **Resolución de Puntos y Preguntas Funcionales (✅ 100% Homologado y Cerrado por el Analista):**
  - ✅ **Filtro de Usuario:** No soporta autocompletado reactivo ni sugerencias en tiempo real. Se debe colocar el **nombre exacto del usuario** a consultar.
  - ✅ **Validación de Selector de Fecha:** La validación se restringe únicamente al formato sintáctico de calendario (`DD/MM/YYYY`); no bloquea la selección de fechas futuras.
  - ✅ **Limpieza de Filtros:** No se incorporará un botón general de "Limpiar Filtros". Se mantiene la operativa As-Is utilizando los botones independientes `"X"` presentes en cada campo (para limpiar Usuario y Fecha de forma individual).
  - ✅ **Exportación To-Be:** Se adaptará e incorporará para el sistema To-Be la opción de descarga/exportación del historial de cambios de la celda a formatos CSV/Excel.
  - ✅ **Autorización de Contratistas Externos (Torrero/Contratista):** No tienen autorización para visualizar el log de auditoría. El acceso se evalúa estrictamente por la presencia del rol/perfil que contenga el permiso `Visualizar Log Auditoria Cell` (reservado a perfiles autorizados según `permisos_perfiles.md`).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Botón y Menú de Acciones en Tabla de Celdas
* **Archivo local:** [`assets/boton_acciones_celda_ver_log_auditoria.png`](assets/boton_acciones_celda_ver_log_auditoria.png)  
  *(Ubicación de origen: `02_contexto/sites_inventory/flujos/cell-inventory/vista_log_auditoria_celda/boton_acciones_celda_ver_log_auditoria.png`)*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la grilla general del inventario de celdas (`Cell Inventory`) con el botón de opciones verticales (`...`) desplegado en la columna "Acción", exponiendo las alternativas *"Editar celda"* y *"Ver Log"*.
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener el menú contextual flotante accesible en Angular 17+, asegurando que la opción *"Ver Log"* solo se presente habilitada si el usuario cuenta con el permiso `Visualizar log auditoría de celdas` (`RN-SIT-168`).

---

### Referencia Visual 02: Vista Principal del Log de Auditoría y Filtros
* **Archivo local:** [`assets/log_auditoria_celda_1.png`](assets/log_auditoria_celda_1.png)  
  *(Ubicación de origen: `02_contexto/sites_inventory/flujos/cell-inventory/vista_log_auditoria_celda/log_auditoria_celda_1.png`)*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla de log de auditoría con el código de celda en la cabecera (`LOG CELDA: C000193381`), breadcrumb `Inicio / Cell Inventory`, inputs de búsqueda por Usuario y Fecha, botón primario `FILTRAR`, y tarjetas de eventos con la comparativa de "Valores antiguos" vs "Valores nuevos" ante actualizaciones parciales de atributos técnicos.
* **Comportamiento esperado en el nuevo sistema:**  
  Consola web reactiva y responsive con presentación de tarjetas timeline, cálculo diferencial (delta) en actualizaciones y manejo asíncrono de filtros.

---

### Referencia Visual 03: Detalle de Alta/Creación y Paginación
* **Archivo local:** [`assets/log_auditoria_celda_2.png`](assets/log_auditoria_celda_2.png)  
  *(Ubicación de origen: `02_contexto/sites_inventory/flujos/cell-inventory/vista_log_auditoria_celda/log_auditoria_celda_2.png`)*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el detalle del evento de creación inicial con la totalidad de los atributos técnicos persistidos en la celda (columna de valores antiguos vacía) y el componente de paginación inferior de 10 en 10 registros al pie de la pantalla.
* **Comportamiento esperado en el nuevo sistema:**  
  Paginación optimizada a nivel de backend conservando el estado de los filtros aplicados y persistencia fluida de navegación entre páginas.

---

### Referencia Visual 04: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar diseño homologado en Figma cuando el equipo de UI/UX culmine la fase de prototipado conforme al Design System corporativo.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Ruta Legacy):** `/cell-inventory/logdetails/{codigoCelda}`
- **Ruta de Navegación:** `Inicio > Cell Inventory > Menú de Acciones de Celda (...) > Ver Log`
- **Módulo / Bounded Context:** `sites_inventory` / `Cell Inventory`
- **Jira / Ticket Origen:** *(⚠️ Pendiente de registro formal en backlog por el PO)*.
- **Figma / UX:** *(⚠️ Pendiente de homologación por equipo UI/UX)*.
- **Datos de prueba del flujo (✅ Entregado):**
  - Celda ID consultada: `C000193381`
  - Código Único vinculado: `PI00399`
  - Nodo: `PI00399_MISKIMAYO`
  - Formato fecha timestamp: `12/10/2026 11:22:00`
  - Paginación: 10 eventos por página
- **Resolución de Puntos de Auditoría Funcional (✅ Cerrados):**
  1. ✅ **Exportación a CSV/Excel:** Confirmado. Se adapta e incorpora para el sistema To-Be la exportación del historial de cambios de la celda consultada en CSV/Excel.
  2. ✅ **Tipo de Búsqueda por Usuario:** Confirmado. Opera por texto exacto; se debe colocar el nombre exacto del usuario (sin autocompletado reactivo).
  3. ✅ **Acceso de Contratistas Externos (Torrero/Contratista):** Confirmado. No tienen autorización para visualizar el log de auditoría de celdas; el acceso se rige estrictamente por la asignación del rol/perfil con el permiso `Visualizar Log Auditoria Cell`.
- **Catálogo Oficial de Campos y Valores:** [`02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md`](../../02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md)
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md)
