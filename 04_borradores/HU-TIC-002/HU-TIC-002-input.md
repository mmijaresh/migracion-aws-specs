---
id: HU-TIC-002
title: Registro y Edición de Ticket (Incidencia / Requerimiento), Asignación de SLA, Etiquetas y Adjuntos
epic: HL-TIC-001 Gestión Operativa y Ciclo de Vida de Tickets (SP Board)
domain: ticketera
bounded_context: ticketera
shared_dependencies:
  - usuarios
prerequisites:
  - HU-TIC-001
  - HU-TIC-011
applicable_business_rules:
  - RN-TIC-001
  - RN-TIC-002
  - RN-TIC-003
  - RN-TIC-004
  - RN-TIC-006
  - RN-TIC-011
  - RN-TIC-012
  - RN-TIC-013
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `ticketera` (Ticketera / SP Board)  
> **Fecha de Traspaso:** 2026-11-18  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó con evidencia en el levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o casos de borde que el analista funcional debe precisar o confirmar en refinamiento.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-TIC-002`  
  *(✅ Identificado formalmente en la Matriz del Dominio Ticketera y en la descomposición de la Épica Madre `HL-TIC-001`: Gestión Operativa y Ciclo de Vida de Tickets).*
- **Título de la Historia:** Registro y Edición de Ticket (Incidencia / Requerimiento), Asignación de SLA, Etiquetas y Adjuntos  
  *(✅ Título oficial validado en la Matriz del Dominio y en el Mapa de Historias de la Épica).*
- **Sistema Origen (Legacy):** Ticketera (SP Board)  
  *(✅ Identificado en las capturas de pantalla del sistema actual y en el glosario del dominio).*
- **Módulo Funcional:** Soporte / Ticket (Pantallas Crear Ticket y Editar Ticket)  
  *(✅ Módulo ubicado bajo la sección Soporte del menú lateral principal).*
- **Rol de Usuario (Como):**  
  - Como **Solicitante (Gestor de Obra / Gestor TDP)**: Para registrar un nuevo ticket reportando una incidencia (o solicitando un requerimiento funcional si cuento con el permiso habilitado), clasificarlo en la jerarquía *Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*, detallar el caso con hasta 5 archivos de sustento y editar su información mientras aún no haya sido dado por atendido.  
  - Como **Analista de Tickets**: Para crear o editar tickets definiendo adicionalmente la política de Acuerdo de Nivel de Servicio (`SLA`), pre-asignando directamente un especialista responsable (`Usuario Asignado`, haciendo que el ticket nazca en estado `ASIGNADO`) y clasificando el caso mediante `Etiquetas` operativas.  
  - Como **Especialista de Soporte (Usuario Asignado)**: Para actualizar los datos complementarios, etiquetas o archivos adjuntos de los tickets bajo mi atención mientras se mantengan en un estado editable.  
  *(✅ Roles verificados en el catálogo de actores del dominio `ticketera` y del dominio transversal `usuarios`).*
- **Acción / Necesidad (Quiero):** Contar con los formularios de **Crear Ticket** y **Editar Ticket** que generen automáticamente el código correlativo diario (`TYYYYMMDD-NNNNNN`), restrinjan la selección de naturaleza según permiso, operen los selectores taxonómicos en cascada estricta (*Panel $\rightarrow$ Módulo $\rightarrow$ Submódulo*), permitan asignar política de SLA, especialista, título (máximo 90 caracteres), descripción, etiquetas de clasificación y cargar múltiples archivos adjuntos en almacenamiento cloud (hasta 50 MB por archivo), registrando el movimiento inicial y notificando al equipo de soporte.  
  *(✅ Elicitado a partir de las capturas reales de creación y edición y de las reglas de negocio verificadas del dominio).*
- **Valor / Beneficio (Para):** Estandarizar y asegurar el ingreso estructurado de incidencias y requerimientos con trazabilidad documental desde su apertura, garantizando la numeración correlativa sin duplicados, la correcta clasificación taxonómica y de nivel de servicio (SLA), y la alerta oportuna en sistema y por correo electrónico al equipo de analistas de soporte.  
  *(✅ Beneficio operativo y de gobernanza establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Cuando un gestor operativo o analista detecta un fallo o requiere una atención sobre alguno de los paneles del ecosistema (*BUCLE - PEXT*, *BUCLE - PINT*, *+DESPLIEGUE*, *SITE INVENTORY*, *PANGEA*, *VALIDACIÓN DIGITAL*, entre otros), utiliza el formulario **Crear Ticket** para formalizar su solicitud. El sistema controla qué tipos de naturaleza puede reportar el usuario (`RN-TIC-003`), guía la tipificación en tres niveles obligatorios en cascada (`RN-TIC-004`), asigna por defecto la prioridad `MEDIA`, el departamento base y la política de `SLA` (`RN-TIC-001`), y numera el ticket bajo el formato correlativo diario `TYYYYMMDD-NNNNNN` (`RN-TIC-002`). Si el ticket se crea sin especialista asignado, inicia en estado `SOLICITADO` y notifica en la bandeja interna y por correo electrónico a todos los analistas de tickets (`RN-TIC-013`); si un operador autorizado selecciona un `Usuario Asignado` en el mismo acto de creación, el ticket nace directamente en estado `ASIGNADO` (`RN-TIC-002`). Asimismo, a través del formulario **Editar Ticket**, los actores autorizados pueden actualizar los datos, etiquetas o adjuntos del ticket mientras este no haya alcanzado el estado `ATENDIDO` (`RN-TIC-006`).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario autenticado se encuentra en la **Bandeja Principal de Tickets** (`HU-TIC-001`, o en el acceso directo del Escritorio `HU-TIC-010`) y:
  - Para **Crear**: Hace clic en el botón superior derecho **Crear Ticket**.
  - Para **Editar**: Despliega el menú contextual **`+Acciones`** sobre una fila cuyo estado sea distinto de `ATENDIDO` y selecciona la opción **Editar**.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez confirmado el registro o la actualización:
  1. El sistema asienta automáticamente el estado inicial (`SOLICITADO` o `ASIGNADO`) o el cambio de estado en el **Log de Movimientos de Ticket** (`RN-TIC-011`, consultable en `HU-TIC-008`).
  2. El sistema vincula los archivos cargados al estado actual del ticket y al usuario ejecutor en el repositorio de almacenamiento cloud (`RN-TIC-012`), quedando disponibles para visualización y descarga en la **Ficha Detallada del Ticket** (`HU-TIC-003`).
  3. Se despachan las notificaciones internas y de correo electrónico a los **Analistas de Tickets** (`RN-TIC-013`) para que inicien el **Triaje de Aprobación, Rechazo o Asignación** (`HU-TIC-004`) o, si nació `ASIGNADO`, para que el especialista inicie la **Atención Técnica** (`HU-TIC-005`).
  4. El usuario es redirigido a la Bandeja Principal de Tickets (`HU-TIC-001`) —o permanece en el formulario limpio si eligió **Crear y crear otro**—.

- **Premisa de Estado Operativo:**  
  - **En Creación:** Todo nuevo ticket nace de forma determinista en estado **`SOLICITADO`**, con la única excepción de que un creador con permiso de asignación seleccione un `Usuario Asignado` durante el registro, en cuyo caso nace directamente en estado **`ASIGNADO`** (`RN-TIC-002`).
  - **En Edición:** El formulario **Editar Ticket** solo está habilitado cuando el ticket se encuentra en un estado activo distinto de **`ATENDIDO`**. Una vez que el ticket alcanza el estado `ATENDIDO`, la edición general queda bloqueada (`RN-TIC-006`).

*(Para el modelado formal E2E, swimlanes, compuertas de decisión y casos de prueba, consultar el flujo oficial versionado: [`02_contexto/flujos/ticketera/registro_edicion_tickets.md`](../../02_contexto/flujos/ticketera/registro_edicion_tickets.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Naturaleza** | Lista desplegable (`Seleccione una opción`) | **Sí** | Clasificación primaria del ticket (`INCIDENCIA` o `REQUERIMIENTO`). Según `RN-TIC-003`, si el usuario autenticado no posee el permiso para crear requerimientos, el selector muestra únicamente la opción `INCIDENCIA`. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_crear_ticket_ticketera.png` y `assets/soporte_ticket_editar_ticket_ticketera.png`). |
| **Panel** | Lista desplegable (`Seleccione una opción`) | **Sí** | Primer nivel de la jerarquía taxonómica (`RN-TIC-004`). Lista los paneles activos (ej. `BUCLE - PEXT`, `BUCLE - PINT`, `+DESPLIEGUE`, `SITE INVENTORY`). Al seleccionar o cambiar de opción, limpia inmediatamente los campos `Modulo` y `Submodulo` y recarga los módulos del panel elegido. | ✅ `[Dato Entregado]` (Visible en ambas capturas y validado con `RN-TIC-004`). |
| **Modulo** | Lista desplegable dependiente con botón de limpieza (`X`) | **Sí** | Segundo nivel de la jerarquía taxonómica (`RN-TIC-004`). Permanece sin opciones hasta elegir un `Panel`; carga únicamente los módulos activos pertenecientes al panel seleccionado ordenados por su secuencia (ej. `CERTIFICACION OBRA`). Al cambiar, limpia y recarga el campo `Submodulo`. | ✅ `[Dato Entregado]` (Visible en ambas capturas y validado con `RN-TIC-004`). |
| **Submodulo** | Lista desplegable dependiente con botón de limpieza (`X`) | **Sí** | Tercer nivel de la jerarquía taxonómica (`RN-TIC-004`). Permanece sin opciones hasta elegir un `Modulo`; carga únicamente los submódulos activos asociados al módulo seleccionado (ej. `PROBLEMA CON WORKFLOW`). | ✅ `[Dato Entregado]` (Visible en ambas capturas y validado con `RN-TIC-004`). |
| **SLA** | Lista desplegable (`Seleccione una opción`) | No | Permite seleccionar la política de Acuerdo de Nivel de Servicio (ej. `Nivel A`, `Nivel B`, `Nivel C`). Si el usuario no tiene permiso para seleccionarlo o lo deja vacío al crear, el sistema asigna automáticamente por defecto la política base (`RN-TIC-001`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar con el funcional si al seleccionar un `Submodulo` el campo `SLA` debe pre-cargarse automáticamente con el SLA configurado para ese submódulo en el catálogo maestro (`HU-TIC-011`) y usar `Nivel C` solo como respaldo cuando no tenga uno definido. |
| **Usuario Asignado** | Lista desplegable (`Seleccione una opción`) | No | Permite asignar directamente un especialista de soporte responsable. Si se selecciona un especialista durante la creación del ticket, el ticket nace directamente en estado `ASIGNADO` en lugar de `SOLICITADO` (`RN-TIC-002`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar qué pasa si durante la **Edición** de un ticket que está en `SOLICITADO` o `EN ATENCIÓN` se selecciona o cambia el `Usuario Asignado` desde este formulario: ¿debe cambiar también su estado a `ASIGNADO` o la asignación posterior a la creación solo debe hacerse desde el modal `Asignar` de `HU-TIC-004`? |
| **Titulo** | Campo de texto / Área de texto corta | **Sí** | Resumen ejecutivo del ticket (ej. `MODIFICAR PO LICENCIA CON AUTORIZACION`). Incluye el texto de ayuda inferior: *"Breve resumen con un maximo de 90 caracteres."* y valida una longitud máxima de **90 caracteres**. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_crear_ticket_ticketera.png` y `assets/soporte_ticket_editar_ticket_ticketera.png`). |
| **Descripción** | Área de texto multilínea | **Sí** | Detalle completo del caso reportado (ej. *"Hola se requiere modificar las siguientes partidas en la PO licencia."*). Incluye el texto de ayuda inferior: *"Descripción a detalle de la incidencia o requerimiento. Incluir ITEMPLAN, CODIGO SOLICITUD, ORDEN DE COMPRA, URL, ETC.."*. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` Confirmar si existe una longitud máxima o mínima de caracteres para la `Descripción` que deba validarse antes de guardar. |
| **Etiquetas** | Campo de entrada de etiquetas múltiples (`Agregar etiquetas`) | No | Permite escribir palabras clave de clasificación y presionar la tecla *Enter* para agregarlas como etiquetas asociadas al ticket. Incluye el texto de ayuda: *"Escribe etiquetas y presiona enter para agregar. Ejemplo: "retireativo", "itemplan madre""*. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En el texto de ayuda del sistema actual aparece escrito `"retireativo"`; confirmar que en el nuevo sistema se corrija la ortografía de la etiqueta de ayuda a `"reiterativo"`. |
| **Archivos adjuntos, (zip, rar, pdf, word, excel, jpg, png)** | Bloque repetidor de carga de archivos (`Agregar archivos`) | No | Permite agregar hasta **5 bloques de archivo adjunto** en la creación (`RN-TIC-012`), con opciones superiores `Contraer todo` / `Expandir todo` y controles por bloque para reordenar, contraer o eliminar. Cada bloque `Archivo Adjunto` valida un peso máximo de **50 MB** (`Tamaño maximo de archivo: 50 MB`) y formatos autorizados: Imágenes (`JPG`, `PNG`, `GIF`), `ZIP`, `RAR`, `PDF`, Word (`.doc`, `.docx`), Excel (`.xls`, `.xlsx`) y PowerPoint (`.ppt`, `.pptx`). En edición permite abrir/descargar los archivos existentes. | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En la etiqueta del sistema actual dice `Archivos permitidos: Imágenes (JPG, PNG, GIF), ZIP, RAR, PDF, Word (.doc, .docx) y Excel (.xls)`, aunque la validación acepta también `.xlsx`, `.ppt` y `.pptx` (`RN-TIC-012`). Asimismo, confirmar si en **Editar Ticket** los adjuntos previamente subidos deben ser de solo lectura o si pueden eliminarse. |
| **Botón Primario (En Crear): `Crear`** | Botón de acción primario | **Sí** (en alta) | Valida los campos obligatorios y archivos, genera el código `TYYYYMMDD-NNNNNN`, guarda el ticket, registra el movimiento inicial, envía notificaciones y redirige a la Bandeja Principal de Tickets (`HU-TIC-001`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_crear_ticket_ticketera.png`). |
| **Botón Secundario (En Crear): `Crear y crear otro`** | Botón de acción secundario | No | Ejecuta el mismo registro transaccional que `Crear`, pero tras mostrar la confirmación limpia el formulario y mantiene al usuario en la pantalla **Crear Ticket** para ingresar un nuevo ticket consecutivo. | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_crear_ticket_ticketera.png`). |
| **Botón Primario (En Editar): `Guardar cambios`** | Botón de acción primario | **Sí** (en edición) | Valida y persiste las modificaciones realizadas sobre el ticket, sus etiquetas y sus archivos adjuntos. | ✅ `[Dato Entregado]` (Comportamiento estándar del formulario de edición). |
| **Botón Secundario: `Cancelar`** | Botón de navegación | No | Descarta los cambios no guardados en el formulario y retorna inmediatamente a la Bandeja Principal de Tickets (`HU-TIC-001`). | ✅ `[Dato Entregado]` (Visible en `assets/soporte_ticket_crear_ticket_ticketera.png`). |
| **Botón Superior Derecho (En Editar): `Borrar`** | Botón de acción destructiva en cabecera | No | Ubicado en la esquina superior derecha de la pantalla **Editar Ticket** (`assets/soporte_ticket_editar_ticket_ticketera.png`), cuya lógica de baja lógica pertenece a `HU-TIC-007` (`RN-TIC-008`). | ⚠️ `[FALTA AGREGAR / POR DEFINIR]` En el sistema actual este botón aparecía en la cabecera de edición sin restringirse a `SOLICITADO`. Confirmar que en el nuevo sistema solo se muestre si el ticket está en `SOLICITADO` (igual que en la bandeja principal, según `RN-TIC-008`) o se gestione únicamente desde la bandeja (`HU-TIC-007`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - La grilla paginada, buscador y los 8 filtros multicriterio de la **Bandeja Principal de Tickets** (cubierto en `HU-TIC-001`).
> - El modal y vista de **Ficha Detallada del Ticket**, bitácora de comentarios de proceso y el muro de comentarios colaborativos con menciones `@usuario` (cubierto en `HU-TIC-003`).
> - Los modales y transiciones de **Triaje**: Aprobar individual/masivo, Rechazar y Asignar desde bandeja (cubierto en `HU-TIC-004`).
> - Los modales y transiciones de **Atención Técnica**: Atender (con tiempo estimado), Terminar atención (con tiempo dedicado), Observar y Cerrar/Atender (cubierto en `HU-TIC-005`).
> - Los modales de **Apelación de Rechazo y Apelación de Atención** (cubierto en `HU-TIC-006`).
> - La ejecución de la **Baja Lógica (`Borrar`) y la Exportación del Reporte de Tickets** (cubierto en `HU-TIC-007`).
> - El mantenimiento administrativo de los catálogos maestros de **Paneles, Módulos, Submódulos, Políticas de SLA, Estados, Naturalezas, Prioridades y Departamentos** (cubierto en `HU-TIC-011`, `HU-TIC-012` y `HU-TIC-013`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-TIC-001`** | **SLA de Primer Contacto y Asociación por Submódulo** | Todo submódulo tiene asociada una Política de SLA vigente. Al crearse un ticket, si el usuario creador no posee el permiso especial para seleccionar manualmente una política de SLA o no especifica una, el sistema asigna automáticamente por defecto la política base (`Nivel C`). | ⚠️ Confirmar si antes de caer en el valor por defecto `Nivel C`, el sistema debe heredar automáticamente la política de SLA que tiene configurada el `Submódulo` seleccionado en el catálogo maestro (`HU-TIC-011`). |
| **`RN-TIC-002`** | **Generación de Código Correlativo Diario de Ticket y Valores Iniciales de Apertura** | Al registrarse un nuevo ticket, el sistema genera de forma automática e inmutable el código único con formato `TYYYYMMDD-NNNNNN` (prefijo `T`, fecha del día en 8 dígitos, guion y correlativo diario de 6 dígitos con ceros a la izquierda, reiniciando en `000001` cada día calendario y contabilizando incluso registros dados de baja lógica para evitar colisiones). Además, registra al usuario autenticado como creador, asigna prioridad inicial `MEDIA`, departamento base y estado inicial `SOLICITADO` —salvo que un creador autorizado designe un especialista en `Usuario Asignado` al crear, en cuyo caso nace directamente en estado `ASIGNADO`—. | ✅ Validado en el catálogo oficial de reglas y en la operación del dominio. |
| **`RN-TIC-003`** | **Restricción de Naturaleza de Ticket según Permiso del Creador** | En el formulario de creación de tickets, la selección de la `Naturaleza` está condicionada a los permisos del usuario autenticado: si el usuario no cuenta con el permiso explícito para crear requerimientos, el selector restringe las opciones exclusivamente a la naturaleza `INCIDENCIA`. | ✅ Validado (`MSG-TIC-004`). |
| **`RN-TIC-004`** | **Dependencia Jerárquica Estricta en Cascada (`Panel` $\rightarrow$ `Módulo` $\rightarrow$ `Submódulo`)** | En el formulario de creación y edición de tickets, los selectores de clasificación operan en cascada estricta: la selección de un `Panel` limpia y recarga únicamente los `Módulos` activos pertenecientes a dicho panel ordenados por su secuencia configurada, y la selección de un `Módulo` limpia y recarga únicamente los `Submódulos` activos pertenecientes a dicho módulo. | ✅ Validado en las capturas de creación y edición. |
| **`RN-TIC-006`** | **Bloqueo de Edición General cuando el Ticket alcanza el Estado `ATENDIDO`** | Dentro de la máquina de estados de atención técnica y cierre, una vez que un ticket alcanza el estado `ATENDIDO`, la edición del formulario general del ticket (`Editar Ticket`) queda bloqueada. | ⚠️ Confirmar si además del estado `ATENDIDO`, la edición del formulario general también debe bloquearse cuando el ticket se encuentre en estado `CERRADO` (rechazado) o `ELIMINADO`, dejando habilitada en `CERRADO` únicamente la acción de `Apelar rechazo` (`HU-TIC-006`). |
| **`RN-TIC-011`** | **Registro Automático e Inmutabilidad del Log de Movimientos de Estado** | Cada vez que un ticket es creado o experimenta un cambio en su estado operativo, el sistema inserta de manera automática y atómica un registro en el Log de Movimientos asociando el ticket, el estado alcanzado (`SOLICITADO` o `ASIGNADO`), el usuario autenticado ejecutor y la estampa de fecha y hora exacta. | ✅ Validado. |
| **`RN-TIC-012`** | **Validación de Archivos Adjuntos y Asociación por Estado del Ticket** | Todo archivo cargado en la creación del ticket (máximo 5 archivos iniciales) o durante su edición se almacena en el repositorio de objetos cloud bajo el estado exacto en el que se encontraba o al que transitó el ticket y vinculado al usuario que lo subió. Solo se admiten archivos de imagen (`JPG`, `PNG`, `GIF`), comprimidos (`.zip`, `.rar`), documentos `PDF` y ofimática (`Word`, `Excel`, `PowerPoint`) con un peso máximo de **50 MB** por archivo. | ⚠️ Confirmar si el límite máximo de 5 archivos aplica por cada operación de carga o como tope acumulado en el formulario de edición. |
| **`RN-TIC-013`** | **Regla de Notificaciones Internas y Despacho de Correo con Dirección Alternativa** | Al crearse un ticket en estado `SOLICITADO`, el sistema notifica en la bandeja de notificaciones internas y por correo electrónico al equipo de usuarios con rol `Analista de Tickets`. Para el envío de correos, si el destinatario tiene habilitada la recepción de correos y configurada su dirección de correo secundaria/operativa, el despacho se dirige prioritariamente a dicha dirección secundaria; de lo contrario, utiliza su correo principal. | ⚠️ Confirmar si cuando un ticket se crea directamente en estado `ASIGNADO` (por haberse seleccionado `Usuario Asignado` al crear), además de o en lugar de notificar a los analistas, el sistema debe enviar notificación interna y correo directo al **Especialista de Soporte asignado**. |
| **`RN-GLO-001`** | **Consistencia y Trazabilidad de Estados Operativos** | Todo ticket nace y transita únicamente por estados válidos del catálogo oficial, garantizando trazabilidad completa entre el estado actual del ticket y su bitácora histórica de movimientos. | ✅ Validado. |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | El acceso a los formularios de creación y edición, así como la visibilidad de campos de control (`SLA`, `Usuario Asignado`) y opciones de `Naturaleza`, están gobernados por los roles y permisos activos del usuario autenticado provistos por el dominio transversal `usuarios`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**  
  - `MSG-TIC-002` *(En Creación)*: *"Ticket creado exitosamente con el código asignado. Se ha notificado al equipo de analistas de soporte."*  
  - `MSG-TIC-003` *(En Edición)*: *"Datos guardados correctamente. El estado del ticket y su historial de movimientos han sido actualizados."*
- **Mensaje de Confirmación (Modal):**  
  *(El guardado en **Crear Ticket** y **Editar Ticket** es directo tras validar los campos obligatorios; no requiere ventana modal intermedia de confirmación).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-TIC-001`: *"El primer contacto o atención inicial del ticket debe realizarse dentro del umbral definido en su política de SLA."*
  - `MSG-TIC-004`: *"No cuenta con permisos para registrar requerimientos; su perfil únicamente está habilitado para reportar incidencias."*
  - `MSG-TIC-005`: *"El archivo adjunto excede el tamaño máximo permitido de 50 MB o su formato no se encuentra entre los tipos autorizados (Imágenes, ZIP, RAR, PDF, Word, Excel, PowerPoint)."*
  - `MSG-TIC-006`: *"La transición de estado solicitada no es válida para el estado actual del ticket o su rol no cuenta con la autorización requerida."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `⚠️ [FALTA AGREGAR / POR DEFINIR]`: Definir mensaje de validación cuando el campo `Titulo` supere los 90 caracteres o cuando falte completar alguno de los campos obligatorios (`Naturaleza`, `Panel`, `Modulo`, `Submodulo`, `Titulo`, `Descripción`).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Pantalla `Crear Ticket` — Formulario de Apertura con Selectores en Cascada, SLA, Etiquetas y Cargador de Archivos
* **Archivo local:** [`assets/soporte_ticket_crear_ticket_ticketera.png`](assets/soporte_ticket_crear_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla **Tickets > Crear** (`Crear Ticket`) bajo el menú lateral **Soporte > Ticket** operada por el perfil `soporte3`. El formulario se organiza en una grilla de dos columnas con los siguientes controles:
  1. `Naturaleza*` (*Seleccione una opción*, obligatorio) y `Panel*` (*Seleccione una opción*, obligatorio).
  2. `Modulo*` (*Seleccione una opción*, obligatorio, dependiente de Panel) y `Submodulo*` (*Seleccione una opción*, obligatorio, dependiente de Módulo).
  3. `SLA` (*Seleccione una opción*, opcional) y `Usuario Asignado` (*Seleccione una opción*, opcional).
  4. `Titulo*` (obligatorio, con microtexto *"Breve resumen con un maximo de 90 caracteres."*) y `Descripción*` (obligatorio, con microtexto *"Descripción a detalle de la incidencia o requerimiento. Incluir ITEMPLAN, CODIGO SOLICITUD, ORDEN DE COMPRA, URL, ETC.."*).
  5. `Etiquetas` (con placeholder *"Agregar etiquetas"* y microtexto *"Escribe etiquetas y presiona enter para agregar. Ejemplo: "retireativo", "itemplan madre""*).
  6. Sección `Archivos adjuntos, (zip, rar, pdf, word, excel, jpg, png)` con el botón **Agregar archivos** y el microtexto *"Archivos permitidos: Imágenes (JPG, PNG, GIF), ZIP, RAR, PDF, Word (.doc, .docx) y Excel (.xls)."*.
  7. En el pie del formulario se ubican los tres botones de acción: **Crear**, **Crear y crear otro** y **Cancelar**.
* **Comportamiento esperado en el nuevo sistema:** Mantener la disposición funcional de dos columnas, la dependencia jerárquica en cascada (`RN-TIC-004`), la restricción de naturaleza por permiso (`RN-TIC-003`), la carga de hasta 5 archivos de hasta 50 MB en almacenamiento cloud (`RN-TIC-012`) y los tres botones de acción inferior.

### Referencia Visual 02: Pantalla `Editar Ticket` — Formulario Pre-cargado con Cascada Taxonómica y Bloques de Archivos Adjuntos
* **Archivo local:** [`assets/soporte_ticket_editar_ticket_ticketera.png`](assets/soporte_ticket_editar_ticket_ticketera.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla **Tickets > Editar** (`Editar Ticket`) con los datos de un ticket existente pre-cargados en pantalla: `Naturaleza*` = `INCIDENCIA`, `Panel*` = `BUCLE - PEXT`, `Modulo*` = `CERTIFICACION OBRA`, `Submodulo*` = `PROBLEMA CON WORKFLOW`, `SLA` = `Nivel C`, `Usuario Asignado` = *Seleccione una opción*, `Titulo*` = `MODIFICAR PO LICENCIA CON AUTORIZACION` y `Descripción*` = `Hola se requiere modificar las siguientes partidas en la PO licencia.`. En la parte inferior, bajo `Archivos adjuntos, (zip, rar, pdf, word, excel, jpg, png)` con los enlaces `Contraer todo` y `Expandir todo`, se visualizan los bloques expandibles `Archivo Adjunto` mostrando los archivos cargados (un archivo `.xlsx` de `9 KB` y un archivo `.png` de `90 KB`) con iconos para abrir en nueva pestaña, descargar, quitar o eliminar bloque, y la leyenda inferior `Tamaño maximo de archivo: 50 MB`. En la esquina superior derecha se observa el botón **Borrar**.
* **Comportamiento esperado en el nuevo sistema:** Pre-cargar correctamente los 3 niveles de la cascada taxonómica a partir del submódulo del ticket, preservar sus etiquetas y archivos adjuntos almacenados en cloud permitiendo su descarga segura y la adición de nuevos sustentos mientras el ticket no esté en estado `ATENDIDO` (`RN-TIC-006`).

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar prototipo To-Be en Figma si se requiere algún ajuste visual en el componente de carga múltiple de archivos o visualización de políticas SLA.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/panel/tickets/create` y `/panel/tickets/{record}/edit`  
- **Jira / Ticket Origen:** `HL-TIC-001 / HU-TIC-002`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/ticketera/registro_edicion_tickets.md`](../../02_contexto/flujos/ticketera/registro_edicion_tickets.md) (`FLUJO-TIC-SOP-REGISTRO`) y flujo de bandeja origen [`02_contexto/flujos/ticketera/bandeja_principal_tickets.md`](../../02_contexto/flujos/ticketera/bandeja_principal_tickets.md) (`FLUJO-TIC-SOP-BANDEJA`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_ticketera.csv`](../../02_contexto/matrices/matriz_ticketera.csv) (Fila 2, `HU-TIC-002`).  
- **Glosario de Dominio:** [`01_glosario/dominios/ticketera.md`](../../01_glosario/dominios/ticketera.md) y [`01_glosario/dominios/usuarios.md`](../../01_glosario/dominios/usuarios.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/ticketera.md`](../../01_glosario/reglas_negocio/ticketera.md) (`RN-TIC-001`, `RN-TIC-002`, `RN-TIC-003`, `RN-TIC-004`, `RN-TIC-006`, `RN-TIC-011`, `RN-TIC-012`, `RN-TIC-013`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`).
