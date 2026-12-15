---
id: HU-PAN-005
title: "Especificación Funcional: Historial de Solicitudes y Certificaciones de Órdenes de Compra"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-010
  - RN-GLO-002
  - RN-GLO-004
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-005 -- Especificación Funcional: Historial de Solicitudes y Certificaciones de Órdenes de Compra

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-005`
* **Título:** Historial de Solicitudes y Certificaciones de Órdenes de Compra
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre
* **Prioridad:** Media
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre)
* **Flujo Oficial Asociado:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-06 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-005-input.md`, consolidando la matriz de 25 controles del modal "LOG SOLICITUD OC", las 10 columnas financieras e imputaciones OPEX/CAPEX (`RN-PAN-010`), el filtro de certificación con firma completa (`RN-PAN-008`), las herramientas de exportación multiformato y el mensaje oficial de lista vacía `MSG-PAN-006`. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor Administrativo / Control Financiero:** Para consultar la bitácora cronológica, imputaciones presupuestarias y el estado de atención de las solicitudes de orden de compra asociadas a una Obra Madre a nivel nacional.
  * **Jefatura de Obra / Gerencia:** Para fiscalizar los montos comprometidos, fechas de validación y códigos de certificación económica emitidos antes de proceder con el cierre de proyectos o liquidaciones contractuales.
  * **Gestor de Empresa Colaboradora (EECC):** Para verificar el seguimiento y estatus de las solicitudes de orden de compra (creación, edición y certificación) correspondientes a las obras asignadas a su contrata.
  * **Auditor Financiero / Auditoría Interna:** Para inspeccionar la inmutabilidad de los registros financieros, validando la correlación entre solicitudes, imputaciones contables (Centro de Costos, Cuenta Contable, Área Funcional) y los códigos de certificación registrados.
* **Quiero:** Desplegar desde la bandeja principal de obras madre (`HU-PAN-001`) una ventana modal interactiva e inmutable titulada **"LOG SOLICITUD OC"** que exhiba la relación cronológica de todas las solicitudes de Orden de Compra emitidas para la Obra Madre seleccionada, detallando el código unívoco de solicitud, el tipo de transacción financiera (`CREACION`, `EDICION`, `CERTIFICACION`, `ANULACION`), el estado de atención, las marcas temporales de registro y validación, la estructura de imputación contable (`CECO`, `CUENTA`, `AREA FUNCIONAL`), el monto económico valorizado y el código de certificación emitido por el sistema central, contando con búsqueda en tiempo real, selector de visibilidad de columnas, ordenamiento tabular, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y paginación interna.
* **Para:** Proporcionar máxima transparencia, gobernanza y trazabilidad forense al ciclo financiero y presupuestario de las obras en AWS, verificando los montos solicitados y los códigos de certificación asociados bajo una arquitectura 100% de solo lectura que previene alteraciones operativas accidentales y optimiza los tiempos de auditoría contable.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor Administrativo / Control Financiero** | Nacional (todas las Obras Madre) | Abrir modal "LOG SOLICITUD OC", buscar, ordenar, ocultar/mostrar columnas, paginar y exportar (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`). | Solo lectura; sin facultades para generar, editar, validar ni anular solicitudes OC. |
| **Jefatura de Obra / Gerencia** | Nacional (todas las Obras Madre) | Fiscalizar montos valorizados, fechas de validación y códigos de certificación económica y exportar reportes. | Solo lectura estricta en esta consola histórica. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre Obras Madre asignadas a su contrata (`RN-GLO-002`) | Verificar el estatus de solicitudes de creación, edición y certificación de sus obras y exportar la bitácora. | Acceso denegado sobre obras madre de otras contratas (`MSG-ERR-001`). |
| **Auditor Financiero / Auditoría Interna** | Nacional (todas las contratas) | Inspección forense de imputaciones contables (`CECO`, `CUENTA`, `AREA FUNCIONAL`), montos y códigos de certificación. | Cero facultades de mutación operativa o carga documental. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En el modelo operativo de PangeaCo, las Órdenes de Compra (OC) y sus certificaciones financieras no se gestionan de forma fragmentada por cada obra hija, sino que se centralizan económicamente sobre la Obra Madre (`Itemplan Madre`, regla `RN-PAN-002`). Durante el ciclo de vida de una Obra Madre se emiten diversas solicitudes: una solicitud inicial de `CREACION` para comprometer el presupuesto contractual, solicitudes intermedias de `EDICION` para ajustes o variaciones de partidas, eventuales solicitudes de `ANULACION`, y la solicitud final de `CERTIFICACION` económica respaldada por el acta oficial de obra suscrita en el circuito multinivel (`RN-PAN-008`).

Desde la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`), el usuario localiza la obra a auditar y pulsa el botón de acción **"Ver log OC"** (ícono de calculadora) ubicado en la columna de acciones. El sistema abre la ventana modal desacoplada de solo lectura mostrando la bitácora histórica de solicitudes. Si una obra madre aún no cuenta con solicitudes registradas, el modal despliega un estado vacío informativo con el mensaje oficial `MSG-PAN-006`. Al presionar **"Cerrar"** o el ícono `X`, el usuario retorna limpiamente a la bandeja principal (`HU-PAN-001`) manteniendo sus filtros activos para continuar con otras auditorías (`HU-PAN-002`, `HU-PAN-003`, `HU-PAN-004` o `HU-PAN-006`).

