# Dominio de Negocio: Ticketera

> **Prefijo Oficial de Épicas:** `HL-TIC-XXX`  
> **Prefijo Oficial de Historias:** `HU-TIC-XXX`  
> **Prefijo Oficial de Reglas:** `RN-TIC-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-TIC-XXX`  
> **Bounded Context:** `ticketera`  
> **Patrón de Arquitectura:** Gestión Operativa de Incidencias y Requerimientos (SP Board) + Consulta Histórica Inmutable (Incident Board Antiguo).

---

## 1. Alcance del Bounded Context y Frontera TO-BE en GESOSIS

El dominio **Ticketera** comprende la gestión integral del ciclo de vida de incidencias y requerimientos operativos entre los solicitantes (gestores de obra y personal operativo), los analistas de triaje/control y los especialistas de soporte técnico, incluyendo la clasificación taxonómica en tres niveles (*Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*), el gobierno de acuerdos de nivel de servicio (SLA), las reglas de visibilidad por jurisdicción operativa, la colaboración mediante comentarios y menciones, y la analítica de indicadores en tiempo real.

En la arquitectura objetivo (**TO-BE en GESOSIS**), el dominio aplica el siguiente desacoplamiento estricto por Bounded Contexts:
1. **Núcleo Transaccional Activo (`HL-TIC-001` a `HL-TIC-004`):** Creación, triaje, asignación, atención técnica, revisión, observación, cierre y apelación de tickets, log de movimientos de estado, reglas de visibilidad, dashboard operativo y mantenimiento de catálogos maestros de soporte.
2. **Consulta Histórica del Antiguo Support Board / Incident Board (`HL-TIC-005`):** Conserva y expone en modalidad **100% de Solo Lectura (`Read-Only`)** la totalidad del acervo histórico de incidentes y detalles de atención generados en el anterior módulo *Support Board* (proveniente de Obra 2.0), garantizando su consulta, descarga de sustentos documentales desde almacenamiento cloud y exportación masiva.
3. **Capacidades Desacopladas hacia Otros Dominios / Infraestructura:**
   - **Gestión de Usuarios y Autenticación:** Delegada al dominio transversal **`usuarios`** (`HU-USR-001`).
   - **Gestión de Roles y Permisos (RBAC):** Delegada al dominio transversal **`usuarios`** / IAM corporativo.
   - **Auditoría Técnica de Infraestructura:** Manejada de forma centralizada desde la capa de **Telemetría y Observabilidad Cloud** (separada de la bitácora funcional de movimientos de estado del ticket).

---

## 2. Lenguaje Ubicuo (Glosario Específico del Dominio)

