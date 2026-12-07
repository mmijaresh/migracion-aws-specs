---
id: HU-PAN-004
title: "Especificación Funcional: Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra"
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-GLO-002
  - RN-GLO-005
  - RN-GLO-007
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-004 -- Especificación Funcional: Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-004`
* **Título:** Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre)
* **Flujo Oficial Asociado:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-06 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-004-input.md`, consolidando la matriz de 20 controles del modal "LOG APROBACIÓN DE ACTA", las herramientas de exportación multiformato, el circuito multinivel de firmas (`RN-PAN-003`, `RN-GLO-005`, `RN-GLO-007`) y el mensaje oficial de lista vacía `MSG-PAN-027` verificado contra el glosario del dominio. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea (Administrador / Supervisor):** Para auditar el circuito completo de aprobación y firmas de las actas de obra a nivel nacional, verificando qué responsables de la contrata, supervisión y gerencia suscribieron cada acta y en qué fechas y horas exactas.
  * **Jefatura de Obra / Gerencia:** Para fiscalizar la conformidad del circuito de firmas de actas de certificación antes de consolidar el cierre de las órdenes de compra asociadas.
  * **Gestor de Empresa Colaboradora (EECC):** Para consultar y dar seguimiento al estado de atención de firmas de las actas correspondientes a las obras madre asignadas a su contrata.
  * **Auditor de Procesos / Auditoría Externa:** Para revisar la legalidad, inmutabilidad y cumplimiento del flujo jerárquico de aprobaciones sin facultades de alteración operativa.
* **Quiero:** Desplegar desde la bandeja principal de obras madre (`HU-PAN-001`) una ventana modal interactiva e inmutable titulada **"LOG APROBACIÓN DE ACTA"** que exhiba la relación cronológica de todas las instancias del circuito de aprobación y firmas del acta de la Obra Madre seleccionada (código de Obra Madre, código de solicitud asociado, nombre completo del firmante, estado de la firma en la cadena jerárquica y fecha y hora de registro), contando con búsqueda rápida en tiempo real, selector de visibilidad de columnas, ordenamiento por columnas, exportación multiformato (PDF, Excel, CSV, Copiar, Imprimir) y paginación interna.
* **Para:** Garantizar la transparencia, trazabilidad forense y gobernanza del proceso de certificación económica de obras en la nueva plataforma cloud, acreditando que toda acta cumpla estrictamente con la cadena de firmas multinivel requerida antes de comprometer fondos o liquidaciones contractuales, bajo una arquitectura 100% de solo lectura que previene adulteraciones.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea (Admin / Supervisor)** | Nacional (todas las Obras Madre) | Abrir modal "LOG APROBACIÓN DE ACTA", buscar, ordenar, ocultar/mostrar columnas, paginar y exportar (PDF, Excel, CSV, Copiar, Imprimir). | Solo lectura; sin facultades de emitir firmas ni alterar el historial. |
| **Jefatura de Obra / Gerencia** | Nacional (todas las Obras Madre) | Fiscalizar la secuencia completa de firmas de certificación y exportar evidencias de auditoría. | Solo lectura estricta en esta consola de consulta histórica. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre Obras Madre asignadas a su contrata (`RN-GLO-002`) | Dar seguimiento al avance del circuito de firmas de sus obras madre y exportar la bitácora. | Acceso bloqueado sobre obras madre pertenecientes a otras contratas (`MSG-ERR-001`). |
| **Auditor de Procesos / Auditoría Externa** | Nacional (todas las contratas) | Revisión forense de legalidad, inmutabilidad y cumplimiento jerárquico de firmas y exportación de reportes. | Cero facultades de edición, carga de actas o anulación de firmas. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En el modelo operativo de despliegue de telecomunicaciones de PangeaCo, la certificación económica de una Obra Madre requiere la emisión de un Acta de Obra Oficial y su aprobación secuencial a través de un circuito de firmas digitales multinivel conformado por: 1) Empresa Colaboradora (`EECC`), 2) Jefatura de Obra, y 3) Gerencia.

