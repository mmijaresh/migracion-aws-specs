---
id: HU-PAN-013
title: Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-007
  - RN-PAN-019
  - RN-GLO-002
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra)  
> **Fecha de Traspaso:** 2026-11-13  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-013`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-003`: Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas).*
- **Título de la Historia:** Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre  
  *(✅ Título formalizado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión de Obra / Bandeja Validación de Obras  
  *(✅ Módulo indicado en la consola operativa de gestión de obras).*
- **Rol de Usuario (Como):**  
  - Como **Validador Técnico / Gestor Pangea**: Para consultar de manera centralizada la relación de obras hijas que se encuentran en etapa de pre-liquidación técnica, auditando el nivel de validación alcanzado (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`), verificando el monto total consolidado de sus órdenes de pedido activas, fiscalizando las alertas de quiebre histórico con sus motivos de rechazo y descargando de forma directa las evidencias de pruebas de estación y actas de obra custodiadas en almacenamiento cloud.  
  - Como **Empresa Colaboradora (EECC)**: Para supervisar el estado de validación técnica asignado a sus obras ejecutadas en pre-liquidación, identificando oportunamente aquellas con dictamen de rechazo o alerta de quiebre para conocer las razones históricas observadas, sin riesgo de alteración documental.  
  - Como **Auditor Técnico / Jefatura de Obra**: Para realizar la trazabilidad y fiscalización integral de los antecedentes de liquidación técnica, garantizando la inmutabilidad de los costos consolidados, la consistencia de los dictámenes por nivel y la custodia inalterable de los expedientes de pruebas y actas oficiales.  
  *(✅ Roles validados en la Matriz RACI y RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Disponer de una bandeja especializada de consulta histórica y auditoría operativa que liste de forma paginada y estructurada las obras en estado de pre-liquidación técnica, visibilizando la trazabilidad hacia su Obra Madre (`Itemplan Madre` e `IPM Nombre`), proyecto, subproyecto, empresa colaboradora (`EECC`), estado general de la obra, nivel de validación alcanzado (`Estado Nivel`), cálculo consolidado del costo total acumulado (`Total`) que sume las órdenes de pedido vigentes de Materiales (`MAT`) y Mano de Obra (`MO`) excluyendo estrictamente las órdenes anuladas o canceladas, indicador destacado de alerta de quiebre en la grilla con despliegue del motivo detallado del rechazo histórico, usuario responsable y fecha de ocurrencia, botones de acción para descarga directa de evidencias de pruebas de estación y actas oficiales desde almacenamiento cloud, accesos directos a los modales transversales de evidencias de campo y bitácora de situaciones, y enlace de acceso a la inspección de partidas y observaciones de bandeja; asegurando un entorno 100% de solo lectura e idempotente, y excluyendo de manera terminante cualquier botón o acción operativa legacy de validación de nivel, rechazo con retorno a obra, subida de archivos comprimidos, cargador de actas, registro de observaciones o modificación de cotizaciones.  
  *(✅ Elicitado a partir de la funcionalidad legacy y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Centralizar la supervisión y auditoría del proceso de validación técnica en una consola ágil, transparente e inmutable, permitiendo a los gestores y contratistas fiscalizar los niveles de aprobación y los incidentes de quiebre histórico sin generar escrituras secundarias ni mutaciones accidentales en la base de datos, garantizando la integridad de los costos reportados para la liquidación corporativa.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En los proyectos de infraestructura y telecomunicaciones de PangeaCo (redes FTTH y cableado de edificios), una vez concluida la ejecución física de tendido y empalme en campo (`En Obra`), la obra pasa a la etapa de pre-liquidación técnica (`Pre-Liquidado`). En esta etapa, el equipo de validación técnica y la supervisión auditan los expedientes de pruebas de reflectometría, los sustentos fotográficos y las cantidades ejecutadas para dictaminar la conformidad técnica a través de niveles de revisión (`Nivel 1` y `Nivel 2`) antes de emitir la liquidación definitiva y el cierre de obra (`Terminado`). En el sistema anterior (PHP CodeIgniter), esta bandeja presentaba una mezcla de visualización de datos con controles operativos de mutación: botones para aprobar el nivel técnico, botones para rechazar la obra provocando su retroceso operativo a `En Obra`, modales para registrar observaciones de bandeja, cargadores de archivos comprimidos para subir nuevas evidencias y casillas de validación manual. Para el nuevo sistema en AWS (Angular + Spring Boot), se desacopla y transforma en una consola especializada de consulta histórica y auditoría de solo lectura, permitiendo consultar el listado de obras pre-liquidadas, auditar el nivel técnico alcanzado, revisar las alertas de quiebre con su causal histórica, obtener las evidencias de pruebas y actas directamente desde almacenamiento cloud, y acceder a los modales de bitácora y evidencias, con absoluta idempotencia y cero efectos secundarios de escritura en la base de datos.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión con sus credenciales institucionales y accede desde el menú principal de navegación a través de la ruta funcional `Gestión de Obra > Bandeja Validación de Obras`, o navega desde la Bandeja Principal de Consulta de Itemplans (`HU-PAN-007`) tras identificar obras que requieren auditoría en su etapa de pre-liquidación.
- **Paso posterior en la operación (✅ Entregado):**  
  Desde la grilla de validación, el usuario inspecciona las filas de obras; ante un indicador de quiebre activo, posiciona el cursor o abre la alerta para conocer el motivo detallado del rechazo histórico, usuario y fecha. Para descargar los reportes de pruebas o actas, presiona los botones de descarga directa obteniendo los archivos desde almacenamiento cloud (AWS S3). Para auditar la cronología de eventos de campo, pulsa el botón de Bitácora de Situaciones (`HU-PAN-012`). Para revisar fotografías y sustentos documentales, pulsa el botón de Evidencia de Campo (`HU-PAN-010`). Para revisar el detalle de partidas con cantidades efectivas y no efectivas o leer las observaciones registradas, accede a la consulta especializada (`HU-PAN-014`). Si requiere exportar la información consolidada, hace clic en los botones de exportación a Excel, CSV o PDF.
- **Premisa de Estado Operativo:**  
  La bandeja expone exclusivamente las obras hijas que se encuentran en estado operativo de `Pre-Liquidado` en el repositorio histórico. Cada obra expone su nivel de revisión alcanzado (`PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO`). El acceso y la visibilidad de las obras están estrictamente sujetos al control de seguridad multitenant (`RN-GLO-002`): los usuarios de Empresa Colaboradora solo visualizan las obras asignadas a su contrata, mientras que los roles de supervisión centralizada y auditoría disponen de cobertura nacional. La totalidad de interacciones en la bandeja es estrictamente de solo lectura (`RN-PAN-005`), garantizando que la consulta no ejecute transiciones automáticas de estado ni mutaciones en el repositorio de datos.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_validacion_obras.md`](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera de Pantalla: "VALIDACIÓN"** | Título principal / Encabezado de sección | **Sí** | Despliega el título destacado "VALIDACIÓN" acompañado del ícono de tabla y la miga de pan contextual `Panel > Validación`. | ✅ Dato entregado. |
| **Buscador General Rápido** | Campo de texto con filtrado en tiempo real | No | Permite ingresar criterios libres de búsqueda para filtrar instantáneamente sobre los registros de la grilla (ej. código de obra, nombre de plan, contrata). | ✅ Dato entregado. |
| **Selector de Registros por Página** | Menú desplegable (Combobox) | **Sí** | Permite elegir la cantidad de obras a visualizar por bloque (10, 25, 50, 100 registros), actualizando la paginación de la tabla. | ✅ Dato entregado. |
| **Botonera de Exportación** | Grupo de botones de descarga | No | Provee opciones para exportar la grilla visible o filtrada a formatos estándar de reporte: `Excel`, `CSV` y `PDF`. | ✅ Dato entregado. |
| **Columna "Acción"** | Contenedor de botones de acción en fila | **Sí** | Agrupa de forma horizontal los controles de auditoría y descarga disponibles para cada obra: alerta de quiebre, descarga de pruebas, descarga de acta, botón de bitácora, botón de evidencias, botón de detalle de partidas y botón de observación. | ✅ Dato entregado. |
| **Acción: Alerta de Quiebre Histórico** | Ícono de alerta interactivo / Botón de advertencia | No | Se expone visiblemente (ícono de alerta/rayo destacado en color de advertencia) únicamente cuando la obra registra un quiebre técnico histórico (`RN-PAN-007`). Al posicionar el cursor sobre el ícono o pulsarlo, despliega un tooltip o cuadro informativo con el motivo del quiebre (ej. "El monto no coincide con la cantidad acordada, corregir"), el usuario responsable y la fecha del incidente. Si la obra no registra quiebre, este ícono no se muestra. | ✅ Dato entregado. |
| **Acción: Descargar Evidencia de Pruebas** | Botón de acción con ícono de descarga | No | Se activa cuando la obra cuenta con archivo PDF de pruebas de reflectometría o conectividad de estación custodiado en almacenamiento cloud. Al hacer clic, inicia la descarga directa del archivo hacia el navegador del usuario. Si no existe archivo registrado, el botón se oculta o se deshabilita. | ✅ Dato entregado. |
| **Acción: Descargar Acta de Obra** | Botón de acción con ícono de documento / descarga | No | Se expone cuando la obra cuenta con documento oficial de acta de culminación custodiado en almacenamiento cloud. Al pulsar sobre él, inicia la descarga directa del archivo hacia el navegador. Si la obra no cuenta con acta, el control no se muestra. | ✅ Dato entregado. |
| **Acción: Botón "Bitácora de Situaciones"** | Botón de acción con ícono de capas | **Sí** | Al hacer clic, abre el modal de consulta histórica "Bitácora de Situaciones" reutilizando el componente transversal (`HU-PAN-012`), mostrando la cronología de contingencias y reportes de campo de la obra con descarga de adjuntos. | ✅ Dato entregado. |
| **Acción: Botón "Evidencia de Campo"** | Botón de acción con ícono de verificación | **Sí** | Al hacer clic, abre el modal de auditoría de evidencias fotográficas y documentales de campo reutilizando el componente transversal de solo lectura (`HU-PAN-010`), mostrando usuario de carga, fecha y validaciones. | ✅ Dato entregado. |
| **Acción: Botón "Ver Detalle de Partidas"** | Botón de acción con ícono de ojo | **Sí** | Al hacer clic, abre el modal de Detalle General que expone el desglose de partidas por orden de pedido con sus cantidades efectivas y no efectivas (`HU-PAN-014`). | ✅ Dato entregado. |
| **Acción: Botón "Ver Observación"** | Botón de acción con ícono de búsqueda / nota | **Sí** | Al hacer clic, abre el modal de Observación en modalidad de solo lectura con el comentario técnico registrado en bandeja sobre la obra (`HU-PAN-014`). | ✅ Dato entregado. |
| **Columna "Itemplan"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código formal identificador de la obra hija (máscara de 13 caracteres, ej. `22-2130726983`). | ✅ Dato entregado. |
| **Columna "Item plan Madre"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código identificador de la Obra Madre rectora a la cual está vinculada la obra hija (`RN-PAN-001`, ej. `M-EXT-22-04-001`). Si no registra madre, expone un guion ('-'). | ✅ Dato entregado. |
| **Columna "Nombre Plan"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la denominación o nombre de la obra hija (ej. "LONDRES 166"). | ✅ Dato entregado. |
| **Columna "IPM Nombre"** | Columna tabular / Texto descriptivo | No | Muestra el nombre o denominación formal de la Obra Madre asociada. Si no está registrado, expone un guion ('-'). | ✅ Dato entregado. |
| **Columna "Subproyecto"** | Columna tabular / Texto descriptivo | **Sí** | Muestra el subproyecto técnico al que pertenece la obra (ej. "FTTH EDIFICIOS"). | ✅ Dato entregado. |
| **Columna "EECC"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la razón social o denominación de la Empresa Colaboradora responsable de los trabajos de la obra. | ✅ Dato entregado. |
| **Columna "Estado Obra"** | Columna tabular / Texto descriptivo | **Sí** | Muestra el estado operativo de la obra en el ciclo de vida (pre-configurado en `Pre-Liquidado` para esta bandeja). | ✅ Dato entregado. |
| **Columna "Estado Nivel"** | Columna tabular / Insignia visual (Badge) | **Sí** | Muestra el nivel de validación técnica alcanzado por la obra (`RN-PAN-007`): `PENDIENTE` (insignia neutra), `VALIDADO NIVEL 1` (insignia informativa), `VALIDADO NIVEL 2` (insignia de éxito) o `RECHAZADO` (insignia de advertencia/error). | ✅ Dato entregado. |
| **Columna "Total"** | Columna tabular / Métrica monetaria en Soles | **Sí** | Muestra el monto total consolidado de la obra en formato monetario (ej. "S/. 12,450.00"). Se calcula sumando los montos finales de las órdenes de pedido vigentes de Materiales (`MAT`) y Mano de Obra (`MO`), excluyendo estrictamente las órdenes en estado cancelado o anulado (`RN-PAN-006`). | ✅ Dato entregado. |
| **Paginador Numérico e Información de Registros** | Barra de control de paginación | **Sí** | Muestra el texto informativo de paginación ("Mostrando registros del X al Y de un total de Z registros") y los botones de navegación entre páginas (Primera, Anterior, Números de página, Siguiente, Última). | ✅ Dato entregado. |
| **Estado Vacío Informativo de la Bandeja** | Contenedor centrado con mensaje de aviso | No | Se despliega si la consulta no retorna registros para los filtros ingresados o si no existen obras en pre-liquidación (`MSG-PAN-019`). | ✅ Dato entregado. |
| **Control de Acceso Multitenant por Contrata (EECC)** | Validación transparente de seguridad | **Sí** | Restringe la visualización de obras en el backend según la empresa colaboradora a la que pertenece el usuario autenticado (`RN-GLO-002`). | ✅ Dato entregado. |
| **Inmutabilidad y Cero Efectos Secundarios** | Invariante de arquitectura de lectura | **Sí** | La consulta de la bandeja y la descarga de evidencias son estrictamente de solo lectura e idempotentes (`RN-PAN-005`), garantizando cero alteraciones de estado o registros secundarios en la base de datos. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Botón "Validar Itemplan" y modal de confirmación para ejecutar el pase operativo de nivel de validación (`Nivel 1` a `Nivel 2`).
> - Botón "Rechazar Itemplan", modal de captura de motivo de rechazo y acción operativa de retroceso de la obra al estado `En Obra`.
> - Botón "Cargar Acta" y formulario/cargador para subida de actas oficiales.
> - Formulario modal para registro o edición de observaciones técnicas en bandeja ("Aceptar" / guardado de texto), incluyendo el campo de texto editable `descripcion`.
> - Componente de carga de archivos (Dropzone / zona de arrastre) y botón "Guardar" para adjuntar nuevas evidencias fotográficas o comprimidas (`.zip`, `.rar`, `.pdf`, `.xls`).
> - Casillas interactivas de verificación o botones para validar individualmente archivos de evidencia.
> - Botón "Editar Cotización" y formulario para actualización o selección de kits de partidas de órdenes de pedido.
> - Modal de "Detalle General" de partidas por orden de pedido con cantidades efectivas y no efectivas, el cual está desacoplado y especificado formalmente en la historia hija `HU-PAN-014`.
> - Modal de lectura de "Observación" registrada en bandeja, el cual está desacoplado y especificado formalmente en la historia hija `HU-PAN-014`.
> - Efectos secundarios de escritura o actualización silenciosa de estados en la base de datos durante la consulta.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapear las reglas del catálogo `01_glosario/reglas_negocio/` y anotar lo que falta)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Todo Itemplan Hijo listado en la bandeja de validación expone explícitamente el código y nombre de su Obra Madre rectora, conservando el vínculo de trazabilidad técnica y presupuestaria. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La consulta de la bandeja de validación, la inspección de alertas de quiebre y la descarga de evidencias de pruebas o actas son 100% de solo lectura e idempotentes; bajo ninguna circunstancia deben disparar mutaciones de estado en la base de datos ni registros secundarios. | ✅ Validado. |
| **`RN-PAN-006`** | **Consolidación de Costo Total en Bandeja de Validación Excluyendo POs Canceladas** | El monto exhibido en la columna `Total` equivale a la suma de los montos finales de todas las Órdenes de Pedido de Materiales (`MAT`) y Mano de Obra (`MO`) asociadas a la obra hija, excluyendo estrictamente aquellas órdenes que se encuentren en estado cancelado o anulado. | ✅ Validado. |
| **`RN-PAN-007`** | **Clasificación de Estado de Nivel de Validación e Indicador de Quiebre** | El nivel de revisión técnica de la obra pre-liquidada se clasifica en `PENDIENTE`, `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2` o `RECHAZADO`. Cuando la obra presenta indicador de quiebre activo, se exhibe de forma visible la alerta junto con el motivo detallado del rechazo histórico, usuario responsable y fecha de registro. | ✅ Validado. |
| **`RN-PAN-019`** | **Consulta de Bandeja de Validación de Obras, Estados por Niveles y Alertas de Quiebre** | La bandeja de validación expone en modo de solo lectura las obras hijas en estado `Pre-Liquidado` con su jerarquía hacia Obra Madre, subproyecto, contrata (`EECC`), estado de obra, estado de nivel (`RN-PAN-007`), cálculo de costo total consolidado (`RN-PAN-006`), alerta de quiebre, botones de descarga directa de reportes de pruebas y actas desde almacenamiento cloud, y accesos de solo lectura a los modales transversales de evidencias (`HU-PAN-010`) y bitácora (`HU-PAN-012`), excluyendo toda acción de mutación legacy. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario pertenece a una Empresa Colaboradora, la consulta se filtra automáticamente para exhibir únicamente las obras pre-liquidadas asignadas a su empresa. Los roles centrales de supervisión y auditoría disponen de visibilidad integral. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** No aplica (la pantalla es una interfaz de visualización y consulta histórica de solo lectura que no efectúa transacciones de guardado ni mutaciones de datos).
- **Mensaje de Confirmación (Modal):** No aplica (operación de consulta y lectura directa sin efectos secundarios).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-019`: *"No se registran obras en proceso de validación técnica en el repositorio histórico."* (Estado vacío informativo cuando no existen obras pre-liquidadas que coincidan con la búsqueda).
  - `MSG-PAN-020`: *"El archivo de prueba técnica o acta de obra solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* (Notificación cuando el enlace de descarga directa en el almacenamiento cloud no se encuentra disponible o ha caducado).
  - `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."* (Notificación ante indisponibilidad de archivo al invocar descarga desde modal de evidencias o bitácora).
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* (Denegación por control de seguridad multitenant por contrata o rol insuficiente).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* (Alerta por degradación de conectividad o demora en respuesta del servidor).
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente. El catálogo oficial cubre la totalidad de eventos de visualización, estados vacíos y restricciones de seguridad.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja de Validación de Obras en Sistema Legacy As-Is
* **Archivo local:** [`assets/listado_bandeja_validacion_gestion_obra_pangeaco.png`](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista general de la Bandeja de Validación de Obras del sistema legacy. En la grilla tabular se aprecian las columnas operativas: `Acción` (conteniendo botones de validación, descarga de evidencia de pruebas, descarga de acta, bitácora de situaciones, rechazo, observación, evidencia fotográfica y ver detalle de partidas), `Itemplan`, `Item plan Madre`, `Nombre Plan`, `IPM Nombre`, `Subproyecto`, `EECC`, `Estado Obra`, `Estado Nivel` (mostrando valores como `VALIDADO NIVEL 1`, `VALIDADO NIVEL 2`, `RECHAZADO` y `PENDIENTE`) y `Total` (con la sumatoria monetaria de las órdenes de pedido). En la parte superior derecha se observan los botones de exportación a Excel, CSV y PDF, y en el pie la paginación con selector de registros.
* **Comportamiento esperado en el nuevo sistema:**  
  Migrar a una interfaz limpia, responsiva y moderna en Angular 17+ que conserve la estructura de columnas y el ordenamiento visual, manteniendo activos los accesos a descarga directa de pruebas/actas y apertura de modales de auditoría (`HU-PAN-010`, `HU-PAN-012`, `HU-PAN-014`), e integrando el ícono de alerta de quiebre destacado con tooltip explicativo, suprimiendo de forma terminante los botones y formularios operativos de mutación legacy (validar nivel, rechazar liquidación, cargar acta y editar observaciones).

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be del nuevo sistema si existen (Figma / PNG / JPG).

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getValidacionObraInter`  
- **Jira / Ticket Origen:** `HL-PAN-003 / REQ-PAN-013`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 14, `HU-PAN-013`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_validacion_obras.md`](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)

