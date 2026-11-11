---
id: HU-PAN-002
title: Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-GLO-002
status: Draft
priority: High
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

- **Código / ID de Historia:** `HU-PAN-002`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-001`: Consulta y Trazabilidad Histórica de Obras Madre).*
- **Título de la Historia:** Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias  
  *(✅ Título validado en Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre  
  *(✅ Módulo indicado en la consola operativa de gestión de despliegue).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea (Supervisor Técnico / Administrador)**: Para auditar el desglose completo de obras hijas subordinadas a cualquier obra madre a nivel nacional, revisando cantidades ejecutadas, costos unitarios, montos acumulados y evidencias documentales y fotográficas de campo.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para consultar el avance físico, el valor liquidado y las evidencias de campo de las obras hijas pertenecientes exclusivamente a las obras madre asignadas a su contrata.  
  - Como **Auditor de Procesos / Auditoría Externa**: Para verificar la conciliación entre el avance físico de obras hijas terminadas o certificadas y la certificación económica macro de la obra madre, accediendo a los sustentos técnicos en almacenamiento cloud sin facultades de alteración operativa.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Desplegar desde la bandeja principal de obras madre una vista modal interactiva con paginación interna de 10 registros por página que exhiba la relación jerárquica de todos los Itemplans Hijos asociados con sus cantidades terminadas, precios unitarios pactados, montos calculados y el acumulador consolidado dinámico (sumatoria de terminados o sumatoria de certificados cuando la totalidad de hijas estén certificadas), con la capacidad de abrir un visor secundario para inspeccionar y descargar individualmente los archivos de evidencia técnica y fotográfica de campo.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Garantizar la transparencia, integridad y trazabilidad técnica del despliegue de telecomunicaciones en AWS, permitiendo corroborar el sustento documental y físico de cada intervención en campo bajo una arquitectura estrictamente de solo lectura, paginación optimizada y cero impacto en datos históricos.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el modelo jerárquico de despliegue de PangeaCo, la Obra Madre (`Itemplan Madre`) agrupa administrativa, contractual y financieramente múltiples intervenciones físicas en terreno denominadas Itemplans Hijas (`Itemplan Hija`). Mientras que la obra madre gobierna la Orden de Compra y las Actas de Certificación, las obras hijas consolidan las partidas de trabajo realizadas (como tendido o cableado de edificios) y el sustento documental de las contratas. En la migración a AWS, se requiere disponer de una ventana modal de consulta desacoplada y de solo lectura que permita desglosar las obras hijas vinculadas a una obra madre y consultar sus evidencias de campo, incorporando paginación interna de 10 registros por página y un acumulador económico dinámico que refleje la sumatoria de terminados o certificados, prescindiendo por completo de los flujos transaccionales legacy de validación económica, aprobación de costos o carga de archivos.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra autenticado en la plataforma y visualiza los resultados en la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`). En la grilla tabular, ubica la obra madre a auditar y presiona el botón con icono de almacén/bodega en la columna de acciones (o hace clic sobre el número indicador de la columna de conteo de obras hijas).
- **Paso posterior en la operación (✅ Entregado):**  
  Tras revisar la lista de obras hijas o descargar las evidencias fotográficas deseadas, el usuario presiona el botón "Cerrar" (o el botón 'X' de cabecera) para retornar a la bandeja principal de obras madre (`HU-PAN-001`), o bien continúa con la auditoría de la obra madre abriendo otros modales de trazabilidad (log de estados `HU-PAN-003`, firmas de actas `HU-PAN-004` o log de órdenes de compra `HU-PAN-005`).
