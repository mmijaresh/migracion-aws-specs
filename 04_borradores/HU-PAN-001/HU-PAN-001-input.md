---
id: HU-PAN-001
title: Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-GLO-001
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

- **Código / ID de Historia:** `HU-PAN-001`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-001`: Consulta y Trazabilidad Histórica de Obras Madre).*
- **Título de la Historia:** Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio  
  *(✅ Título validado en Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre  
  *(✅ Módulo indicado en la consola operativa de gestión de despliegue).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras Pangea (Administrador)**: Para supervisar la totalidad de las obras madre a nivel nacional, auditar su avance consolidado y acceder a sus expedientes históricos.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para consultar y dar seguimiento exclusivamente a las obras madre asignadas a su contrata, verificando órdenes de compra y actas.  
  - Como **Auditor de Procesos / Auditoría Externa**: Para revisar el cumplimiento de estados y conciliación económica a nivel nacional con visibilidad completa sobre todas las contratas sin segregación territorial ni facultades de alteración operativa.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Visualizar de forma centralizada una bandeja tabular de Obras Madre con soporte de paginación y búsqueda en tiempo real, aplicar filtros multicriterio (código de obra madre, proyecto, subproyecto y estados múltiples), disponer de herramientas de exportación multiformato (PDF, Excel, CSV, Copiar, Imprimir) y contar con disparadores de solo lectura para auditar hijas, logs de estado, firmas de actas y órdenes de compra.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Disponer de un punto de acceso unificado, performante y seguro para la auditoría técnica y financiera del histórico de despliegues de telecomunicaciones en AWS, garantizando cero alteración de datos y optimizando los tiempos de localización de información contractual y operativa.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el ecosistema de despliegue de telecomunicaciones de PangeaCo, la Obra Madre (`Itemplan Madre`) constituye la entidad financiera, contractual y administrativa central sobre la cual se registran las Órdenes de Compra y se formalizan las Actas de Certificación. Para la migración cloud hacia AWS, se requiere disponer de una bandeja de consulta desacoplada y 100% de solo lectura que permita consultar las obras madre registradas históricamente, filtrarlas de forma combinada y actuar como la consola rectora para acceder al desglose jerárquico de obras hijas y expedientes de auditoría, erradicando cualquier flujo de mutación o creación operativa.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión en la plataforma autenticado mediante sus credenciales institucionales y token de seguridad activo (`HU-USR-001`), y accede a través del menú de navegación: Menú Principal > Gestión de Obra Madre > Consulta Itemplan Madre.
- **Paso posterior en la operación (✅ Entregado):**  
  Desde la grilla de resultados, el usuario puede interactuar con las opciones de auditoría de cada fila para abrir el modal de desglose de Itemplans Hijas (`HU-PAN-002`), log de estados (`HU-PAN-003`), firmas de actas (`HU-PAN-004`), log de solicitudes de orden de compra (`HU-PAN-005`), descargar el documento PDF del acta oficial (`HU-PAN-006`) o exportar la información tabular a archivos descargables.
- **Premisa de Estado Operativo:**  
  La bandeja permite la consulta de obras históricas en cualquiera de sus estados (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`). Al ingresar a la pantalla, se precarga automáticamente el histórico completo de obras ordenado cronológicamente mediante paginación server-side. Los usuarios pertenecientes a una Empresa Colaboradora (`EECC`) únicamente visualizan las obras asociadas a su propia empresa colaboradora (`RN-GLO-002`), mientras que los perfiles Administrador, Gestor Pangea y Auditoría Externa tienen visibilidad nacional global sobre todas las contratas.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Búsqueda Rápida en Tabla** | Input de texto libre ("Buscar registros...") | No | Permite al usuario filtrar dinámicamente en tiempo real sobre los registros visibles en la grilla sin recargar la página. | ✅ Dato entregado. |