### 2.2 Matriz de Controles y Columnas del Modal "LOG SOLICITUD OC"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Botón "Ver log OC"** | Botón de acción (ícono de calculadora) | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-001`) con tooltip explicativo. Recupera los registros históricos y abre el modal de log de solicitudes OC. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija **"LOG SOLICITUD OC"**. |
| **Cabecera: Subtítulo con Código de Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo `"ItemPlan: "` seguido del código identificador de la Obra Madre consultada (ej. `ItemPlan: M-EXT-24-12-001`). |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción (ícono `X`) | No | Cierra el modal y retorna el foco a la fila invocadora en la bandeja principal (`HU-PAN-001`). |
| **Herramienta: Búsqueda Rápida en Modal** | Campo de texto con lupa (`"Buscar registros..."`) | No | Filtra dinámicamente en tiempo real los registros de solicitudes visibles por código, tipo, estado, imputaciones, monto o código de certificación. |
| **Herramienta: Selector "Visibilidad de Columna"** | Menú desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente cualquiera de las 10 columnas de la tabla según preferencia del usuario. |
| **Herramienta: Botón Exportar "PDF"** | Botón de acción | No | Genera y descarga un archivo PDF consolidado con los registros filtrados y columnas visibles de la auditoría de OC. |
| **Herramienta: Botón Exportar "Excel"** | Botón de acción | No | Genera y descarga un archivo Excel (`.xlsx`) con la bitácora de solicitudes OC respetando filtros y columnas visibles. |
| **Herramienta: Botón Exportar "CSV"** | Botón de acción | No | Descarga un archivo delimitado por comas (`.csv`) con el resultado tabular filtrado y columnas visibles. |
| **Herramienta: Botón "Copiar"** | Botón de acción | No | Copia al portapapeles del sistema operativo las filas visibles del historial de solicitudes para pegado rápido. |
| **Herramienta: Botón "Imprimir"** | Botón de acción | No | Abre el cuadro de diálogo nativo de impresión del navegador con formato tabular optimizado. |
| **Grilla: Columna CÓDIGO** | Texto alfanumérico | Solo lectura | Muestra el código identificador unívoco de la solicitud de Orden de Compra (ej. `OP-2024-12-00001`, `OP-2024-12-00004`, `OP-2024-12-00005`). |
| **Grilla: Columna TIPO SOLICITUD** | Etiqueta informativa | Solo lectura | Muestra la clasificación de la transacción financiera: `CREACION`, `EDICION`, `CERTIFICACION` o `ANULACION`. |
| **Grilla: Columna ESTADO** | Etiqueta informativa | Solo lectura | Exhibe el estado de atención de la solicitud (`ATENDIDO`, `PENDIENTE`, `RECHAZADO`). |
| **Grilla: Columna FECHA REGISTRO** | Fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la marca temporal exacta de ingreso o generación de la solicitud (ej. `2024-12-10 17:53:01`). |
| **Grilla: Columna FECHA VALIDACIÓN** | Fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la marca temporal en que la solicitud fue atendida o validada (ej. `2024-12-16 22:13:27`), o guion informativo (`-`) si aún se encuentra en trámite. |
| **Grilla: Columna CECO** | Texto alfanumérico | Solo lectura | Muestra el código del Centro de Costos asignado a la imputación presupuestaria (ej. `55005151`), o guion informativo (`-`) si no aplica o corresponde a proyecto CAPEX. |
| **Grilla: Columna CUENTA** | Texto alfanumérico | Solo lectura | Exhibe la cuenta contable de gasto asignada (ej. `6220104000`), o guion informativo (`-`) si no registra valor. |
| **Grilla: Columna AREA FUNCIONAL** | Texto alfanumérico | Solo lectura | Muestra el identificador del Área Funcional de imputación presupuestaria (ej. `90030030`), o guion informativo (`-`) si no registra valor. |
| **Grilla: Columna MONTO** | Valor numérico monetario | Solo lectura | Muestra el importe valorizado de la solicitud con formato de dos decimales (ej. `7,249.47`, `5,686.71`). |
| **Grilla: Columna CÓDIGO DE CERTIFICACIÓN** | Texto alfanumérico / numérico | Solo lectura | Exhibe el código de certificación oficial devuelto por el sistema contable corporativo para solicitudes `CERTIFICACION` atendidas (ej. `5044767364`), o guion informativo (`-`) cuando no corresponda. |
| **Grilla: Ordenamiento de Columnas** | Cabecera interactiva con flechas de ordenación | No | Permite ordenar la tabla ascendente o descendentemente por cualquiera de las 10 columnas. |
| **Pie: Contador de Registros** | Texto informativo | Solo lectura | Muestra el resumen cuantitativo de filas visibles frente al total (ej. `"Mostrando 1 a 3 de 3 registros"`). |
| **Pie: Paginación Tabular** | Controles de paginación (`Anterior`, `1`, `Siguiente`) | No | Permite navegar entre páginas cuando el historial de solicitudes excede el tamaño de página configurado. |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Cierra el modal y retorna el foco a la bandeja principal de origen. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Formularios o acciones para crear nuevas solicitudes de orden de compra o certificaciones de Obra Madre.
* Edición o modificación de solicitudes existentes, importes valorizados o imputaciones presupuestarias.
* Validación manual de costos de solicitudes de certificación de orden de compra.
* Procesos de anulación o cancelación de solicitudes de orden de compra.
* Carga de actas o documentos de sustento escaneados.
* Descarga del documento oficial del acta de obra (alcance especializado de `HU-PAN-006`).

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Integridad / Certificación | Las solicitudes de orden de compra y las certificaciones financieras macro se consolidan sobre el Itemplan Madre. El modal lista todas las transacciones vinculadas a la obra rectora. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La apertura del modal, búsqueda, ordenamiento, paginación y exportación multiformato son 100% de solo lectura e idempotentes, sin efectos secundarios sobre los datos históricos. |
| **`RN-PAN-008`** | Visibilidad de Solicitudes de Certificación OC Condicionada a Firma Completa | Gobernanza / Filtro | En la consulta de solicitudes de tipo `CERTIFICACION`, los registros expuestos corresponden exclusivamente a trámites que completaron el circuito multinivel de firmas del acta de obra. |
| **`RN-PAN-010`** | Segregación Presupuestaria y Contable OPEX vs. CAPEX | Contable / Visualización | Las solicitudes de obras OPEX exponen obligatoriamente `CECO`, `CUENTA` y `AREA FUNCIONAL`; en proyectos CAPEX dichos campos se completan según la imputación asignada o exhiben guion informativo (`-`). |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios de Empresa Colaboradora (`EECC`) solo pueden consultar el historial OC de las Obras Madre asignadas a su contrata. Los perfiles de gestión, jefatura, gerencia y auditoría tienen visibilidad nacional. |
| **`RN-GLO-004`** | Interacción Económica Asíncrona (SAP / RPA) | Integración / Referencia | Los códigos de certificación mostrados corresponden a transacciones contables consolidadas e integradas de manera asíncrona en el histórico corporativo. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-006`** | Informativo (Estado Vacío) | *"La Obra Madre seleccionada no registra solicitudes de orden de compra ni certificaciones en el repositorio histórico."* | Cuando la Obra Madre existe pero no registra solicitudes de orden de compra ni certificaciones en el histórico. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta o exportación excede el umbral preventivo de tiempo de espera configurado. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar el historial de órdenes de compra de esta obra."* | Al detectar sesión inválida, falta de permisos o intento de un usuario EECC de consultar una Obra Madre de otra contrata (`RN-GLO-002`). |

> **Nota de Consistencia Funcional:** No aplica mensaje emergente de éxito ni modal de confirmación, ya que la operación es de consulta y auditoría financiera de solo lectura; la recuperación exitosa se evidencia directamente en la tabla del modal.

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Control de Seguridad"]
        start_node(["🟢 Inicio: Clic en Ver log OC desde HU-PAN-001"])
        check_auth{"¿Sesión activa y Obra Madre<br>autorizada (RN-GLO-002)?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear apertura"]
    end

    subgraph S2 ["2. Recuperación de Bitácora Financiera OC"]
        fetch_oc["Consultar solicitudes OC asociadas aplicando RN-PAN-008 y RN-PAN-010"]
        check_timeout{"¿Respuesta dentro<br>del tiempo límite?"}
        err_timeout["Notificar MSG-PAN-005 y permitir reintento"]
        check_rows{"¿Existen solicitudes OC<br>registradas?"}
        show_empty["Desplegar modal LOG SOLICITUD OC con estado vacío MSG-PAN-006"]
    end

    subgraph S3 ["3. Auditoría Financiera y Exportación"]
        render_modal["Renderizar grilla de 10 columnas, barra de herramientas, contador y paginación"]
        decision_action{"¿Acción del usuario<br>en el modal?"}
        act_search["Filtrar en tiempo real con Buscar registros o cambiar ordenamiento"]
        act_columns["Ajustar columnas visibles con Visibilidad de Columna"]
        act_export["Ejecutar exportación: PDF, Excel, CSV, Copiar o Imprimir"]
        act_paginate["Navegar páginas con controles de paginación"]
        close_modal["Pulsar botón Cerrar o icono X"]
        end_node(["🔴 Fin: Retorno limpio a la bandeja principal HU-PAN-001"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> fetch_oc --> check_timeout
    check_timeout -- "No" --> err_timeout --> end_node
    check_timeout -- "Sí" --> check_rows
    check_rows -- "No" --> show_empty --> close_modal
    check_rows -- "Sí" --> render_modal --> decision_action
    decision_action -- "Buscar / Ordenar" --> act_search --> render_modal
    decision_action -- "Visibilidad Columnas" --> act_columns --> render_modal
    decision_action -- "Exportar / Copiar / Imprimir" --> act_export --> render_modal
    decision_action -- "Paginar" --> act_paginate --> render_modal
    decision_action -- "Cerrar Modal" --> close_modal --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Tipología y Estados de Solicitudes de Orden de Compra

| Tipo de Solicitud | Significado Financiero / Operativo | Código de Certificación |
| :--- | :--- | :--- |
| **`CREACION`** | Compromiso presupuestario inicial para emitir la Orden de Compra de la Obra Madre. | No aplica (`-`). |
| **`EDICION`** | Ajuste o actualización del monto contractual tras variación de metrados o partidas de obras hijas. | No aplica (`-`). |
| **`CERTIFICACION`** | Liquidación económica final respaldada por el acta oficial con circuito de firmas completo (`RN-PAN-008`). | Código oficial asignado al quedar `ATENDIDO` (ej. `5044767364`). |
| **`ANULACION`** | Reversión o cierre administrativo de una solicitud u orden de compra histórica. | No aplica (`-`). |

### 5.2 Estados de Interfaz Esperados
1. **Estado con Historial Completo:** Modal `"LOG SOLICITUD OC"` con subtítulo `"ItemPlan: <código>"`, barra de herramientas completa (`Buscar registros...`, `Visibilidad de Columna`, `PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), grilla de 10 columnas ordenables (`CÓDIGO`, `TIPO SOLICITUD`, `ESTADO`, `FECHA REGISTRO`, `FECHA VALIDACIÓN`, `CECO`, `CUENTA`, `AREA FUNCIONAL`, `MONTO`, `CÓDIGO DE CERTIFICACIÓN`), contador de registros, paginación y botón `Cerrar`.
2. **Estado Vacío (`MSG-PAN-006`):** Si la Obra Madre no posee solicitudes OC registradas, el modal se despliega sin error técnico exhibiendo el mensaje oficial `MSG-PAN-006` y el botón `Cerrar`.
3. **Representación de Campos Opcionales o en Trámite:** Cuando una solicitud aún está en estado `PENDIENTE`, `FECHA VALIDACIÓN` muestra `-`. En obras CAPEX o sin imputación OPEX, `CECO`, `CUENTA` y `AREA FUNCIONAL` muestran `-`. Para tipos distintos de `CERTIFICACION`, `CÓDIGO DE CERTIFICACIÓN` muestra `-`.
4. **Retorno Limpio:** Al cerrar el modal, la bandeja principal (`HU-PAN-001`) preserva sus filtros, página actual y foco sobre la fila auditada.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Ciclo completo de 3 transacciones OC** | Obra Madre `M-EXT-24-12-001` con `CREACION` (`7,249.47`), `EDICION` (`5,686.71`) y `CERTIFICACION` (`5,686.71`, código `5044767364`). | Se despliegan las 3 filas con montos formateados a 2 decimales y el código de certificación visible únicamente en la fila `CERTIFICACION` atendida. |
| **Obra OPEX vs. Obra CAPEX (`RN-PAN-010`)** | Consulta sobre una obra OPEX con imputación completa frente a una obra CAPEX sin CeCo/Cuenta. | En la obra OPEX se exhiben `CECO`, `CUENTA` y `AREA FUNCIONAL`; en la CAPEX dichos campos muestran `-` sin distorsionar la grilla. |
| **Solicitud `CERTIFICACION` sin firmas completas (`RN-PAN-008`)** | Obra Madre con borrador de certificación aún pendiente de firma final en el circuito de actas. | El historial excluye la certificación inconclusa y exhibe únicamente las transacciones válidas (`CREACION`, `EDICION`) o estado vacío si no hay otras. |
| **Obra Madre sin historial OC** | Obra recién registrada sin solicitudes de orden de compra generadas. | El modal abre correctamente y despliega el mensaje informativo `MSG-PAN-006`. |
| **Exportación con búsqueda y columnas personalizadas** | Auditor filtra por `"5044767364"` y oculta `CECO` y `AREA FUNCIONAL` antes de descargar Excel/CSV/PDF. | El archivo descargado contiene exclusivamente las filas coincidentes y las columnas visibles seleccionadas. |
| **Usuario EECC intenta consultar obra ajena (`RN-GLO-002`)** | Petición dirigida a una Obra Madre perteneciente a otra contrata. | El sistema bloquea la consulta y despliega el mensaje oficial `MSG-ERR-001`. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-005 @smoke @happy_path
Scenario: Visualización del historial de solicitudes y certificaciones de Órdenes de Compra
  Given que el usuario autenticado visualiza la bandeja principal de Consulta Itemplan Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" registra solicitudes de tipo "CREACION", "EDICION" y "CERTIFICACION"
  When presiona el botón "Ver log OC" en la fila de "M-EXT-24-12-001"
  Then el sistema abre el modal "LOG SOLICITUD OC" con el subtítulo "ItemPlan: M-EXT-24-12-001"
  And presenta las 10 columnas de solo lectura: "CÓDIGO", "TIPO SOLICITUD", "ESTADO", "FECHA REGISTRO", "FECHA VALIDACIÓN", "CECO", "CUENTA", "AREA FUNCIONAL", "MONTO" y "CÓDIGO DE CERTIFICACIÓN"
  And exhibe los importes formateados a dos decimales y el código de certificación "5044767364" en la solicitud de certificación atendida
  And muestra el contador de registros, los controles de paginación y el botón "Cerrar"