Para efectos de auditoría técnica, financiera y contractual, los actores autorizados deben poder consultar desde la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`) —mediante el botón de acción **"Ver log Aprobación de acta"** con ícono de libro— la bitácora histórica de firmas vinculadas a las solicitudes de certificación de la obra madre.

La consulta está disponible para cualquier obra madre registrada en el repositorio histórico. Si la obra aún no inicia el trámite de acta o carece de eventos en el circuito de aprobación, el modal se despliega mostrando un estado vacío amigable con el mensaje oficial `MSG-PAN-027`. Al cerrar el modal, el usuario retorna limpiamente a la bandeja principal (`HU-PAN-001`) preservando sus filtros activos, pudiendo continuar la auditoría con los modales hermanos (`HU-PAN-002` Obras Hijas, `HU-PAN-003` Log de Estados, `HU-PAN-005` Log de Órdenes de Compra o `HU-PAN-006` Descarga de Acta PDF).

### 2.2 Matriz de Controles y Columnas del Modal "LOG APROBACIÓN DE ACTA"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Botón "Ver log Aprobación de acta"** | Botón de acción (ícono de libro) | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-001`) con tooltip explicativo. Solicita los registros históricos de firmas y abre la ventana modal. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija **"LOG APROBACIÓN DE ACTA"**. |
| **Cabecera: Subtítulo Código de Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo `"ItemPlan: "` seguido del código identificador de la Obra Madre consultada (ej. `ItemPlan: M-EXT-24-12-001`). |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción (ícono 'X') | No | Ubicado en la parte superior de la cabecera. Cierra el modal y retorna el foco a la fila invocadora en la bandeja principal (`HU-PAN-001`). |
| **Herramienta: Búsqueda Rápida en Modal** | Campo de texto con lupa (`"Buscar registros..."`) | No | Filtra dinámicamente en tiempo real los registros del historial de firmas por código de obra, código de solicitud, nombre de firmante, estado o fecha. |
| **Herramienta: Selector "Visibilidad de Columna"** | Menú desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente columnas específicas de la tabla de firmas según la necesidad del auditor. |
| **Herramienta: Botón Exportar "PDF"** | Botón de acción | No | Genera y descarga un documento PDF consolidado con los registros filtrados y columnas visibles de la bitácora de firmas. |
| **Herramienta: Botón Exportar "Excel"** | Botón de acción | No | Genera y descarga un archivo Excel (`.xlsx`) con la bitácora de firmas consultada respetando filtros y columnas visibles. |
| **Herramienta: Botón Exportar "CSV"** | Botón de acción | No | Descarga un archivo delimitado por comas (`.csv`) con el resultado tabular de firmas visible. |
| **Herramienta: Botón "Copiar"** | Botón de acción | No | Copia al portapapeles del sistema operativo las filas visibles del historial de firmas para pegado inmediato en hojas de trabajo. |
| **Herramienta: Botón "Imprimir"** | Botón de acción | No | Abre el cuadro de diálogo nativo de impresión del navegador con una vista tabulada optimizada para impresión. |
| **Grilla: Columna ITEMPLAN** | Texto alfanumérico | Solo lectura | Muestra el código de la Obra Madre asociada a la firma (ej. `M-EXT-24-12-001`). |
| **Grilla: Columna CÓDIGO** | Texto alfanumérico | Solo lectura | Exhibe el código identificador de la solicitud de Orden de Compra o certificación a la cual se vincula el acta (ej. `OP-2024-12-00005`, `OP-2025-03-00002`). |
| **Grilla: Columna NOMBRE** | Texto en mayúsculas | Solo lectura | Muestra el nombre y apellidos completos del firmante o responsable que registró o atendió la instancia (ej. `SAMUEL MARTEL`, `HAROLD LOPEZ`, `LUIS TACZA`, `ALONSO CORNELIO FUENTES`). |
| **Grilla: Columna ESTADO** | Etiqueta informativa | Solo lectura | Muestra la denominación textual de la etapa o estado de firma alcanzado en el circuito multinivel (`PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`, `RECHAZADO`). |
| **Grilla: Columna FECHA** | Fecha y hora (`AAAA-MM-DD HH:mm:ss`) | Solo lectura | Muestra la marca temporal exacta en que se registró la atención o firma en el sistema (ej. `2024-12-24 13:23:20`, `2024-12-26 11:14:57`). |
| **Grilla: Ordenamiento de Columnas** | Cabecera interactiva con flechas de ordenación | No | Permite ordenar la grilla por cualquiera de sus 5 columnas de forma ascendente o descendente al pulsar sobre la cabecera. |
| **Pie: Contador de Registros** | Texto informativo | Solo lectura | Muestra el resumen cuantitativo de filas visibles frente al total (ej. `"Mostrando 1 de 4 de un total de 4 registros"`). |
| **Pie: Paginación Tabular** | Controles de paginación (`<`, `1`, `>`) | No | Permite navegar entre páginas cuando el historial de firmas supera el tamaño de página configurado. |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Cierra la ventana modal y devuelve el foco a la bandeja principal de obras madre. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Formularios o controles para registrar nuevas firmas digitales o emitir aprobaciones de actas (el modal es 100% de solo lectura y auditoría histórica).
* Carga de archivos de actas físicas o documentos escaneados (funcionalidad transaccional legacy excluida).
* Validación manual de costos o aprobación de solicitudes de certificación de orden de compra desde este modal.
* Descarga del documento PDF del acta oficial firmada (alcance especializado de la historia `HU-PAN-006`).
* Modificación, reprocesamiento o anulación de firmas previamente registradas en el historial.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Integridad / Certificación | La formalización y suscripción de actas de certificación se centraliza sobre la Obra Madre (`Itemplan Madre`). El modal identifica siempre el código de Obra Madre rector y el código de solicitud de certificación asociado. |
| **`RN-PAN-003`** | Aprobación Multinivel para Acta IP Madre | Gobernanza / Auditoría | Las actas del Itemplan Madre exigen y exhiben en su bitácora la cadena secuencial de aprobaciones multinivel (`EECC` $\rightarrow$ `Jefe de Obra` $\rightarrow$ `Gerente`) con sus respectivas estampas temporales y responsables firmantes. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La apertura del modal, búsqueda, ordenamiento, paginación y exportación multiformato son operaciones 100% de solo lectura e idempotentes, sin efectos secundarios ni mutaciones sobre los registros históricos. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios con perfil de Empresa Colaboradora (`EECC`) solo pueden consultar el log de aprobación de actas de las Obras Madre asignadas a su contrata. Los perfiles de gestión, jefatura, gerencia y auditoría tienen visibilidad nacional completa. |
| **`RN-GLO-005`** | Circuito Universal Jerárquico de Firmas Digitales | Gobernanza / Secuencia | La bitácora exhibe la cronología de firmas permitiendo constatar el respeto al orden jerárquico de instancias sin omisión de niveles previos en las actas culminadas. |
| **`RN-GLO-007`** | Matriz Estándar de Estados de Firma y Trazabilidad | Trazabilidad / Estados | El ciclo de vida de la firma expone los estados estandarizados (`PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE` y `RECHAZADO`) con marcas temporales consistentes por cada nivel atendido. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-027`** | Informativo (Estado Vacío) | *"La Obra Madre seleccionada no registra solicitudes de certificación ni eventos en el circuito de aprobación de actas."* | Cuando la Obra Madre aún no inicia el trámite de certificación o carece de registros en el historial de aprobación de actas. |
| **`MSG-PAN-003`** | Informativo (Estado Proceso) | *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."* | Referencia contextual cuando el circuito de firmas se encuentra inconcluso o pendiente de cierre en etapas intermedias. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la recuperación o exportación de la bitácora excede el umbral preventivo de espera configurado. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar la trazabilidad de actas de esta obra."* | Al detectar sesión expirada, rol sin autorización o intento de un usuario EECC de consultar una Obra Madre de otra contrata (`RN-GLO-002`). |

> **Nota de Consistencia Funcional:** No aplica mensaje emergente de éxito ni modal de confirmación, ya que la operación es estrictamente de consulta histórica de solo lectura; la carga exitosa se evidencia directamente en la visualización tabular del historial.

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Control de Seguridad"]
        start_node(["🟢 Inicio: Clic en Ver log Aprobación de acta desde HU-PAN-001"])
        check_auth{"¿Sesión activa y Obra Madre<br>autorizada (RN-GLO-002)?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear apertura"]
    end

    subgraph S2 ["2. Recuperación de Circuito de Firmas"]
        fetch_log["Consultar bitácora histórica de aprobación de acta"]
        check_timeout{"¿Respuesta dentro<br>del tiempo límite?"}
        err_timeout["Notificar MSG-PAN-005 y permitir reintento"]
        check_rows{"¿Existen eventos de<br>aprobación registrados?"}
        show_empty["Desplegar modal LOG APROBACIÓN DE ACTA con mensaje oficial MSG-PAN-027"]
    end

    subgraph S3 ["3. Auditoría Interactiva y Exportación"]
        render_modal["Renderizar grilla de 5 columnas, barra de herramientas, contador y paginación"]
        decision_action{"¿Acción del usuario<br>en el modal?"}
        act_search["Filtrar en tiempo real con Buscar registros o cambiar ordenamiento"]
        act_columns["Ajustar columnas visibles mediante Visibilidad de Columna"]
        act_export["Ejecutar exportación: PDF, Excel, CSV, Copiar o Imprimir"]
        act_paginate["Navegar páginas con controles de paginación"]
        close_modal["Pulsar botón Cerrar o icono X"]
        end_node(["🔴 Fin: Retorno limpio a la bandeja principal HU-PAN-001"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> fetch_log --> check_timeout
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

### 5.1 Secuencia Esperada de Estados en el Circuito de Aprobación de Acta

| Nivel / Etapa | Estado de Firma Observable | Responsable / Rol Funcional | Significado Operativo en Auditoría |
| :---: | :--- | :--- | :--- |
| **1** | `PENDIENTE EECC` | Generador / Solicitud de Certificación | Inicio del trámite de certificación; acta a la espera de conformidad inicial de la Empresa Colaboradora. |
| **2** | `ATENDIDO EECC` | Representante / Jefe de EECC | Conformidad emitida por la contrata respecto a los trabajos ejecutados y valorizados. |
| **3** | `ATENDIDO JEFE OBRA` | Jefatura de Obra (TOP / Pangea) | Revisión y visto bueno técnico-operativo de la jefatura responsable de la obra. |
| **4** | `ATENDIDO GERENTE` | Gerencia (TOP / Pangea) | Aprobación ejecutiva final que cierra satisfactoriamente el circuito multinivel de firmas del acta. |
| **Excepción** | `RECHAZADO` | Cualquier nivel evaluador | Devolución u observación del acta que detiene la certificación hasta subsanación en el flujo histórico. |

### 5.2 Estados de Interfaz Esperados
1. **Estado con Historial de Firmas:** Modal `"LOG APROBACIÓN DE ACTA"` con subtítulo `"ItemPlan: <código>"`, barra de herramientas completa (búsqueda en tiempo real, selector de visibilidad de columnas, botones `PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), tabla de 5 columnas ordenables (`ITEMPLAN`, `CÓDIGO`, `NOMBRE`, `ESTADO`, `FECHA`), contador de registros, paginación y botón `Cerrar`.
2. **Estado Vacío:** Si la Obra Madre aún no cuenta con solicitudes de certificación ni registros de firma, el modal se presenta sin errores exhibiendo el mensaje oficial `MSG-PAN-027` y el botón `Cerrar`.
3. **Estado Filtrado sin Coincidencias:** Si el término ingresado en `"Buscar registros..."` no coincide con ninguna fila, la tabla informa 0 coincidencias y permite limpiar el texto para restablecer instantáneamente el historial completo.
4. **Retorno Limpio:** Al cerrar el modal (`X` o `Cerrar`), la bandeja principal (`HU-PAN-001`) mantiene intactos los criterios de búsqueda, la página actual y el foco sobre el registro auditado.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Circuito multinivel completo (4 hitos)** | Obra Madre certificada con solicitud `OP-2024-12-00005` aprobada en todos los niveles. | Se exhiben las 4 instancias (`PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`) con nombres completos en mayúsculas y estampas de tiempo exactas. |
| **Mismo firmante en dos niveles simultáneos** | Un responsable con doble delegación aprueba `ATENDIDO JEFE OBRA` y `ATENDIDO GERENTE` en el mismo segundo (ej. `2024-12-26 11:14:57`). | El modal conserva ambas filas de forma diferenciada y mantiene una secuencia determinística coherente sin duplicar ni omitir niveles. |
| **Múltiples solicitudes de certificación en una Obra Madre** | Obra Madre tuvo un rechazo previo (`OP-2024-11-00002` con `RECHAZADO`) y una nueva solicitud aprobada (`OP-2024-12-00005`). | La columna `CÓDIGO` permite distinguir claramente los eventos de cada solicitud; el usuario puede buscar por código de solicitud para aislar una cadena específica. |
| **Obra Madre sin trámite de acta iniciado** | Obra en estado inicial (`REGISTRADO` o `LIQUIDADO`) sin firmas registradas. | El modal abre correctamente y despliega el estado vacío informativo `MSG-PAN-027`. |
| **Exportación con columnas ocultas y filtro activo** | Auditor oculta la columna `ITEMPLAN` y filtra por `"LUIS TACZA"` antes de exportar a Excel/CSV/PDF. | El archivo generado incluye exclusivamente las columnas visibles y los registros filtrados activos. |
| **Usuario EECC intenta consultar obra de otra contrata** | Petición fuera del ámbito de la contrata autenticada (`RN-GLO-002`). | El sistema bloquea la visualización y muestra el mensaje oficial `MSG-ERR-001`. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-004 @smoke @happy_path
Scenario: Visualización del circuito completo de aprobación multinivel de un Acta de Obra Madre
  Given que el usuario autenticado visualiza la bandeja principal de Consulta Itemplan Madre (HU-PAN-001)
  And la Obra Madre "M-EXT-24-12-001" cuenta con 4 eventos de aprobación registrados para la solicitud "OP-2024-12-00005"
  When presiona el botón "Ver log Aprobación de acta" en la fila de "M-EXT-24-12-001"
  Then el sistema abre el modal "LOG APROBACIÓN DE ACTA" mostrando el subtítulo "ItemPlan: M-EXT-24-12-001"
  And presenta las 5 columnas de solo lectura: "ITEMPLAN", "CÓDIGO", "NOMBRE", "ESTADO" y "FECHA"
  And exhibe los registros de "PENDIENTE EECC", "ATENDIDO EECC", "ATENDIDO JEFE OBRA" y "ATENDIDO GERENTE" con sus respectivos firmantes y marcas temporales
  And muestra el resumen "Mostrando 1 de 4 de un total de 4 registros" junto con la paginación y el botón "Cerrar"