- **Premisa de Estado Operativo:**  
  La consulta jerárquica está habilitada para cualquier obra madre histórica sin importar su estado operativo (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`). Si la obra madre no posee obras hijas registradas, el modal se abre exhibiendo un mensaje informativo de lista vacía (`MSG-PAN-002`). La regla de segregación multitenant (`RN-GLO-002`) asegura que los usuarios de empresas colaboradoras solo puedan abrir y visualizar obras hijas pertenecientes a su propia contrata, mientras que los roles de supervisión (Gestor Pangea, Administrador y Auditor) tienen visibilidad nacional completa.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija "ITEMPLANS HIJAS" acompañada del código de la Obra Madre consultada en formato destacado (ej. `ItemPlan: M-EXT-24-12-001`). | ✅ Dato entregado. |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción (ícono 'X') | No | Ubicado en la esquina superior derecha de la cabecera. Cierra el modal y regresa a la grilla principal de obras madre. | ✅ Dato entregado. |
| **Grilla: Columna ITEMPLAN** | Texto alfanumérico | Solo lectura | Muestra el código identificador único de la obra hija (ej. `24-5521390639`, `24-5561791023`). | ✅ Dato entregado. |
| **Grilla: Columna FECHA REGISTRO** | Texto de fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la fecha y hora de creación o alta cronológica de la obra hija (ej. `2024-12-11 15:47:44`). | ✅ Dato entregado. |
| **Grilla: Columna ESTADO** | Etiqueta informativa (Badge) | Solo lectura | Exhibe el estado operativo del plan de la obra hija (ej. `TERMINADO`, `CERTIFICADO`, `EN OBRA`, `REGISTRADO`). | ✅ Dato entregado. |
| **Grilla: Columna CANTIDAD** | Texto numérico decimal | Solo lectura | Presenta la cantidad total de unidades de obra o metrado ejecutado en campo (ej. `8.00`, `66.00`, `16.00`, `30.00`, `11.00`). | ✅ Dato entregado. |
| **Grilla: Columna PRECIO** | Texto numérico monetario | Solo lectura | Exhibe la tarifa unitaria o preciario contractual pactado para la actividad (ej. `43.41`). | ✅ Dato entregado. |
| **Grilla: Columna MONTO** | Texto numérico monetario | Solo lectura | Muestra el importe económico total calculado para la obra hija (ej. `347.28`, `2865.06`, `694.56`, `1302.30`, `477.51`), correspondiente a la multiplicación de cantidad por precio unitario. | ✅ Dato entregado. |
| **Grilla: Columna Evidencia** | Botón interactivo con icono de documento | No aplica | Botón de acción por fila que abre la ventana modal secundaria con la galería de evidencias de campo del Itemplan Hijo correspondiente. | ✅ Dato entregado. |
| **Grilla: Paginación Interna del Modal** | Selector y controles de paginación tabular | No | Incorpora paginación interna en la tabla del modal configurada a **10 registros por página** para optimizar la visualización y rendimiento cuando la obra madre agrupa un volumen considerable de hijas (ej. `M-EXT-24-10-002` con 61 hijas), incluyendo selector de página y controles de avance/retroceso. | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Pie: Acumulador "TOTAL"** | Etiqueta de valor numérico monetario | Solo lectura | Muestra la sumatoria económica consolidada calculada dinámicamente: si existen obras hijas en estado `TERMINADO`, totaliza sus montos; si la totalidad de las obras hijas están en estado `CERTIFICADO`, totaliza los montos de todas las certificadas (ej. en la captura As-Is consolida `S/. 5,686.71` en lugar de `0.00`). | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Pie: Leyenda explicativa del Total** | Texto descriptivo secundario | Solo lectura | Microtexto aclaratorio dinámico ubicado junto al total: muestra *"Sumatoria de terminados"* cuando acumula obras terminadas, o *"Sumatoria de certificados"* cuando la totalidad de las hijas de la obra madre están en estado `CERTIFICADO` (`RN-PAN-002`). | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Cierra la ventana modal de Itemplans Hijas y devuelve el foco a la bandeja de origen. | ✅ Dato entregado. |
| **Modal Evidencias: Título** | Texto de cabecera | Solo lectura | Presenta el título "Evidencia" y el código del Itemplan Hijo seleccionado (ej. `ItemPlan: 24-5521390639`). | ✅ Dato entregado. |
| **Modal Evidencias: Botón "X"** | Botón de acción (ícono 'X') | No | Cierra el modal de evidencias manteniendo abierto el modal de Itemplans Hijas de fondo. | ✅ Dato entregado. |
| **Evidencias: Columna Correlativo (#)** | Texto numérico secuencial | Solo lectura | Número de orden del registro de evidencia cargado (1, 2, 3...). | ✅ Dato entregado. |
| **Evidencias: Columna Descarga** | Botón de acción con icono de descarga | No aplica | Genera un enlace temporal seguro hacia Cloud Storage (AWS S3) para descargar individualmente el archivo de sustento (`.pdf`, `.zip`, `.rar`, imágenes). Se preserva estrictamente la descarga unitaria. | ✅ Dato entregado (Aclarado por el analista funcional). |
| **Evidencias: Columna Fecha de registro** | Texto de fecha y hora | Solo lectura | Muestra el momento exacto en que el archivo fue cargado a la plataforma. | ✅ Dato entregado. |
| **Evidencias: Columna Fecha de actualizacion** | Texto de fecha y hora | Solo lectura | Exhibe la fecha de última actualización del registro documental. | ✅ Dato entregado. |
| **Evidencias: Columna Usuario** | Texto en mayúsculas | Solo lectura | Muestra el nombre y apellidos del usuario operativo que registró el archivo. | ✅ Dato entregado. |
| **Evidencias: Columna U. Validado** | Texto descriptivo | Solo lectura | Muestra el nombre del supervisor técnico que validó la evidencia. Si no fue validado, se visualiza vacío o guion. | ✅ Dato entregado. |
| **Evidencias: Columna F. Validado** | Texto de fecha y hora | Solo lectura | Exhibe la marca de tiempo en que se efectuó la validación técnica de la evidencia. | ✅ Dato entregado. |
| **Modal Evidencias: Botón "Cerrar"** | Botón secundario | No | Cierra el visor de evidencias y devuelve el foco al modal de Itemplans Hijas. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Componente uploader o dropzone para carga de nuevos archivos de evidencias (flujo operativo legacy excluido).
> - Botón interactivo de validación técnica de evidencias (`Validar`).
> - Botón y flujo transaccional de "Validar Costo" o generación de solicitudes de certificación de Orden de Compra desde el modal de hijas.
> - Creación, asociación o desvinculación manual de obras hijas respecto a su obra madre.
> - Modificación de metrados, cantidades, precios unitarios o estados de las obras hijas.
> - Descarga masiva en un único archivo comprimido (ZIP) de todas las evidencias de todas las hijas (confirmado por el analista funcional: se preserva única y exclusivamente la descarga unitaria de evidencias).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Todo registro desplegado en el modal de hijas corresponde estrictamente a obras vinculadas a la Obra Madre seleccionada (`M-EXT-YY-MM-XXX`). La cabecera expone de forma inequívoca el código de la madre rectora y no se admiten obras huérfanas ni desvinculadas. | ✅ Validado. |
| **`RN-PAN-002`** | **Certificación Económica Centralizada y Acumulador Dinámico** | El acumulador al pie del modal consolida dinámicamente la sumatoria de los montos de las obras hijas según su estado operativo:<br>1) Si existen obras hijas en estado `TERMINADO`, acumula la sumatoria de montos de dichas obras terminadas con la leyenda *"Sumatoria de terminados"*.<br>2) Cuando la totalidad de los Itemplans Hijos de la Obra Madre se encuentren en estado `CERTIFICADO`, el acumulador calcula y expone la sumatoria de todas las obras certificadas con la leyenda *"Sumatoria de certificados"*.<br>3) Si existen estados mixtos sin completar la totalidad en certificado ni registrar terminados, el acumulador expone `0.00`.<br>Las hijas aportan el desglose físico y valorizado unitario, pero la certificación económica global y las órdenes de compra se formalizan sobre la Obra Madre. | ✅ Validado (Regla formalizada con el analista funcional). |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | La apertura del modal de obras hijas, la paginación interna (10 registros por página), el cálculo del acumulador y la consulta o descarga unitaria de evidencias son operaciones 100% de solo lectura e idempotentes. Queda terminantemente prohibida cualquier modificación en base de datos o cambio de estado operativo al consultar. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), el sistema valida que la Obra Madre pertenezca a su contrata antes de desplegar las obras hijas y sus evidencias. Los usuarios con perfiles de supervisión (Gestor Pangea, Administrador, Auditoría) acceden al desglose completo sin restricción de empresa colaboradora. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de confirmación de guardado por ser una pantalla 100% de consulta y visualización de solo lectura).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica confirmaciones transaccionales en alcance de solo lectura).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-002`: *"La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."*
  - `MSG-PAN-004`: *"El archivo de evidencia solicitado no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud."*
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-PAN-007`: *"La obra hija seleccionada no registra archivos de evidencia técnica cargados."* (Mensaje informativo cuando se abre el modal de evidencias y la lista se encuentra vacía).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Modal de Itemplans Hijas de la Obra Madre
* **Archivo local:** [`assets/modal_itemplan_hijos_gestion_obra_madre_pangeaco.png`](assets/modal_itemplan_hijos_gestion_obra_madre_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la interfaz legacy en producción que exhibe la ventana modal "ITEMPLANS HIJAS" para el Itemplan Madre `M-EXT-24-12-001`. Se visualiza la cabecera degradada con el título y código de obra madre, el botón de cierre 'X', la tabla con 7 columnas estructuradas (`ITEMPLAN`, `FECHA REGISTRO`, `ESTADO`, `CANTIDAD`, `PRECIO`, `MONTO`, `Evidencia`), las 5 obras hijas listadas con estado `CERTIFICADO`, cantidades decimales, precios unitarios de 43.41, montos calculados y el botón con icono de documento para abrir las evidencias. Al pie se observa el acumulador que en el legacy mostraba `TOTAL : 0` con la leyenda `Sumatoria de terminados` por no considerar obras certificadas, y el botón `Cerrar`.
* **Comportamiento esperado en el nuevo sistema:** Implementar el modal en Angular 17+ con diseño responsivo, controles de paginación interna a **10 registros por página**, formato numérico monetario estandarizado y el cálculo dinámico del acumulador: al estar la totalidad de las hijas en estado `CERTIFICADO`, el nuevo sistema totalizará los montos de las obras certificadas (`S/. 5,686.71`) con la leyenda dinámicamente conmutada a *"Sumatoria de certificados"*, manteniendo la descarga estrictamente unitaria de evidencias.

### Referencia Visual 02: Bandeja Principal de Consulta de Obra Madre y Disparador de Hijas
* **Archivo local:** [`assets/listado_gestion_obra_madre_pangeaco.png`](assets/listado_gestion_obra_madre_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de la bandeja principal de Consulta Itemplan Madre que muestra en la columna `ACCIÓN` el icono de bodega/almacén utilizado como disparador para abrir el modal de Itemplans Hijas, y en la columna `ITEMPLAN HIJOS` el contador numérico de hijas asociadas a cada obra madre rectora.
* **Comportamiento esperado en el nuevo sistema:** Conservar la consistencia entre el conteo exhibido en la bandeja rectora y el número de registros cargados en la ventana modal subordinada.

### Referencia Visual 03: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar mockups To-Be en Figma que ilustren el diseño adaptativo del modal en Angular 17+ con los componentes oficiales del Design System corporativo, paginación a 10 registros por página y el visor integrado de evidencias fotográficas.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/itemplan-madre/consulta-madre`  
- **Jira / Ticket Origen:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 2, `HU-PAN-002`).  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).