@HU-PAN-005 @happy_path @filter_sort
Scenario: Búsqueda en tiempo real, ordenamiento por columna y selector de visibilidad de columnas
  Given que el modal "LOG SOLICITUD OC" de "M-EXT-24-12-001" está visible con 3 registros
  When el usuario escribe "EDICION" en el campo "Buscar registros..."
  Then la grilla filtra dinámicamente mostrando únicamente la solicitud "OP-2024-12-00004"
  And cuando limpia el filtro, pulsa la cabecera "MONTO" para ordenar y desmarca "AREA FUNCIONAL" en "Visibilidad de Columna"
  Then la grilla reordena los registros por importe y oculta la columna desmarcada

@HU-PAN-005 @happy_path @export
Scenario: Exportación multiformato e impresión del historial de solicitudes OC
  Given que el modal "LOG SOLICITUD OC" muestra las solicitudes de la Obra Madre "M-EXT-24-12-001"
  When el usuario selecciona "PDF", "Excel" o "CSV"
  Then el sistema descarga el archivo en el formato solicitado respetando los filtros activos y columnas visibles
  And al pulsar "Copiar" copia las filas visibles al portapapeles
  And al pulsar "Imprimir" despliega el cuadro de diálogo de impresión del navegador

@HU-PAN-005 @happy_path @business_rule
Scenario: Visibilidad condicionada de imputaciones OPEX/CAPEX y certificaciones con firma completa
  Given que la Obra Madre "M-EXT-24-12-001" es de presupuesto OPEX con imputación contable completa
  When el auditor abre el modal "LOG SOLICITUD OC"
  Then se exhiben los valores de "CECO", "CUENTA" y "AREA FUNCIONAL"
  And únicamente figuran solicitudes de tipo "CERTIFICACION" cuyo circuito multinivel de firmas de acta haya culminado

