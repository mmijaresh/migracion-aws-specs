---
id: HU-PAN-007
title: Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-007
  - RN-PAN-013
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra)  
> **Fecha de Traspaso:** 2026-11-11  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-007`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-002`: Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas).*
- **Título de la Historia:** Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio  
  *(✅ Título validado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan  
  *(✅ Módulo indicado en la consola operativa de gestión de obras).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea / Control de Despliegue**: Para buscar, explorar y filtrar el universo histórico de obras hijas (Itemplans), monitoreando su avance físico, su vinculación jerárquica con la Obra Madre y sus alertas de quiebre.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para consultar exclusivamente el portafolio de obras asignadas a su contrata, verificando el estado operativo y accediendo a la documentación de sustento.  
  - Como **Jefatura de Obra / Supervisión Técnica**: Para auditar la distribución de obras por proyecto, subproyecto y estado, accediendo de forma ágil a los expedientes técnicos y estaciones.  
  - Como **Auditor de Operaciones / Control Financiero**: Para validar la correspondencia unívoca entre cada Itemplan Hijo y su respectiva Obra Madre, fiscalizando la consistencia de los datos sin riesgo de alteración documental.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Disponer de una consola centralizada de consulta con grilla tabular de alto desempeño basada en paginación del lado del servidor (*Server-Side*), que permita buscar y filtrar de manera ágil el universo de obras hijas mediante criterios combinados (Código de Itemplan, Proyecto, Subproyecto dependiente y selección múltiple de Estados del Plan), visualizando el código de obra, su vinculación con la Obra Madre (código y nombre rector), nombre de la obra, subproyecto, cantidad planificada, contrata proveedora, insignia de estado y fecha de registro, contando con botones de acción de solo lectura para acceder a los modales de auditoría rápida (Log de Estados, Estaciones con órdenes de pedido y Evidencias de campo) y navegar hacia la vista de detalle individual con georreferenciación en mapa, aplicando controles estrictos de seguridad multitenant que aíslen la información por empresa colaboradora.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Proporcionar acceso inmediato, fluido y seguro a la información técnica y de despliegue de todas las obras del territorio nacional, eliminando demoras por carga masiva de datos en el navegador, asegurando cero efectos secundarios sobre la base de datos al operar en modalidad 100% de solo lectura y garantizando la total confidencialidad comercial entre contratas colaboradoras.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el modelo operativo de PangeaCo, las obras hijas (`Itemplan`) representan la unidad elemental de despliegue en campo (ej. el cableado vertical y horizontal de un edificio residencial o comercial). A diferencia de la Obra Madre, que gobierna los aspectos presupuestarios y de facturación macro ante el cliente, la obra hija concentra el detalle físico, las estaciones técnicas (Fibra Óptica), las órdenes de pedido de materiales y mano de obra con sus partidas baremadas, y las evidencias fotográficas de ejecución. Debido al gran volumen de obras registradas a lo largo de los años, los gestores de despliegue, supervisores y empresas colaboradoras requieren una bandeja de consulta altamente eficiente que soporte paginación en servidor, filtros multidimensionales y navegación ágil hacia los desgloses técnicos sin congelar la interfaz ni ejecutar mutaciones no deseadas. En la arquitectura AWS To-Be, esta pantalla se rediseña como la consola operativa principal de solo lectura para el seguimiento integral de obras hijas.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión en la plataforma web mediante sus credenciales corporativas (validando autenticación y perfil RBAC según `RN-GLO-002`). Desde el menú principal de navegación, selecciona la opción **Gestión de Obra** y hace clic en **Consulta de Itemplan**, o bien arriba a esta bandeja a través del hipervínculo de navegación jerárquica desde la grilla de obras hijas asociadas en la consulta de Obra Madre (`HU-PAN-002`).
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez localizada la obra hija en la grilla tabular, el usuario puede interactuar con los disparadores de acción de solo lectura disponibles en cada fila:  
  1. Pulsar **"Ingresar"** para abrir en una vista completa la Ficha Técnica, Última Bitácora y Mapa Georreferenciado (`HU-PAN-011`) con sus pestañas de ciclo de vida (`HU-PAN-012`).  
  2. Pulsar **"Ver Log"** para desplegar el modal de trazabilidad cronológica de transiciones de estado (`HU-PAN-008`).  
  3. Pulsar **"Ver Estaciones"** para inspeccionar las órdenes de pedido clasificadas en Materiales y Mano de Obra (`HU-PAN-009`).  
  4. Pulsar **"Evidencia"** para consultar y descargar los archivos de sustento registrados en el repositorio cloud (`HU-PAN-010`).
- **Premisa de Estado Operativo:**  
  La consulta opera de manera uniforme sobre obras en cualquier estado del ciclo de vida (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`). Toda obra hija expone obligatoriamente su vínculo con la Obra Madre (`RN-PAN-001`). Por política de gobernanza multitenant (`RN-GLO-002`), los usuarios pertenecientes a una Empresa Colaboradora solo visualizan las obras asignadas a su razón social, mientras que los perfiles centrales (Gestor Pangea, Supervisión y Auditoría) tienen visibilidad a nivel nacional. La bandeja opera bajo estricta inmutabilidad (`RN-PAN-005`), garantizando que la consulta y navegación no alteren los estados ni valores de la obra.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Buscador Rápido Global** | Campo de texto con ícono de lupa | No | Permite ingresar un texto libre para filtrar de forma dinámica sobre las columnas visibles de la grilla mediante consulta asíncrona al servidor. | ✅ Dato entregado. |
| **Selector de Registros por Página** | Lista desplegable (Select) | **Sí** | Opciones: `10`, `25`, `50`, `100` registros por página. Por defecto inicia en `10`. Al cambiar el valor, solicita al servidor el nuevo bloque de registros. | ✅ Dato entregado (`RN-GLO-001`). |
| **Botón "Filtrar" (Disparador Modal)** | Botón de acción con ícono de filtro | No | Ubicado en la barra de herramientas y en el menú de acceso rápido. Al pulsarlo, abre la ventana modal de filtrado multicriterio. | ✅ Dato entregado. |
| **Modal Filtro: Código Itemplan** | Campo de texto con máscara formateada | No | Permite ingresar el código de la obra hija con máscara de 13 caracteres (`99-9999999999`, ej. `24-0000000001`). Si no se completa el patrón o se deja vacío, no restringe por este criterio. | ✅ Dato entregado (`MSG-PAN-009`). |
| **Modal Filtro: Proyecto** | Selector desplegable con autocompletado | No | Lista los proyectos generales disponibles en el catálogo (ej. *Cableado de Edificios*). Al seleccionar un proyecto, actualiza en cascada las opciones del selector de Subproyecto. | ✅ Dato entregado. |
| **Modal Filtro: Subproyecto** | Selector desplegable dependiente | No | Lista los subproyectos asociados al proyecto seleccionado (ej. *FTTH Edificios*). Si no hay proyecto seleccionado, permanece deshabilitado o muestra opción general "Seleccionar". | ✅ Dato entregado. |
| **Modal Filtro: Estado Plan** | Selector de selección múltiple (Tag/Chips) | No | Permite seleccionar uno o varios estados del catálogo oficial (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, etc.) para filtrar simultáneamente. | ✅ Dato entregado. |
| **Modal Filtro: Botón Aceptar** | Botón Primario | **Sí** | Cierra la ventana modal, envía los parámetros seleccionados al servidor y recarga la grilla tabular posicionándose en la primera página. | ✅ Dato entregado. |
| **Modal Filtro: Botón Cerrar** | Botón Secundario | No | Cierra la ventana modal descartando los filtros no aplicados. | ✅ Dato entregado. |
| **Columna Acción: Botón "Ingresar"** | Botón de ícono (Ficha técnica) | **Sí** | Abre la vista completa de Ficha de Detalle Individual de Obra, Última Bitácora y Geolocalización en Mapa (`HU-PAN-011`). | ✅ Dato entregado. |
| **Columna Acción: Botón "Ver Log"** | Botón de ícono (Lupa / Historial) | **Sí** | Abre la ventana modal con la trazabilidad cronológica de transiciones de estados del Itemplan Hijo (`HU-PAN-008`). | ✅ Dato entregado. |
| **Columna Acción: Botón "Ver Estaciones"** | Botón de ícono (Almacén / Estación) | **Sí** | Abre la ventana modal de Estaciones de Fibra Óptica con paneles diferenciados de Órdenes de Pedido de Materiales y Mano de Obra (`HU-PAN-009`). | ✅ Dato entregado. |
| **Columna Acción: Botón "Evidencia"** | Botón de ícono (Check documental) | **Sí** | Abre la ventana modal para consultar metadatos y descargar archivos de sustento técnico de campo (`HU-PAN-010`). Visible en estados posteriores a diseño. | ✅ Dato entregado. |
| **Columna: ITEM PLAN** | Texto alfanumérico / Enlace | **Sí** | Código único de 13 caracteres de la Obra Hija (`YY-XXXXXXXXXX`). Si la obra registra un quiebre activo (`hasQuiebre`), antepone un ícono destacado de alerta (rayo rojo) con tooltip descriptivo del motivo (`RN-PAN-007`). | ✅ Dato entregado. |
| **Columna: ITEM PLAN(M)** | Texto alfanumérico | **Sí** | Código identificador de la Obra Madre asociada (`M-EXT-YY-MM-XXX`) que rige contractualmente sobre la obra hija (`RN-PAN-001`). | ✅ Dato entregado. |
| **Columna: NOMBRE PLAN(M)** | Texto libre | No | Denominación descriptiva de la Obra Madre rectora (ej. *cableado edificios 2024*). | ✅ Dato entregado. |
| **Columna: NOMBRE PLAN** | Texto libre | **Sí** | Denominación descriptiva de la Obra Hija (ej. *EDIFICIO RESIDENCIAL LOS ALMENDROS - BLOCK B*). | ✅ Dato entregado. |
| **Columna: SUBPROYECTO** | Texto libre | **Sí** | Nombre descriptivo del subproyecto de telecomunicaciones (ej. *FTTH EDIFICIOS*). | ✅ Dato entregado. |
| **Columna: CANTIDAD** | Valor numérico entero | No | Factor planificado de unidades o accesos proyectados en la intervención (ej. `48` departamentos). Muestra guion si no aplica. | ✅ Dato entregado. |
| **Columna: PROVEEDOR** | Texto libre | **Sí** | Razón social de la Empresa Colaboradora (EECC) o contrata asignada a la ejecución de la obra (ej. *COBRA PERU S.A.*). | ✅ Dato entregado. |
| **Columna: ESTADO** | Insignia visual (Badge de color) | **Sí** | Texto del estado operativo actual de la obra formateado con colores distintivos según la fase (ej. Azul para `REGISTRADO`, Amarillo para `EN OBRA`, Verde para `TERMINADO`, Púrpura para `CERTIFICADO`). | ✅ Dato entregado. |
| **Columna: FECHA REGISTRO** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | **Sí** | Estampa cronológica de creación inicial de la obra en la plataforma. Permite ordenamiento ascendente y descendente. | ✅ Dato entregado. |
| **Paginador y Resumen de Registros** | Texto informativo y botonera de navegación | **Sí** | Muestra el resumen cuantitativo: *"Mostrando registros del {inicio} al {fin} de un total de {total_filtrados} (de {total_general} registros)"*. Botones de navegación: Primera, Anterior, Números de página interactivos, Siguiente y Última. | ✅ Dato entregado (`RN-GLO-001`). |
| **Control de Acceso Multitenant (EECC)** | Validación de seguridad en sesión | **Sí** | Aplica filtro obligatorio automático en el servidor para que los usuarios con perfil de Empresa Colaboradora solo reciban registros asignados a su contrata (`RN-GLO-002`). | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Acciones transaccionales de creación, alta o importación masiva de nuevos Itemplans Hijos (funcionalidad operativa transaccional legacy excluida).
> - Botón y modal de "Cancelar Itemplan" con carga de sustento en archivo comprimido y selección de motivo de anulación (excluido por política estricta de solo lectura).
> - Botón y acción de "Mandar a diseño" con actualización directa sobre el estado del plan (excluido por política estricta de solo lectura).
> - Mecanismos de edición, reajuste o recálculo de partidas y materiales en Órdenes de Pedido (excluido por política estricta de solo lectura).
> - Contenido interno y comportamiento del modal de Log de Estados (corresponde a la historia especializada `HU-PAN-008`).
> - Contenido interno y desglose técnico-económico del modal de Estaciones y Detalle de PO (corresponde a la historia especializada `HU-PAN-009`).
> - Contenido interno y visor de descarga del modal de Evidencias de Campo (corresponde a la historia especializada `HU-PAN-010`).
> - Vista completa de Ficha Técnica, Última Bitácora y Mapa Interactivo con geolocalización (corresponde a la historia especializada `HU-PAN-011`).
> - Pestañas de ciclo de vida (`Licencia`, `En Obra`, `Liquidado`, `Terminado`) y Bitácora de Situaciones (corresponde a la historia especializada `HU-PAN-012`).
> - Exportación masiva de reportes a formatos externos (.xlsx, .csv) en background (requerimiento no contemplado en el MVP de consulta básica).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Todo Itemplan Hijo sólo existe vinculado contractualmente a su Itemplan Madre y debe exponer obligatoriamente en la grilla las columnas `ITEM PLAN(M)` y `NOMBRE PLAN(M)` para garantizar la trazabilidad macro. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | Toda operación de búsqueda, aplicación de filtros y apertura de modales o vistas es 100% idempotente y de solo lectura; bajo ninguna circunstancia debe disparar transiciones de estado ni escrituras en la base de datos. | ✅ Validado. |
| **`RN-PAN-007`** | **Clasificación de Estado de Validación e Indicador de Quiebre** | Cuando un Itemplan Hijo registra un quiebre técnico activo en su validación histórica, la columna del código de obra antepone un ícono destacado de alerta que exhibe en un tooltip contextual el motivo del quiebre y las observaciones registradas. | ✅ Validado. |
| **`RN-PAN-013`** | **Consulta Paginada Server-Side y Filtrado Multicriterio** | La bandeja opera mediante paginación del lado del servidor (*Server-Side*). El servidor procesa los parámetros de página, tamaño de bloque, ordenamiento y filtros combinados (Itemplan con máscara, Proyecto, Subproyecto dependiente y Estados múltiples), retornando el subconjunto de datos y los totales generales (`recordsTotal` y `recordsFiltered`). | ✅ Validado. |
| **`RN-GLO-001`** | **Paginación y Carga Eficiente de Datos en Grillas Tabulares** | La tabla soporta bloques de 10, 25, 50 y 100 registros, ofreciendo navegación fluida sin recarga de pantalla completa y mostrando el resumen cuantitativo de registros coincidentes. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario autenticado pertenece a una Empresa Colaboradora (EECC), el sistema restringe estrictamente la consulta a las obras hijas asignadas a su empresa. Los roles centrales de Pangea y auditoría acceden a nivel nacional. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica directamente para la bandeja de consulta (la carga fluida de datos en la grilla constituye la respuesta positiva natural).
- **Mensaje de Confirmación (Modal):** No aplica (la operación es de solo lectura y no ejecuta mutaciones ni transiciones).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."* (Desplegado en el cuerpo de la grilla tabular cuando la consulta no arroja coincidencias).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* (Notificación de advertencia ante degradación de conectividad o sobrecarga de red).
  - `MSG-PAN-009`: *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."* (Alerta de validación en el campo de texto del modal de filtrado si se ingresa un código incompleto).
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar obras de la empresa colaboradora seleccionada."* (Denegación por control de seguridad multitenant si se intenta forzar un acceso no autorizado).
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente. El catálogo cubre satisfactoriamente la totalidad de eventos de búsqueda vacía, timeout y restricciones de seguridad.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Principal de Consulta de Itemplan en Sistema Legacy
* **Archivo local:** [`assets/listado_gestion_obra_pangeaco.png`](assets/listado_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista panorámica de la consola principal de Consulta de Itemplan. Exhibe la barra de migas de pan, la botonera de utilidades, el mensaje contextual sobre el uso del botón de filtrado y la grilla tabular principal con las columnas de acción (`Ingresar a Detalle`, `Ver Log`, `Ver Estaciones`, `Evidencia`), `ITEM PLAN` (con alerta de quiebre cuando aplica), `ITEM PLAN(M)`, `NOMBRE PLAN(M)`, `NOMBRE PLAN`, `SUBPROYECTO`, `CANTIDAD`, `PROVEEDOR`, `ESTADO` (con insignias de color) y `FECHA REGISTRO`.
* **Comportamiento esperado en el nuevo sistema:**  
  Migrar a una interfaz moderna en Angular 17+ con Angular Material / PrimeNG, conservando la disposición intuitiva de columnas, mejorando el contraste visual de las insignias de estado y excluyendo permanentemente cualquier botón de mutación legacy (como cancelación o pase a diseño).

### Referencia Visual 02: Modal de Trazabilidad y Acceso a Modales Complementarios
* **Archivo local:** [`assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png`](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal que ilustra la invocación contextual desde la columna de acciones de la bandeja tabular (`HU-PAN-007`). Al presionar el botón correspondiente, se superpone la ventana modal para consultar el historial cronológico de transiciones (`HU-PAN-008`), manteniendo al usuario anclado en la consola de búsqueda sin perder la paginación ni los filtros aplicados.
* **Comportamiento esperado en el nuevo sistema:**  
  Garantizar que la apertura y cierre de modales de auditoría rápida ocurra de forma asíncrona y fluida sobre la misma pantalla de consulta sin provocar recargas completas ni pérdidas del estado de paginación o filtros previamente configurados.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be de alta fidelidad en Figma o capturas de prototipos si estuviesen definidos por el equipo de UX/UI.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getConsulta`  
- **Jira / Ticket Origen:** `HL-PAN-002 / REQ-PAN-007`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 8, `HU-PAN-007`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_hija.md`](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)  

