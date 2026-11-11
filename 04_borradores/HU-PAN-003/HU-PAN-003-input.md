---
id: HU-PAN-003
title: Trazabilidad Histórica de Transición de Estados de Obra Madre
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra Madre)  
> **Fecha de Traspaso:** 2026-11-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-003`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-001`: Consulta y Trazabilidad Histórica de Obras Madre).*
- **Título de la Historia:** Trazabilidad Histórica de Transición de Estados de Obra Madre  
  *(✅ Título validado en Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre  
  *(✅ Módulo indicado en la consola operativa de gestión de despliegue).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea (Supervisor Técnico / Administrador)**: Para inspeccionar la línea de tiempo inmutable y la cronología completa de cambios de estado experimentados por cualquier obra madre a nivel nacional, auditando qué usuario autorizó o registró cada transición, en qué fecha y hora exacta, y revisando los motivos o comentarios consignados.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para auditar el historial de estados de las obras madre asignadas a su contrata, verificando cuándo pasaron a liquidado, terminado, en certificación o certificado, y corroborar las observaciones registradas por la supervisión técnica.  
  - Como **Auditor de Procesos / Auditoría Externa**: Para verificar la legalidad y cumplimiento del ciclo de vida de la obra madre, confirmando la secuencia estricta de transiciones, la no existencia de saltos arbitrarios o no autorizados, y analizando los motivos de cancelación u observaciones críticas con fines de cumplimiento y rendición de cuentas, sin facultades de alteración operativa.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Desplegar desde la bandeja principal de obras madre una vista modal interactiva e inmutable que exhiba la relación cronológica completa de todas las transiciones de estado de la Obra Madre seleccionada en orden cronológico ascendente (desde el estado inicial REGISTRADO hasta el actual), identificando el estado alcanzado, la fecha y hora de registro, el nombre completo del usuario responsable, el motivo de la transición (estandarizado con guion '-' cuando no aplique causal formal) y los comentarios u observaciones detalladas asociadas, disponiendo de paginación ligera de 10 registros por página y un mecanismo de cierre rápido para retornar a la bandeja de origen.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Garantizar la trazabilidad forense, gobernanza y transparencia total del ciclo de vida de despliegue de telecomunicaciones en AWS, proporcionando evidencia inmutable del responsable y momento exacto de cada cambio operativo bajo una arquitectura de solo lectura, previniendo manipulaciones indebidas y facilitando auditorías internas y regulatorias.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el modelo operativo de despliegue de telecomunicaciones de PangeaCo, cada Obra Madre atraviesa un ciclo de vida compuesto por múltiples estados sucesivos (desde su registro inicial, pasando por su liquidación física, terminación técnica, circuito de firmas del acta de certificación, hasta su certificación final o eventual cancelación administrativa). Para fines de control de gestión, auditoría interna y resolución de controversias contractuales con las contratas, es indispensable contar con una bitácora histórica e inalterable que registre cada evento de cambio de estado. En la migración a AWS, esta funcionalidad se concibe como una ventana modal desacoplada de solo lectura, que permite a los supervisores y auditores consultar en segundos la línea de tiempo histórica de cualquier obra madre, identificando con precisión cronológica al autor y las razones de cada transición sin riesgo alguno de alteración de registros pasados.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra autenticado en la plataforma y visualiza los resultados en la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`). En la grilla tabular, localiza la obra madre a auditar y presiona el botón de acción con icono de lupa ("Ver log item madre") ubicado en la columna de acciones de la fila correspondiente.
- **Paso posterior en la operación (✅ Entregado):**  
  Tras revisar la línea de tiempo de transiciones, usuarios y comentarios, el usuario presiona el botón "Cerrar" (o el icono 'X' de cabecera) para cerrar la ventana modal y retornar a la bandeja principal de obras madre (`HU-PAN-001`), o bien continúa con la auditoría de la misma obra madre abriendo otros modales de trazabilidad (desglose de hijas `HU-PAN-002`, firmas de actas `HU-PAN-004` o historial de órdenes de compra `HU-PAN-005`).
- **Premisa de Estado Operativo:**  
  La consulta del log de estados está habilitada para cualquier obra madre histórica sin importar su estado operativo actual (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO` o `CANCELADO`). Si por inconsistencia de datos la obra madre no registra eventos en la bitácora, el modal se abre exhibiendo un mensaje informativo de lista vacía (`MSG-PAN-008`). La regla de segregación multitenant (`RN-GLO-002`) asegura que los usuarios de empresas colaboradoras solo puedan abrir y visualizar el historial de obras madre asignadas a su propia contrata, mientras que los roles de supervisión (Gestor Pangea, Administrador y Auditor) tienen visibilidad nacional completa.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Bandeja: Botón "Ver log item madre"** | Botón de acción (ícono de lupa) | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-001`). Al pulsarlo, solicita los registros históricos y abre la ventana modal de log de estados. | ✅ Dato entregado. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija "LOG DE ESTADOS" en tipografía destacada centrada. | ✅ Dato entregado. |
| **Cabecera: Subtítulo con Código de Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo "ItemPlan: " seguido del código identificador de la Obra Madre consultada (ej. `ItemPlan: M-EXT-24-10-002`). | ✅ Dato entregado. |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción (ícono 'X') | No | Ubicado en la esquina superior derecha de la cabecera. Cierra el modal y regresa el foco a la bandeja principal de obras madre. | ✅ Dato entregado. |
| **Grilla: Columna ESTADO** | Etiqueta informativa (Badge) | Solo lectura | Muestra la denominación textual del estado operativo alcanzado por la obra madre en cada evento histórico (ej. `REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`, `CANCELADO`). | ✅ Dato entregado. |
| **Grilla: Columna FECHA** | Texto de fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la marca temporal exacta en que se registró la transición de estado en el sistema (ej. `2025-04-01 16:53:55`, `2025-03-31 14:53:11`). | ✅ Dato entregado. |
| **Grilla: Columna USUARIO** | Texto en mayúsculas | Solo lectura | Muestra el nombre y apellidos completos del usuario operativo, supervisor o administrador que efectuó la transición o cambio de estado (ej. `JORGE VASQUEZ`, `ALONSO CORNELIO FUENTES`, `FERNANDO LOZADA`, `PERCY JOSIAS RAMOS`). | ✅ Dato entregado. |
| **Grilla: Columna MOTIVO** | Texto descriptivo | Solo lectura | Muestra el motivo o causal específico del cambio de estado cuando aplica (ej. motivos de cancelación o devolución). En el sistema legacy se presentaba vacía para transiciones regulares; en el nuevo sistema se estandariza mostrando un guion (`-`) cuando no aplique un motivo formal para mantener la consistencia y uniformidad visual de la grilla. | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Grilla: Columna COMENTARIO** | Texto descriptivo / Observaciones | Solo lectura | Exhibe el comentario, detalle u observación libre ingresada por el usuario durante la transición (ej. `"CANCELADO A SOLICITUD DE OWEN POR Jenny Guerrero Ynga"`). Si no se ingresó comentario, se visualiza celda vacía o guion. | ✅ Dato entregado. |
| **Grilla: Ordenamiento Cronológico** | Mecanismo de presentación | Solo lectura | Las transiciones se presentan ordenadas cronológicamente de forma ascendente (desde el estado inicial `REGISTRADO` hasta el estado más reciente) para facilitar la lectura secuencial de la historia y evolución del ciclo de vida de la obra madre. | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Grilla: Paginación Interna del Modal** | Selector y controles de paginación tabular | No | Incorpora paginación ligera en la tabla del modal configurada a **10 registros por página**, incluyendo selector de página y controles de avance/retroceso para optimizar la visualización y rendimiento cuando existan múltiples transiciones de estado históricas. | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Ubicado al pie del modal. Cierra la ventana y devuelve el foco a la bandeja de obras madre de origen. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Formulario o controles para forzar cambios manuales de estado de la obra madre.
> - Edición, modificación o eliminación de registros históricos de transiciones pasadas (el log es 100% inmutable).
> - Campos o modales para agregar comentarios, observaciones o bitácoras extemporáneas sobre transiciones ya ejecutadas.
> - Flujos transaccionales de cancelación o reactivación de obras madre desde el modal de log de estados.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | El log de estados audita exclusivamente el ciclo de vida macro de la entidad Obra Madre (`M-EXT-YY-MM-XXX`). La cabecera expone de forma inequívoca el código de la madre rectora y no mezcla eventos de obras hijas ni de otros dominios. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | La apertura del modal de log de estados, el desplazamiento por las transiciones y el cierre de la ventana son operaciones 100% de solo lectura e idempotentes. Queda terminantemente prohibida cualquier mutación o efecto secundario en base de datos al consultar. | ✅ Validado. |
| **`RN-GLO-001`** | **Secuencia Obligatoria de Estados del Itemplan** | Las transiciones expuestas en la bitácora deben reflejar la progresión cronológica del ciclo de vida oficial: `REGISTRADO` $\rightarrow$ `LIQUIDADO` $\rightarrow$ `TERMINADO` $\rightarrow$ `EN CERTIFICACIÓN` $\rightarrow$ `CERTIFICADO` (o `CANCELADO` cuando aplique). El log permite evidenciar la conformidad o quiebre de la secuencia operativa. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el sistema valida que la Obra Madre pertenezca a su contrata antes de desplegar el log de estados. Los usuarios con perfiles de supervisión (Gestor Pangea, Administrador, Auditoría) acceden al historial de cualquier obra madre a nivel nacional. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de confirmación de guardado por ser una pantalla 100% de consulta y visualización de solo lectura).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica confirmaciones transaccionales en alcance de solo lectura).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-PAN-008`: *"La Obra Madre seleccionada no registra transiciones de estado en la bitácora histórica."* (Mensaje informativo cuando se abre el modal y la lista de estados se encuentra vacía).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal As-Is de Log de Estados de Obra Madre
* **Archivo local:** [`assets/modal_log_estados_gestion_obra_madre_pangeaco.png`](assets/modal_log_estados_gestion_obra_madre_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la interfaz legacy en producción que exhibe la ventana modal "LOG DE ESTADOS" para la Obra Madre consultada. Se visualiza la cabecera degradada con el título y código de obra madre, el botón de cierre 'X', la tabla con 5 columnas estructuradas (`ESTADO`, `FECHA`, `USUARIO`, `MOTIVO`, `COMENTARIO`), los estados históricos listados con marcas de tiempo cronológicas, nombres de usuario en mayúsculas, columna de motivo y observaciones registradas, finalizando con el botón `Cerrar` al pie.
* **Comportamiento esperado en el nuevo sistema:** Implementar el modal en Angular 17+ con diseño responsivo, controles de paginación ligera a **10 registros por página**, orden cronológico ascendente por defecto (desde el estado inicial `REGISTRADO` hasta el actual), estandarización de celdas sin motivo formal mediante un guion (`-`) e insignias de estado acordes al Design System corporativo, garantizando una visualización limpia e inmutable de la auditoría histórica.

### Referencia Visual 02: Bandeja Principal de Consulta de Obra Madre y Disparador de Log de Estados
* **Archivo local:** [`assets/listado_gestion_obra_madre_pangeaco.png`](assets/listado_gestion_obra_madre_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de la bandeja principal de Consulta Itemplan Madre que muestra en la columna `ACCIÓN` el icono de lupa ("Ver log item madre") utilizado como disparador para abrir la ventana modal de log de estados de la fila seleccionada.
* **Comportamiento esperado en el nuevo sistema:** Conservar el disparador visual mediante un botón accesible e intuitivo en la columna de acciones de la bandeja rectora.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar mockups To-Be en Figma que ilustren el diseño adaptativo del modal en Angular 17+ con los componentes oficiales del Design System corporativo y la línea de tiempo o grilla de auditoría.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/itemplan-madre/consulta-madre`  
- **Jira / Ticket Origen:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 3, `HU-PAN-003`).  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).