@HU-PAN-004 @happy_path @filter_sort
Scenario: Filtrado en tiempo real, ordenamiento por columna y selector de visibilidad de columnas
  Given que el modal "LOG APROBACIÓN DE ACTA" de "M-EXT-24-12-001" está visible con 4 registros
  When el usuario ingresa "HAROLD LOPEZ" en el campo "Buscar registros..."
  Then la grilla actualiza dinámicamente los resultados mostrando únicamente las filas que coinciden con "HAROLD LOPEZ"
  And cuando limpia el filtro, pulsa la cabecera "FECHA" para ordenar y desmarca una columna en "Visibilidad de Columna"
  Then la grilla reordena los registros según la dirección seleccionada y oculta la columna desmarcada

@HU-PAN-004 @happy_path @export
Scenario: Exportación multiformato e impresión de la bitácora de aprobación de acta
  Given que el modal "LOG APROBACIÓN DE ACTA" muestra los eventos de firma de la Obra Madre "M-EXT-24-12-001"
  When el usuario selecciona las opciones "PDF", "Excel" o "CSV"
  Then el sistema descarga el archivo correspondiente en el formato solicitado con las columnas visibles y registros filtrados
  And al presionar "Copiar" copia las filas visibles al portapapeles
  And al presionar "Imprimir" despliega el cuadro de diálogo de impresión del navegador

