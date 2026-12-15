---
id: HU-PAN-001
title: "Especificación Funcional: Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio"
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
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-001 -- Especificación Funcional: Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-001` Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-001`
* **Título:** Bandeja Principal de Consulta de Obras Madre y Filtros Multicriterio
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-USR-001` (Autenticación institucional y sesión activa)
* **Flujo Oficial Asociado:** [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md) (`FLUJO-PAN-001`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-06 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-001-input.md` y el flujo oficial `FLUJO-PAN-001`. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea (Administrador):** Para supervisar la totalidad de las obras madre a nivel nacional, auditar su avance consolidado y acceder a sus expedientes históricos.
  * **Gestor de Empresa Colaboradora (EECC):** Para consultar y dar seguimiento exclusivamente a las obras madre asignadas a su contrata, verificando órdenes de compra y actas.
  * **Auditor de Procesos / Auditoría Externa:** Para revisar el cumplimiento de estados y la conciliación económica a nivel nacional con visibilidad completa sobre todas las contratas sin segregación territorial ni facultades de alteración operativa.
* **Quiero:** Visualizar de forma centralizada una bandeja tabular de Obras Madre con soporte de paginación y búsqueda rápida en tiempo real, aplicar filtros multicriterio (código de obra madre con búsqueda parcial y autocompletado, proyecto, subproyecto dependiente y estados múltiples), configurar la visibilidad de columnas, exportar la consulta a múltiples formatos (PDF, Excel, CSV, Copiar, Imprimir) y contar con accesos directos de solo lectura por fila hacia los modales de auditoría histórica.
* **Para:** Disponer de un punto de acceso unificado, performante y seguro para la auditoría técnica y financiera del histórico de despliegues de telecomunicaciones en la nueva plataforma cloud, garantizando cero alteración de los datos históricos y reduciendo los tiempos de localización de información contractual y operativa.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea (Administrador)** | Nacional (todas las contratas) | Consulta, búsqueda rápida, filtrado multicriterio, exportación multiformato y disparo de modales de auditoría. | Solo lectura; sin creación, edición ni anulación de obras. |
| **Gestor de Empresa Colaboradora (EECC)** | Restringido exclusivamente a su contrata asignada (`RN-GLO-002`) | Consulta, búsqueda rápida, filtrado multicriterio sobre sus obras, exportación y disparo de modales de auditoría de sus obras. | No visualiza obras de otras empresas colaboradoras; solo lectura. |
| **Auditor de Procesos / Auditoría Externa** | Nacional (todas las contratas sin segregación territorial) | Consulta integral, filtrado, exportación y revisión de trazabilidad y actas. | Solo lectura estricta; cero facultades de alteración operativa. |
| **Usuario sin permisos / Sesión expirada** | Ninguno | Acceso bloqueado con redirección y notificación `MSG-ERR-001`. | Sin acceso a la bandeja ni a exportaciones. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En el ecosistema de despliegue de telecomunicaciones de PangeaCo, la **Obra Madre (`Itemplan Madre`)** constituye la entidad financiera, contractual y administrativa rectora sobre la cual se registran las Órdenes de Compra y se formalizan las Actas de Certificación. Para la migración hacia la plataforma cloud, esta bandeja se diseña como una consola desacoplada y **100% de solo lectura** que permite consultar el universo histórico de obras madre en cualquiera de sus estados operativos (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`), precargando automáticamente el histórico ordenado cronológicamente mediante paginación optimizada y actuando como punto de partida hacia las vistas de auditoría subordinadas (`HU-PAN-002` a `HU-PAN-006`).

### 2.2 Matriz de Controles de Pantalla y Columnas de la Grilla

| Elemento / Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Búsqueda Rápida en Tabla** | Campo de texto libre ("Buscar registros...") | No | Filtra dinámicamente en tiempo real sobre los registros visibles/consultados sin recargar la página completa. |
| **Botón Flotante "Filtrar"** | Botón de acción interactivo | No | Despliega la ventana modal de filtros multicriterio avanzados. |
| **Selector "Visibilidad de Columna"** | Menú desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente columnas específicas de la grilla según la preferencia del usuario. |
| **Botón Exportar "PDF"** | Botón de acción | No | Genera y descarga un documento PDF consolidado con los registros resultantes de los criterios activos. |
| **Botón Exportar "Excel"** | Botón de acción | No | Genera y descarga un archivo en formato Excel (`.xlsx`) con las filas resultantes de la consulta. |
| **Botón Exportar "CSV"** | Botón de acción | No | Descarga un archivo delimitado por comas (`.csv`) con el resultado tabular. |
| **Botón "Copiar"** | Botón de acción | No | Copia al portapapeles del sistema operativo las filas visibles de la grilla para pegado rápido. |
| **Botón "Imprimir"** | Botón de acción | No | Invoca el cuadro de diálogo nativo de impresión del navegador con formato optimizado para la tabla. |
| **Modal: Código Itemplan** | Campo de texto con autocompletado y búsqueda parcial | No | Permite ingresar el código de Obra Madre (ej. `M-EXT-24-12-001`) soportando coincidencia parcial y autocompletado libre sin restricción de máscara fija. |
| **Modal: Selector Proyecto** | Lista desplegable con búsqueda | No | Permite elegir un proyecto específico (ej. `PLAN 2024`). Al cambiar de selección, recarga automáticamente el catálogo dependiente de Subproyectos. |
| **Modal: Selector Subproyecto** | Lista desplegable dependiente | No | Lista los subproyectos vinculados al proyecto elegido (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). Permanece vacío o deshabilitado mientras no se elija un proyecto. |
| **Modal: Selector Estado Plan** | Lista de selección múltiple | No | Permite elegir uno o varios estados (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`). Si no se selecciona ninguno, la bandeja mantiene el universo histórico completo. |
| **Modal: Botón "Aceptar"** | Botón primario de confirmación | **Sí** | Ejecuta la consulta aplicando los filtros seleccionados, cierra el modal y refresca la grilla tabular y sus contadores. |
| **Modal: Botón "Cerrar"** | Botón secundario de cierre | No | Cierra el modal de filtros descartando modificaciones no aplicadas y conservando intacta la grilla actual. |
| **Grilla: ACCIÓN** | Contenedor de iconos de acción (Solo lectura) | No aplica | Provee por fila cinco disparadores de solo lectura: Ver Log Obra Madre (`HU-PAN-003`), Ver Itemplans Hijas (`HU-PAN-002`), Ver Log Solicitudes OC (`HU-PAN-005`), Ver Log Aprobación de Acta (`HU-PAN-004`) y Descargar Acta Oficial (`HU-PAN-006`, habilitado únicamente si la obra posee acta emitida). |
| **Grilla: ITEMPLAN MADRE** | Texto alfanumérico | Solo lectura | Código único identificador de la Obra Madre (ej. `M-EXT-24-12-001`). |
| **Grilla: ITEMPLAN HIJOS** | Indicador numérico | Solo lectura | Conteo total consolidado de obras hijas vinculadas a la obra madre (ej. `5`, `8`, `0`, `61`). |
| **Grilla: ORDEN COMPRA** | Texto destacado | Solo lectura | Número de Orden de Compra asociada (ej. `9405698036`). Si no registra OC, se exhibe vacío o con guion (`-`). |
| **Grilla: ESTADO OC** | Etiqueta informativa | Solo lectura | Estado operativo de la Orden de Compra (ej. `OC CERTIFICADA`, `OC ANULADA`). |
| **Grilla: NOMBRE** | Texto descriptivo | Solo lectura | Denominación funcional de la obra madre (ej. `LIMPIEZA NOVIEMBRE`, `cableado edificios 2024`). |
| **Grilla: PROYECTO** | Texto en mayúsculas | Solo lectura | Nombre del proyecto al cual pertenece la obra (ej. `PLAN 2024`). |
| **Grilla: SUB PROYECTO** | Texto en mayúsculas | Solo lectura | Nombre del subproyecto asignado (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). |
| **Grilla: TIPO PRESUPUESTO** | Etiqueta informativa | Solo lectura | Esquema presupuestario asignado (`OPEX` o `CAPEX`). |
| **Grilla: CANTIDAD** | Valor numérico entero | Solo lectura | Cantidad total consolidada de unidades de obra o actividades terminadas (ej. `167`, `3561`). |
| **Grilla: MONTO** | Valor monetario | Solo lectura | Importe económico total estimado o liquidado en moneda nacional (ej. `S/. 5,686.71`, `S/. 155,017.11`). |
| **Grilla: SOLICITUD** | Texto alfanumérico | Solo lectura | Código de solicitud de orden de compra o pedido vinculada (ej. `OP-2024-12-00001`). |
| **Grilla: PROVEEDOR** | Texto en mayúsculas | Solo lectura | Razón social o identificador de la Empresa Colaboradora (EECC) asignada (ej. `PANGEA`). |
| **Grilla: Nombre Cliente** | Texto descriptivo | Solo lectura | Identificación comercial o nombre del cliente asociado (ej. `LIMPIEZA NOVIEMBRE V1-1`). |
| **Grilla: FECHA DE RECEPCIÓN** | Fecha (`AAAA/MM/DD`) | Solo lectura | Fecha administrativa de recepción de la obra. |
| **Grilla: FECHA REGISTRO** | Agrupador / Fecha (`AAAA/MM/DD`) | Solo lectura | Fecha cronológica de registro inicial de la obra madre en la plataforma. |
| **Paginación y Contador** | Controles de paginación en servidor | Solo lectura | Muestra total general y filtrado de registros, selector de tamaño de página (`10`, `25`, `50`, `100` con valor por defecto en **25 registros**) y controles de navegación. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Registro o alta de nuevas Obras Madre (`Itemplan Madre`).
* Carga, edición o reemplazo de documentos de Actas de Certificación.
* Validación económica de costos, aprobación de cotizaciones o generación de solicitudes de Orden de Compra.
* Cancelación o anulación de Obras Madre con carga de sustentos.
* Edición de Órdenes de Compra o partidas adicionales.
* Renderizado y lógica interna de los modales subordinados de auditoría (`HU-PAN-002` a `HU-PAN-006`): esta historia contempla exclusivamente los controles disparadores desde la columna de acciones de la grilla.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad | Cada fila representa una Obra Madre (`M-EXT-YY-MM-XXX`) y expone el conteo exacto de obras hijas vinculadas junto con el acceso de solo lectura a su desglose (`HU-PAN-002`). |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Cálculo / Económica | Las columnas `MONTO`, `ORDEN COMPRA`, `ESTADO OC` y `SOLICITUD` consolidan la situación económica contractual a nivel de la Obra Madre rectora. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La carga inicial, búsqueda, filtrado, ordenamiento, paginación y exportación son operaciones estrictamente de solo lectura e idempotentes sin alteración alguna del histórico. |
| **`RN-GLO-001`** | Transición Observable de Estados | Visualización | Los estados (`REGISTRADO`, `LIQUIDADO`, `TERMINADO`, `EN CERTIFICACIÓN`, `CERTIFICADO`) se muestran únicamente como indicadores informativos de solo lectura, sin habilitar cambios manuales de estado. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios de Empresa Colaboradora (`EECC`) visualizan únicamente las obras madre pertenecientes a su propia contrata. Los perfiles Gestor Pangea, Administrador y Auditoría acceden con visibilidad nacional completa sobre todas las contratas. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-001`** | Informativo (Estado Vacío) | *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."* | Cuando la consulta inicial o filtrada no arroja obras madre coincidentes. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando una búsqueda masiva excede el umbral preventivo de tiempo de espera (10 segundos). |
| **`MSG-PAN-028`** | Informativo (Orientación) | *"La búsqueda sin filtros puede demorar unos segundos adicionales al paginar grandes volúmenes de datos históricos."* | Aviso preventivo al aplicar o limpiar filtros consultando el universo histórico completo sin acotación. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."* | Al detectar sesión caducada o carencia de permisos de acceso al módulo. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Validación de Seguridad"]
        start_node(["🟢 Inicio: Ingreso a Consulta Itemplan Madre"])
        check_auth{"¿Sesión activa y<br>permiso vigente?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear acceso"]
        check_eecc{"¿Perfil pertenece a<br>una EECC?"}
        apply_eecc["Aplicar filtro obligatorio de contrata (RN-GLO-002)"]
        apply_global["Habilitar visibilidad nacional completa"]
    end

    subgraph S2 ["2. Carga Base y Filtros Multicriterio"]
        load_grid["Cargar grilla paginada (25 registros por página, orden cronológico)"]
        opt_filter{"¿Usuario aplica<br>filtros avanzados?"}
        open_modal["Abrir modal de filtros multicriterio"]
        select_proj{"¿Selecciona<br>Proyecto?"}
        load_subproj["Cargar catálogo dependiente de Subproyectos"]
        enter_criteria["Ingresar Código parcial, Subproyecto y/o Estados múltiples"]
        click_accept["Presionar botón Aceptar"]
        check_timeout{"¿Tiempo de respuesta<br>dentro del SLA?"}
        msg_timeout["Notificar MSG-PAN-005 y sugerir acotar filtros"]
    end

    subgraph S3 ["3. Resultados y Acciones de Solo Lectura"]
        check_rows{"¿Existen obras<br>coincidentes?"}
        show_empty["Mostrar estado vacío con mensaje MSG-PAN-001"]
        render_table["Desplegar grilla de 16 columnas, búsqueda rápida y selector de columnas"]
        choose_action{"¿Acción del usuario<br>sobre la bandeja?"}
        act_export["Exportar en PDF, Excel, CSV, Copiar o Imprimir"]
        act_audit["Disparar modal de auditoría (HU-PAN-002 a HU-PAN-006)"]
        end_node(["🔴 Fin: Consulta Completada (Solo Lectura)"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> check_eecc
    check_eecc -- "Sí" --> apply_eecc --> load_grid
    check_eecc -- "No" --> apply_global --> load_grid

    load_grid --> check_timeout
    check_timeout -- "No (Timeout)" --> msg_timeout --> open_modal
    check_timeout -- "Sí" --> check_rows

    check_rows -- "No" --> show_empty --> opt_filter
    check_rows -- "Sí" --> render_table --> opt_filter

    opt_filter -- "Sí" --> open_modal --> select_proj
    select_proj -- "Sí" --> load_subproj --> enter_criteria
    select_proj -- "No" --> enter_criteria
    enter_criteria --> click_accept --> load_grid

    opt_filter -- "No" --> choose_action
    choose_action -- "Exportar" --> act_export --> end_node
    choose_action -- "Auditar Fila" --> act_audit --> end_node
    choose_action -- "Finalizar" --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Estados Observables de Obra Madre (Solo Lectura)
Los estados del ciclo de vida de la Obra Madre se presentan en la consulta y en el selector de filtros bajo las siguientes definiciones operativas:

| Estado Observable | Significado Funcional de Negocio | Disponibilidad de Descarga de Acta |
| :--- | :--- | :--- |
| **`REGISTRADO`** | Obra Madre aperturada inicialmente con obras hijas en asignación o inicio. | Deshabilitada ("Sin Acta") |
| **`LIQUIDADO`** | Obras hijas concluidas físicamente por la contrata con montos consolidados. | Deshabilitada ("Sin Acta") |
| **`TERMINADO`** | Liquidación aprobada técnicamente; sumatoria económica finalizada. | Según emisión registrada |
| **`EN CERTIFICACIÓN`** | Acta emitida en circuito de firmas multinivel (EECC, Jefatura, Gerencia). | Habilitada si existe documento |
| **`CERTIFICADO`** | Certificación técnica y económica completada con Orden de Compra certificada. | Habilitada para descarga directa |

### 5.2 Estados de Interfaz Esperados (To-Be)
1. **Estado de Carga Inicial:** Indicador de progreso mientras se recuperan los primeros 25 registros históricos ordenados cronológicamente.
2. **Estado con Resultados:** Grilla estructurada con cabecera de herramientas (búsqueda rápida, selector de visibilidad de columnas y botones de exportación), barra de paginación inferior y botón flotante de filtros.
3. **Estado Filtrado:** Grilla actualizada reflejando únicamente las obras que cumplen los criterios aplicados, con contador actualizado de registros filtrados.
4. **Estado Vacío (*Empty State*):** Panel informativo centrado mostrando el mensaje `MSG-PAN-001` y acceso inmediato para reabrir y ajustar el modal de filtros.
5. **Estado de Advertencia por Latencia:** Notificación informativa `MSG-PAN-028` para consultas sin filtros o alerta `MSG-PAN-005` en caso de timeout preventivo.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Precarga sin filtros** | Usuario ingresa por primera vez a la bandeja. | Carga las obras ordenadas cronológicamente con paginación en servidor de 25 registros por página y muestra orientación `MSG-PAN-028` si aplica gran volumen. |
| **Búsqueda parcial por código** | Usuario escribe `M-EXT-24-12` en el campo Código Itemplan del modal. | Sugiere coincidencias por autocompletado y, al aceptar, lista todas las obras madre cuyo código contenga esa secuencia. |
| **Cambio de Proyecto con Subproyecto previo** | Usuario cambia el proyecto seleccionado en el modal de filtros. | Limpia el subproyecto anteriormente elegido y recarga la lista dependiente correspondiente al nuevo proyecto. |
| **Selección múltiple de estados** | Usuario selecciona simultáneamente `TERMINADO` y `CERTIFICADO`. | Retorna todas las obras madre que se encuentren en cualquiera de los estados seleccionados. |
| **Cierre de modal sin aceptar** | Usuario modifica filtros en el modal y presiona "Cerrar". | Descarta los cambios no confirmados y mantiene intacta la tabla de resultados actual sin disparar consultas. |
| **Obra Madre sin Acta emitida** | Obra en estado `REGISTRADO` o `LIQUIDADO`. | En la columna de acción, el botón de descarga de acta permanece deshabilitado con indicación explicativa de ausencia de acta. |
| **Personalización de columnas** | Usuario oculta columnas opcionales mediante "Visibilidad de Columna". | La grilla oculta inmediatamente las columnas desmarcadas sin perder la paginación ni los filtros aplicados. |
| **Exportación bajo segregación EECC** | Usuario `EECC` solicita descarga en Excel, CSV o PDF. | El archivo generado contiene exclusivamente las obras pertenecientes a su contrata y consistentes con los filtros vigentes. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-001 @smoke @happy_path
Scenario: Precarga inicial de la bandeja de Obras Madre en modo solo lectura
  Given que el usuario ha iniciado sesión con perfil "Gestor de Obras Pangea"
  When accede a "Menú Principal > Gestión de Obra Madre > Consulta Itemplan Madre"
  Then el sistema muestra la bandeja tabular con paginación de 25 registros por página por defecto
  And muestra las 16 columnas informativas en modo de solo lectura
  And no despliega botones ni opciones para registrar, editar, cancelar obras ni cargar actas

@HU-PAN-001 @happy_path @filters
Scenario: Filtrado multicriterio con proyecto, subproyecto dependiente y estados múltiples
  Given que el usuario visualiza la bandeja principal de Consulta Itemplan Madre
  When presiona el botón "Filtrar"
  And selecciona el proyecto "PLAN 2024"
  Then el selector "Subproyecto" se habilita con los subproyectos pertenecientes a "PLAN 2024"
  When selecciona el subproyecto "CABLEADO DE EDIFICIOS (CV)" y los estados "TERMINADO" y "CERTIFICADO"
  And presiona el botón "Aceptar"
  Then el modal se cierra y la grilla muestra únicamente las Obras Madre que cumplen todos los criterios
  And actualiza el total de registros encontrados en el pie de paginación

@HU-PAN-001 @happy_path @search
Scenario: Búsqueda parcial por código de Itemplan Madre con autocompletado
  Given que el usuario abre el modal de filtros multicriterio
  When ingresa parcialmente "M-EXT-24-12" en el campo "Código Itemplan"
  And presiona el botón "Aceptar"
  Then el sistema lista todas las Obras Madre cuyo código coincida parcialmente con "M-EXT-24-12"

@HU-PAN-001 @happy_path @export
Scenario: Exportación multiformato respetando los filtros activos
  Given que el usuario tiene aplicada una búsqueda filtrada por proyecto "PLAN 2024"
  When presiona cualquiera de los botones "Excel", "CSV" o "PDF"
  Then el sistema genera y descarga el archivo en el formato solicitado
  And el contenido del archivo coincide exactamente con las obras resultantes de los filtros vigentes

@HU-PAN-001 @security @rbac
Scenario: Segregación obligatoria de obras para usuario de Empresa Colaboradora (EECC)
  Given que el usuario ha iniciado sesión con perfil "Gestor de Empresa Colaboradora (EECC)" de la contrata "EECC_NORTE"
  When ingresa a la bandeja de Consulta Itemplan Madre
  Then la grilla exhibe única y exclusivamente Obras Madre asignadas a "EECC_NORTE"
  And no expone registros de ninguna otra contrata ni al limpiar los filtros

@HU-PAN-001 @negative @validation
Scenario: Visualización de estado vacío ante criterios sin resultados
  Given que el usuario abre el modal de filtros multicriterio
  When ingresa un código inexistente "M-EXT-00-00-999" y presiona "Aceptar"
  Then el sistema muestra la grilla vacía acompañada del mensaje oficial "MSG-PAN-001"

@HU-PAN-001 @negative @timeout
Scenario: Manejo de timeout preventivo en consultas históricas masivas
  Given que el usuario ejecuta una consulta amplia sin filtros restrictivos
  When el tiempo de respuesta supera el límite preventivo configurado
  Then el sistema cancela la espera de forma controlada
  And despliega el mensaje oficial "MSG-PAN-005" recomendando acotar los criterios

@HU-PAN-001 @negative @security
Scenario: Denegación de acceso por sesión expirada o falta de permisos
  Given que la sesión del usuario ha caducado o no posee permisos para el módulo
  When intenta cargar la bandeja de Consulta Itemplan Madre o aplicar un filtro
  Then el sistema bloquea la operación y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Bandeja Principal de Consulta de Obras Madre y Filtros (Sistema Actual As-Is)

![Bandeja Principal de Consulta de Obras Madre PangeaCo](assets/listado_gestion_obra_madre_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_madre_pangeaco.png](assets/listado_gestion_obra_madre_pangeaco.png)
* **Descripción Funcional:** Interfaz actual de Consulta Itemplan Madre en producción. Muestra la barra superior con búsqueda rápida (`Buscar registros...`), botones de exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), selector de visibilidad de columnas, grilla tabular de 16 columnas con agrupador por fecha de registro, disparadores de auditoría por fila y el botón flotante de acceso al modal de filtros multicriterio.
* **Brecha / Mockup To-Be:** Pendiente adjuntar diseños Figma To-Be alineados al Design System corporativo (el comportamiento funcional, columnas, paginación por defecto de 25 registros y exclusiones de solo lectura ya se encuentran 100% definidos y validados).

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-USR-001` (Autenticación y Sesión Institucional — Dominio `usuarios`).
* **Dependencia Compartida:** Dominio `usuarios` (Gestión de identidad, roles RBAC y vínculo con Empresa Colaboradora).
* **Historias Subordinadas Disparadas desde esta Bandeja:**
  * `HU-PAN-002`: Consulta Jerárquica de Itemplans Hijas y Visualización de Evidencias.
  * `HU-PAN-003`: Trazabilidad Histórica de Transición de Estados de Obra Madre.
  * `HU-PAN-004`: Auditoría y Trazabilidad de Aprobación Multinivel de Actas de Obra.
  * `HU-PAN-005`: Historial de Solicitudes y Certificaciones de Órdenes de Compra (Log OC).
  * `HU-PAN-006`: Descarga y Visualización de Documentos de Actas Oficiales de Obra.
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_madre.md](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 1)
  * Especificación Técnica SDD: [HU-PAN-001-tecnica.md](HU-PAN-001-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Narrativa de valor, actores RBAC y visibilidad multitenant completamente definidos.
- [x] Matriz de 16 columnas, controles de filtro, paginación (default 25) y exclusiones de solo lectura confirmadas.
- [x] Reglas de negocio (`RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-GLO-001`, `RN-GLO-002`) y mensajes (`MSG-PAN-001`, `MSG-PAN-005`, `MSG-PAN-028`, `MSG-ERR-001`) alineados al SSOT.
- [x] Flujo de proceso oficial `FLUJO-PAN-001` y evidencia visual As-Is adjuntada localmente.
- [ ] Mockups Figma To-Be adjuntados (seguimiento UX, no bloquea el contrato funcional).

### Definition of Done (DoD)
- [ ] Todos los escenarios BDD (`@smoke`, `@happy_path`, `@filters`, `@export`, `@security`, `@negative`) ejecutados y aprobados por QA.
- [ ] Validada la segregación multitenant de perfiles `EECC` versus visibilidad nacional de Administrador, Gestor Pangea y Auditoría Externa.
- [ ] Confirmada la inmutabilidad estricta (`RN-PAN-005`) y la ausencia total de controles de mutación legacy.
- [ ] Revisión y validación funcional aprobada por Product Owner e Integratel.