@HU-PAN-005 @negative @empty
Scenario: Obra Madre sin solicitudes OC registradas despliega MSG-PAN-006
  Given que la Obra Madre "M-EXT-24-01-000" no registra solicitudes de orden de compra en el repositorio histórico
  When el usuario presiona el botón "Ver log OC"
  Then el modal se despliega sin errores y muestra el mensaje informativo oficial "MSG-PAN-006"

@HU-PAN-005 @negative @security
Scenario: Bloqueo multitenant para usuario EECC sobre historial OC de Obra Madre ajena
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta consultar el historial de órdenes de compra de una Obra Madre perteneciente a "CONTRATA_B"
  Then el sistema deniega el acceso y muestra el mensaje oficial "MSG-ERR-001"

@HU-PAN-005 @negative @timeout
Scenario: Manejo amigable ante tiempo de espera excedido en la consulta de solicitudes OC
  Given que el repositorio de consulta supera el umbral preventivo de respuesta
  When el usuario solicita abrir el modal "LOG SOLICITUD OC"
  Then el sistema muestra la alerta amigable con el mensaje oficial "MSG-PAN-005" sin bloquear la bandeja principal
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Modal As-Is del Log de Solicitud de Órdenes de Compra

![Modal As-Is del Log de Solicitud de Órdenes de Compra](assets/modal_log_ordenes_compra_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [modal_log_ordenes_compra_gestion_obra_madre_pangeaco.png](assets/modal_log_ordenes_compra_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Ventana modal desplegada al pulsar el botón con ícono de calculadora en la columna de acciones de la bandeja principal. Presenta la cabecera `"LOG SOLICITUD OC"` con el subtítulo de código de obra y el cierre `X`. En el cuerpo incluye la barra de herramientas con el campo `"Buscar registros..."`, selector `"Visibilidad de Columna"` y botones `"PDF"`, `"Excel"`, `"CSV"`, `"Copiar"` e `"Imprimir"`. La grilla exhibe las solicitudes asociadas a la obra (`OP-2024-12-00005` `CERTIFICACION`, `OP-2024-12-00004` `EDICION`, `OP-2024-12-00001` `CREACION`) con sus estados (`ATENDIDO`), fechas de registro y validación, montos valorizados (`5686.71`, `5686.71`, `7249.47`) y código de certificación (`5044767364`), incorporando en el estándar To-Be el subtítulo completo `"ItemPlan: <código>"` y las columnas de imputación presupuestaria (`CECO`, `CUENTA`, `AREA FUNCIONAL`) gobernadas por `RN-PAN-010`. Al pie muestra contador de registros, paginación y botón `"Cerrar"`.

### Referencia Visual 02: Disparador en Bandeja Principal de Consulta de Obras Madre

![Disparador en Bandeja Principal de Consulta de Obras Madre](assets/listado_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Vista panorámica de la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`). En la columna `"ACCIÓN"` de cada fila se identifica el botón con ícono de calculadora (`"Ver log OC"`) que actúa como disparador del modal de auditoría financiera.
* **Brecha / Mockup To-Be:** Pendiente adjuntar enlace a diseño To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación, roles RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-001`:** `HU-PAN-002` (Itemplans Hijas y Evidencias), `HU-PAN-003` (Log de Estados), `HU-PAN-004` (Log de Aprobación de Actas), `HU-PAN-006` (Descarga de Acta Oficial PDF).
* **Historias Relacionadas en `HL-PAN-004`:** `HU-PAN-015` (Bandeja Solicitudes OC OPEX), `HU-PAN-016` (Bandeja Solicitudes OC CAPEX) y `HU-PAN-017` (Detalle de Posiciones SAP).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 6 / Index 5)
  * Especificación Técnica SDD: [HU-PAN-005-tecnica.md](HU-PAN-005-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Matriz de 25 controles, 10 columnas financieras (`CÓDIGO`, `TIPO SOLICITUD`, `ESTADO`, `FECHA REGISTRO`, `FECHA VALIDACIÓN`, `CECO`, `CUENTA`, `AREA FUNCIONAL`, `MONTO`, `CÓDIGO DE CERTIFICACIÓN`) y barra de exportación multiformato validados por el analista funcional.
- [x] Reglas `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-010`, `RN-GLO-002`, `RN-GLO-004` y mensajes `MSG-PAN-006`, `MSG-PAN-005`, `MSG-ERR-001` verificados contra el SSOT.
- [x] Exclusiones estrictas de solo lectura (sin creación, edición, validación de costos ni anulación de OC) claramente delimitadas.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando las 10 columnas, imputaciones OPEX/CAPEX, filtro `RN-PAN-008`, búsqueda en tiempo real, visibilidad de columnas, exportación multiformato y estado vacío `MSG-PAN-006`.
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) y ausencia total de acciones de modificación o creación de OC en interfaz.
- [ ] Validación funcional aprobada por Product Owner y equipo revisor de Integratel.