@HU-PAN-004 @negative @empty
Scenario: Obra Madre sin eventos de aprobación de acta despliega MSG-PAN-027
  Given que la Obra Madre "M-EXT-24-01-000" no registra solicitudes de certificación ni eventos de firma
  When el usuario presiona el botón "Ver log Aprobación de acta"
  Then el modal se despliega sin errores y muestra el mensaje informativo oficial "MSG-PAN-027"

@HU-PAN-004 @negative @security
Scenario: Denegación de acceso a usuario EECC sobre actas de una Obra Madre ajena
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta consultar el log de aprobación de acta de una Obra Madre perteneciente a "CONTRATA_B"
  Then el sistema bloquea la consulta y muestra el mensaje oficial "MSG-ERR-001"

@HU-PAN-004 @negative @timeout
Scenario: Manejo amigable ante demora excesiva en la consulta del historial de firmas
  Given que el repositorio de consulta supera el tiempo máximo de respuesta permitido
  When el usuario intenta abrir el modal "LOG APROBACIÓN DE ACTA"
  Then el sistema muestra la alerta amigable con el mensaje oficial "MSG-PAN-005" y permite reintentar sin bloquear la bandeja principal
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Modal As-Is del Log de Aprobación de Acta

![Modal As-Is del Log de Aprobación de Acta](assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png](assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Ventana modal desplegada al pulsar el botón con ícono de libro en la bandeja de obras madre. Muestra la cabecera `"LOG APROBACIÓN DE ACTA"` con el subtítulo `"ItemPlan: M-EXT-24-12-001"` y botón de cierre `X`. Incorpora la barra de herramientas con campo `"Buscar registros..."`, selector `"Visibilidad de Columna"` y botones `"PDF"`, `"Excel"`, `"CSV"`, `"Copiar"` e `"Imprimir"`. La tabla de 5 columnas ordenables (`ITEMPLAN`, `CÓDIGO`, `NOMBRE`, `ESTADO`, `FECHA`) expone las 4 instancias del circuito (`PENDIENTE EECC` por Samuel Martel, `ATENDIDO EECC` por Harold Lopez, `ATENDIDO JEFE OBRA` y `ATENDIDO GERENTE` por Luis Tacza) con el contador de registros, paginación y botón `"Cerrar"` al pie.

### Referencia Visual 02: Disparador en Bandeja Principal de Consulta de Obras Madre

![Disparador en Bandeja Principal de Consulta de Obras Madre](assets/listado_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Vista panorámica de la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`). En la columna `"ACCIÓN"` se ubica el botón con ícono de libro (`"Ver log Aprobación de acta"`) que invoca el modal de auditoría de firmas.
* **Brecha / Mockup To-Be:** Pendiente adjuntar enlace a diseño To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-001` (Bandeja Principal de Consulta de Obras Madre).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación, roles RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-001`:** `HU-PAN-002` (Itemplans Hijas y Evidencias), `HU-PAN-003` (Log de Estados), `HU-PAN-005` (Log Solicitudes OC), `HU-PAN-006` (Descarga de Acta Oficial PDF).
* **Historia Relacionada en `HL-PAN-005`:** `HU-PAN-018` (Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 4 / Index 4)
  * Especificación Técnica SDD: [HU-PAN-004-tecnica.md](HU-PAN-004-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Matriz de 20 controles, columnas (`ITEMPLAN`, `CÓDIGO`, `NOMBRE`, `ESTADO`, `FECHA`) y barra de exportación multiformato validados por el analista funcional.
- [x] Reglas `RN-PAN-002`, `RN-PAN-003`, `RN-PAN-005`, `RN-GLO-002`, `RN-GLO-005`, `RN-GLO-007` y mensajes `MSG-PAN-027`, `MSG-PAN-003`, `MSG-PAN-005`, `MSG-ERR-001` verificados contra el glosario SSOT.
- [x] Exclusiones de solo lectura (sin registro de firmas, carga de actas ni anulaciones) explícitamente delimitadas.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando circuito multinivel, búsqueda en tiempo real, visibilidad de columnas, exportación multiformato y estado vacío `MSG-PAN-027`.
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) y ausencia total de acciones de modificación o firma en interfaz.
- [ ] Validación funcional aprobada por Product Owner y equipo revisor de Integratel.