| Término Ubicuo | Definición Funcional de Negocio | Regla / Contexto Asociado |
| :--- | :--- | :--- |
| **Ticket** | Registro formal de atención identificado por un código único correlativo diario (`TYYYYMMDD-NNNNNN`), mediante el cual un usuario reporta una incidencia operativa o solicita un requerimiento funcional sobre alguno de los paneles del ecosistema. | `RN-TIC-002`, `HL-TIC-001` |
| **Naturaleza del Ticket (Tipo)** | Clasificación primaria que distingue si el ticket corresponde a una `INCIDENCIA` (fallo o bloqueo en una funcionalidad existente) o a un `REQUERIMIENTO` (solicitud de ajuste, carga de datos o mejora operativa). | `RN-TIC-003`, `HL-TIC-001`, `HL-TIC-004` |
| **Jerarquía de Clasificación (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`)** | Taxonomía funcional de tres niveles obligatorios que ubica el origen del ticket: **Nivel 1 (`Panel`)** identifica la plataforma o macro-dominio (ej. *BUCLE - PEXT*, *BUCLE - PINT*, *+DESPLIEGUE*, *SITE INVENTORY*, *PANGEA*, *VALIDACIÓN DIGITAL*); **Nivel 2 (`Módulo`)** identifica el proceso dentro del panel (ej. *CERTIFICACIÓN DE OBRA*, *FIRMA DIGITAL OPEX*); y **Nivel 3 (`Submódulo`)** tipifica la casuística puntual (ej. *PROBLEMA DE DATOS*, *PROBLEMA CON WORKFLOW*). | `RN-TIC-004`, `HL-TIC-001`, `HL-TIC-004` |
| **Acuerdo de Nivel de Servicio (Política SLA)** | Compromiso operativo asociado a cada submódulo y ticket (ej. *Nivel A*, *Nivel B*, *Nivel C*) que define el tiempo objetivo de respuesta y el tiempo objetivo de resolución expresados en minutos. | `RN-TIC-001`, `RN-TIC-004`, `HL-TIC-004` |
| **Ciclo de Estados del Ticket** | Máquina de estados compuesta por 9 situaciones operativas: `SOLICITADO` (creación inicial o reapertura por apelación), `EN ATENCIÓN` (aprobado en triaje), `ASIGNADO` (derivado a un especialista de soporte), `SOPORTE` (en ejecución técnica activa), `REVISIÓN` (atención técnica concluida pendiente de validación), `OBSERVADO` (devuelto por control de calidad), `ATENDIDO` (resuelto satisfactoriamente), `CERRADO` (rechazado o desestimado en triaje) y `ELIMINADO` (baja lógica por el creador o analista desde estado solicitado). | `RN-TIC-005`, `RN-TIC-006`, `HL-TIC-001` |
| **Triaje de Ticket** | Evaluación inicial realizada por el Analista de Tickets sobre un ticket en estado `SOLICITADO`, determinando su aprobación (pase a `EN ATENCIÓN`), su rechazo fundamentado (pase a `CERRADO`) o su asignación a un especialista. | `RN-TIC-005`, `HU-TIC-004` |
| **Tiempo Estimado de Atención** | Duración proyectada por el especialista de soporte (formato `HH:mm:ss`) al iniciar la atención técnica del ticket (transición de `ASIGNADO` a `SOPORTE`). | `RN-TIC-006`, `HU-TIC-005` |
| **Tiempo Dedicado para la Atención** | Duración real invertida por el especialista de soporte (formato `HH:mm:ss`) registrada al culminar la atención técnica y enviar el ticket a `REVISIÓN`. | `RN-TIC-006`, `HU-TIC-005` |
| **Tiempo Transcurrido desde Aprobación** | Métrica calculada dinámicamente que mide el lapso transcurrido desde que el ticket ingresó a `EN ATENCIÓN` (o desde `ASIGNADO` si fue asignado directamente al crearse) hasta la fecha de su último movimiento cuando ya se encuentra `ATENDIDO`, o hasta el momento actual si continúa en curso. | `RN-TIC-009`, `HU-TIC-001`, `HU-TIC-003` |
| **Apelación de Rechazo / Apelación de Atención** | Mecanismo de garantía para el usuario solicitante que permite reabrir un ticket rechazado (`CERRADO`) o impugnar un ticket dado por resuelto (`ATENDIDO`) cuando persiste el incidente, retornándolo a estado `SOLICITADO` con sustento obligatorio y alerta inmediata al equipo de analistas. | `RN-TIC-007`, `HU-TIC-006` |
| **Regla de Visibilidad de Tickets** | Directriz de gobernanza operativa que asocia a un usuario, rol o permiso específico con uno o varios módulos y/o submódulos activos, acotando los tickets que puede visualizar en la bandeja principal. | `RN-TIC-010`, `HU-TIC-001`, `HU-TIC-009` |
| **Log de Movimientos de Ticket** | Bitácora funcional e inmutable que registra automáticamente cada cambio de estado del ticket, conservando el código del ticket, el usuario ejecutor, el estado alcanzado y la estampa de fecha y hora exacta. | `RN-TIC-011`, `HU-TIC-008` |
| **Comentario de Proceso vs. Comentario Colaborativo (Menciones)** | Distinción entre: 1) **Comentario de Proceso**, capturado dentro de las ventanas modales de transición de estado (rechazar, asignar, atender, terminar atención, observar, cerrar, apelar) quedando ligado al estado alcanzado; y 2) **Comentario Colaborativo**, publicado libremente en el muro de conversación del ticket con soporte de menciones (`@usuario`) y reacciones. | `RN-TIC-012`, `HU-TIC-003` |
| **Etiquetas de Clasificación (`Tags`)** | Palabras clave libres o sugeridas (ej. *"reiterativo"*, *"itemplan madre"*) asociadas al ticket para facilitar su agrupación y análisis en reportes exportables. | `HU-TIC-002`, `HU-TIC-007` |
| **Incident Board (Antiguo)** | Módulo de consulta histórica de solo lectura que preserva los incidentes, observaciones de obra (`Itemplan` / `Itemplan Madre`), detalles de interacción y sustentos documentales generados en el anterior *Support Board* de Obra 2.0. | `RN-TIC-015`, `RN-TIC-016`, `HL-TIC-005` |
| **Código de Observación (Incidente Histórico)** | Identificador único con formato `YYYYMMDD-NNNNNN` correspondiente a cada registro histórico del antiguo *Incident Board*. | `HL-TIC-005`, `HU-TIC-014` |
| **Estado Issue / Nivel Issue (Histórico)** | Clasificación de escalamiento técnico de segundo nivel utilizada en los registros históricos del antiguo *Incident Board* para medir la severidad y el estado de resolución en desarrollo. | `HL-TIC-005`, `HU-TIC-014` |

---

## 3. Catálogo de Mensajes Oficiales del Dominio (`MSG-TIC`)

* **`MSG-TIC-001`**: *"El primer contacto o atención inicial del ticket debe realizarse dentro del umbral definido en su política de SLA."*
* **`MSG-TIC-002`**: *"Ticket creado exitosamente con el código asignado. Se ha notificado al equipo de analistas de soporte."*
* **`MSG-TIC-003`**: *"Datos guardados correctamente. El estado del ticket y su historial de movimientos han sido actualizados."*
* **`MSG-TIC-004`**: *"No cuenta con permisos para registrar requerimientos; su perfil únicamente está habilitado para reportar incidencias."*
* **`MSG-TIC-005`**: *"El archivo adjunto excede el tamaño máximo permitido de 50 MB o su formato no se encuentra entre los tipos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint)."*
* **`MSG-TIC-006`**: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."*
* **`MSG-TIC-007`**: *"Para apelar el rechazo o la atención del ticket es obligatorio ingresar un comentario detallado de sustento."*
* **`MSG-TIC-008`**: *"Únicamente los tickets que se encuentran en estado SOLICITADO pueden ser dados de baja o seleccionados para aprobación masiva."*
* **`MSG-TIC-009`**: *"Se completó la exportación del reporte de tickets. Puede descargar el archivo generado desde sus notificaciones."*
* **`MSG-TIC-010`**: *"Las reglas de visibilidad del usuario han sido actualizadas correctamente."*
* **`MSG-TIC-011`**: *"No se encontraron tickets ni incidentes históricos que coincidan con los criterios de filtrado seleccionados."*
* **`MSG-TIC-012`**: *"El módulo Incident Board (Antiguo) es un repositorio histórico de solo lectura; no se permite modificar ni eliminar registros."*
* **`MSG-TIC-013`**: *"El archivo adjunto histórico solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