| **Botón Flotante "Filtrar"** | Botón interactivo (ícono de cuadrícula/filtro) | No | Despliega la ventana modal de filtros multicriterio. | ✅ Dato entregado. |
| **Selector "Visibilidad de Columna"** | Menú desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente columnas específicas de la grilla tabular según preferencia del usuario. | ✅ Dato entregado. |
| **Botón Exportar "PDF"** | Botón de acción | No | Genera y descarga un archivo PDF consolidado con los registros resultantes de la consulta. | ✅ Dato entregado. |
| **Botón Exportar "Excel"** | Botón de acción | No | Genera y descarga un archivo en formato Excel (XLSX) con las filas consultadas. | ✅ Dato entregado. |
| **Botón Exportar "CSV"** | Botón de acción | No | Descarga un archivo en texto delimitado por comas (CSV) con el resultado tabular. | ✅ Dato entregado. |
| **Botón "Copiar"** | Botón de acción | No | Copia al portapapeles del sistema operativo las filas visibles de la grilla para pegado rápido. | ✅ Dato entregado. |
| **Botón "Imprimir"** | Botón de acción | No | Abre el cuadro de diálogo nativo de impresión del navegador con el formato optimizado de la tabla. | ✅ Dato entregado. |
| **Modal: Código Itemplan** | Input de texto con autocompletado y búsqueda parcial | No | Permite ingresar el código de Obra Madre (ej. `M-EXT-24-12-001`) con soporte para búsqueda por coincidencia parcial y autocompletado libre, sin restricción de máscara fija. | ✅ Dato entregado. |
| **Modal: Selector Proyecto** | Lista desplegable (Dropdown / Select2) | No | Permite seleccionar un proyecto específico (ej. `PLAN 2024`). Al cambiar, actualiza automáticamente el catálogo dependiente de Subproyectos. | ✅ Dato entregado. |
| **Modal: Selector Subproyecto** | Lista desplegable dependiente | No | Permite seleccionar un subproyecto vinculado al proyecto elegido (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). Permanece deshabilitado o vacío si no hay proyecto seleccionado. | ✅ Dato entregado. |
| **Modal: Selector Estado Plan** | Lista de selección múltiple (Multi-select) | No | Permite seleccionar uno o múltiples estados de obra (ej. `REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`) para acotar la consulta. Si no se selecciona ninguno, la bandeja mantiene cargado el universo histórico completo de obras. | ✅ Dato entregado. |
| **Modal: Botón "Aceptar"** | Botón primario (Submit) | **Sí** | Aplica los filtros seleccionados, cierra la ventana modal y refresca la grilla tabular con las obras que cumplen las condiciones. | ✅ Dato entregado. |
| **Modal: Botón "Cerrar"** | Botón secundario | No | Cierra la ventana modal sin aplicar cambios a los filtros ni recargar la grilla actual. | ✅ Dato entregado. |
| **Grilla: Columna ACCIÓN** | Contenedor de iconos de acción | No aplica | Presenta por cada fila los accesos directos a visualizaciones de auditoría: Ver Log Obra Madre (lupa), Ver Itemplans Hijas (bodega/almacén), Ver Log Solicitudes OC (calculadora), Ver Log Aprobación de Acta (libro) y Descargar Acta Oficial (icono de descarga, activo solo si cuenta con acta). | ✅ Dato entregado. (Acciones estrictamente de solo lectura). |
| **Grilla: Columna ITEMPLAN MADRE** | Texto alfanumérico | Solo lectura | Muestra el código único oficial de la Obra Madre (ej. `M-EXT-24-12-001`). | ✅ Dato entregado. |
| **Grilla: Columna ITEMPLAN HIJOS** | Texto numérico / Etiqueta | Solo lectura | Exhibe el conteo total consolidado de obras hijas vinculadas a la obra madre (ej. `5`, `8`, `0`, `61`). | ✅ Dato entregado. |
| **Grilla: Columna ORDEN COMPRA** | Texto resaltado / Destacado | Solo lectura | Muestra el número de Orden de Compra asociada (ej. `9405698036`). Si no registra OC, se visualiza vacío o con guion. | ✅ Dato entregado. |
| **Grilla: Columna ESTADO OC** | Etiqueta informativa (Badge) | Solo lectura | Exhibe el estado operativo de la Orden de Compra (ej. `OC CERTIFICADA`, `OC ANULADA`). | ✅ Dato entregado. |
| **Grilla: Columna NOMBRE** | Texto descriptivo | Solo lectura | Muestra la denominación funcional de la obra (ej. `LIMPIEZA NOVIEMBRE`, `cableado edificios 2024`). | ✅ Dato entregado. |
| **Grilla: Columna PROYECTO** | Texto en mayúsculas | Solo lectura | Muestra el nombre del proyecto al que pertenece la obra (ej. `PLAN 2024`). | ✅ Dato entregado. |
| **Grilla: Columna SUB PROYECTO** | Texto en mayúsculas | Solo lectura | Muestra el subproyecto asignado (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). | ✅ Dato entregado. |
| **Grilla: Columna TIPO PRESUPUESTO**| Etiqueta / Texto en mayúsculas | Solo lectura | Identifica el esquema presupuestario asignado a la obra (`OPEX` o `CAPEX`). | ✅ Dato entregado. |
| **Grilla: Columna CANTIDAD** | Texto numérico entero | Solo lectura | Presenta la cantidad total consolidada de unidades de obra o actividades terminadas (ej. `167`, `3561`, `1871`, `4118`). | ✅ Dato entregado. |
| **Grilla: Columna MONTO** | Texto numérico monetario | Solo lectura | Exhibe el costo total estimado/liquidado en moneda nacional (ej. `S/. 5,686.71`, `S/. 155,017.11`). | ✅ Dato entregado. |
| **Grilla: Columna SOLICITUD** | Texto alfanumérico | Solo lectura | Muestra el identificador de la solicitud de orden de compra o pedido vinculada (ej. `OP-2024-12-00001`). | ✅ Dato entregado. |
| **Grilla: Columna PROVEEDOR** | Texto en mayúsculas | Solo lectura | Muestra la razón social o identificador de la empresa colaboradora (EECC) o contratista asignada (ej. `PANGEA`). | ✅ Dato entregado. |
| **Grilla: Columna Nombre Cliente** | Texto descriptivo | Solo lectura | Muestra la identificación comercial o nombre del cliente asociado a la intervención (ej. `LIMPIEZA NOVIEMBRE V1-1`). | ✅ Dato entregado. |
| **Grilla: Columna FECHA DE RECEPCIÓN** | Texto de fecha (`AAAA/MM/DD`) | Solo lectura | Fecha en la que la obra fue recepcionada administrativamente. | ✅ Dato entregado. |
| **Grilla: Agrupador / Columna FECHA REGISTRO** | Texto de fecha (`AAAA/MM/DD`) | Solo lectura | Agrupa o expone la fecha de alta cronológica de la obra madre en la plataforma. | ✅ Dato entregado. |
| **Paginación y Contador de Registros** | Selector y controles de paginación server-side | Solo lectura | Muestra el total de registros encontrados, selector de cantidad por página (10, 25, 50, 100) y controles de avance/retroceso. Tamaño de página configurado por defecto en 25 registros. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Acción o botón de "Registro / Alta de Itemplan Madre" (flujo de creación operativa).
> - Acción o modal de "Carga y Registro de Nuevas Actas" (flujo de mutación de actas).
> - Acción o modal de "Validación de Costo y Generación de Solicitudes OC" (flujo transaccional económico).
> - Acción o modal de "Cancelación de Itemplan con Carga de Archivos" (flujo de anulación de obras).
> - Acción o modal de "Edición de Órdenes de Compra y Partidas Adicionales".
> - El detalle interno y renderizado de los modales de auditoría (`HU-PAN-002` a `HU-PAN-006`): esta historia provee exclusivamente los botones disparadores en la columna de acción de la grilla principal.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Todo registro en la bandeja principal corresponde a una Obra Madre (`M-EXT-YY-MM-XXX`). La grilla expone el total de obras hijas asociadas y provee el disparador para acceder a su desglose jerárquico (`HU-PAN-002`) sin alterar la relación de integridad histórica. | ✅ Validado. |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | La información económica exhibida en las columnas Monto, Orden de Compra, Estado OC y Solicitud consolida los valores a nivel de la Obra Madre rectora, reflejando el estado contractual integral. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | Toda operación de carga inicial, búsqueda multicriterio, filtrado rápido, ordenamiento y paginación es 100% de solo lectura e idempotente. Queda terminantemente prohibida cualquier mutación en el repositorio de datos o cambio de estado al consultar. | ✅ Validado. |
| **`RN-GLO-001`** | **Transición Observable de Estados** | Los estados visualizados corresponden al ciclo de vida histórico (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`), presentándose como etiquetas informativas de solo lectura sin permitir transiciones manuales desde esta pantalla. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario autenticado pertenece a una Empresa Colaboradora (`EECC`), la bandeja debe aplicar un filtro obligatorio e inalterable mostrando única y exclusivamente las obras asociadas a su empresa colaboradora. Los roles corporativos y de control (Gestor Pangea, Administrador, Auditoría Interna y Auditoría Externa) cuentan con visibilidad nacional completa e irrestricta sobre todas las contratas. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de confirmación de guardado por ser una pantalla 100% de consulta y visualización de solo lectura).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica confirmaciones transaccionales en alcance de solo lectura).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-001`: *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."*
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-PAN-006`: *"La búsqueda sin filtros puede demorar unos segundos adicionales al paginar grandes volúmenes de datos históricos."* (Mensaje informativo de orientación en caso de alta latencia).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Principal de Consulta de Obras Madre y Filtros
* **Archivo local:** [`assets/listado_gestion_obra_madre_pangeaco.png`](assets/listado_gestion_obra_madre_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla de la interfaz legacy en producción que muestra la consola tabular de Consulta Itemplan Madre. Se visualiza la cabecera con el campo de búsqueda rápida (`Buscar registros...`), los botones de exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), el selector de visibilidad de columnas, la grilla con 16 columnas estructuradas, las filas con agrupador por fecha de registro, los botones de acción por fila (lupa para log de obra madre, bodega para hijas, calculadora para log OC, libro para firmas de acta y descarga de acta) y el botón flotante en la esquina inferior derecha para abrir el modal de filtros multicriterio.
* **Comportamiento esperado en el nuevo sistema:** Implementar la bandeja en Angular 17+ con paginación server-side, diseño responsivo, selector de visibilidad de columnas, exportación y apertura limpia de modales de auditoría, manteniendo fidelidad con la estructura de datos histórica.

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar mockups To-Be de Figma para el diseño adaptativo en Angular 17+ con componentes oficiales del Design System corporativo.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/itemplan-madre/consulta-madre`  
- **Jira / Ticket Origen:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 1, `HU-PAN-001`).  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).
