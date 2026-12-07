---
id: HU-PAN-007
title: "Especificación Funcional: Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio"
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
last_updated: 2026-12-07
---

# HU-PAN-007 -- Especificación Funcional: Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-007`
* **Título:** Bandeja Principal de Consulta Server-Side de Itemplans Hijos y Filtros Multicriterio
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisitos Obligatorios:** `HU-USR-001` (Autenticación institucional y sesión activa) y `HU-PAN-001` (Bandeja Principal de Obras Madre)
* **Flujo Oficial Asociado:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-06 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-007-input.md` y el flujo oficial `FLUJO-PAN-002`. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea / Control de Despliegue:** Para buscar, explorar y filtrar el universo histórico de obras hijas (`Itemplan`), monitoreando su avance físico, su vinculación jerárquica con la Obra Madre y sus alertas de quiebre.
  * **Gestor de Empresa Colaboradora (EECC):** Para consultar exclusivamente el portafolio de obras asignadas a su contrata, verificando el estado operativo y accediendo a la documentación de sustento.
  * **Jefatura de Obra / Supervisión Técnica:** Para auditar la distribución de obras por proyecto, subproyecto y estado, accediendo de forma ágil a los expedientes técnicos y estaciones.
  * **Auditor de Operaciones / Control Financiero:** Para validar la correspondencia unívoca entre cada Itemplan Hijo y su respectiva Obra Madre, fiscalizando la consistencia de los datos sin riesgo de alteración documental.
* **Quiero:** Disponer de una consola centralizada de consulta con grilla tabular de alto desempeño basada en paginación del lado del servidor (*Server-Side*), que permita buscar y filtrar el universo de obras hijas mediante criterios combinados (Código de Itemplan con máscara de 13 caracteres, Proyecto, Subproyecto dependiente y selección múltiple de Estados del Plan), visualizando el código de obra, su vinculación con la Obra Madre (código y nombre rector), nombre de la obra, subproyecto, cantidad planificada, contrata proveedora, estado operativo y fecha de registro ordenable, contando con disparadores de solo lectura por fila para acceder a los modales de auditoría rápida (Log de Estados, Estaciones con Órdenes de Pedido y Evidencias de Campo) y navegar hacia la vista de detalle individual con georreferenciación en mapa, aplicando controles estrictos de seguridad multitenant que aíslen la información por Empresa Colaboradora.
* **Para:** Proporcionar acceso inmediato, fluido y seguro a la información técnica y de despliegue de todas las obras del territorio nacional, eliminando demoras por carga masiva de datos en el navegador, asegurando cero efectos secundarios sobre los registros históricos al operar en modalidad 100% de solo lectura y garantizando la total confidencialidad comercial entre contratas colaboradoras.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea / Control de Despliegue** | Nacional (todas las contratas) | Consulta paginada server-side, búsqueda rápida global, filtrado multicriterio, ordenamiento y acceso a modales/detalle subordinados. | Solo lectura; sin creación, cancelación ni cambios de estado. |
| **Jefatura de Obra / Supervisión Técnica** | Nacional (todas las contratas) | Auditoría por proyecto, subproyecto y estado; acceso a expedientes técnicos, estaciones y detalle georreferenciado. | Solo lectura; cero facultades de edición o mutación. |
| **Auditor de Operaciones / Control Financiero** | Nacional (todas las contratas) | Fiscalización de correspondencia Obra Hija vs. Obra Madre, alertas de quiebre y navegación hacia bitácoras y POs. | Solo lectura estricta; sin alteración documental. |
| **Gestor de Empresa Colaboradora (EECC)** | Restringido exclusivamente al portafolio de obras asignadas a su contrata (`RN-GLO-002`) | Consulta paginada, búsqueda rápida, filtrado multicriterio y apertura de vistas de solo lectura sobre sus obras asignadas. | Acceso bloqueado a obras de otras empresas colaboradoras (`MSG-ERR-001`). |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En el modelo operativo de PangeaCo, las obras hijas (`Itemplan`) representan la unidad elemental de despliegue en campo (por ejemplo, el cableado vertical y horizontal de un edificio residencial o comercial). Mientras la Obra Madre gobierna los aspectos presupuestarios y de facturación macro, la Obra Hija concentra el detalle físico, las estaciones técnicas de Fibra Óptica, las Órdenes de Pedido (`PO`) de Materiales y Mano de Obra con sus partidas baremadas, y las evidencias fotográficas de ejecución.

El usuario arriba a esta consola desde el menú principal (**Gestión de Obra > Consulta de Itemplan**) o mediante navegación jerárquica desde las obras hijas vinculadas en la consulta de Obra Madre (`HU-PAN-002`). Dado el elevado volumen histórico acumulado a lo largo de los años, la bandeja se diseña bajo **paginación en servidor (*Server-Side*)** y en modalidad **100% de solo lectura**, operando de manera uniforme sobre obras en cualquier etapa del ciclo de vida (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`) y actuando como punto de entrada hacia los modales y vistas de auditoría (`HU-PAN-008`, `HU-PAN-009`, `HU-PAN-010`, `HU-PAN-011` y `HU-PAN-012`).

### 2.2 Matriz de Controles de Pantalla y Columnas de la Grilla

| Elemento / Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Buscador Rápido Global** | Campo de texto libre | No | Permite ingresar un texto libre para filtrar de forma dinámica sobre las columnas visibles de la grilla mediante consulta asíncrona al servidor. |
| **Selector de Registros por Página** | Lista desplegable | **Sí** | Opciones permitidas: `10`, `25`, `50` y `100` registros por página. Inicia por defecto en **`10`**. Al cambiar el valor, solicita al servidor el nuevo bloque desde la página 1 (`RN-PAN-013`). |
| **Botón "Filtrar" (Disparador Modal)** | Botón de acción | No | Abre la ventana modal de filtrado multicriterio para refinar la consulta histórica. |
| **Modal Filtro: Código Itemplan** | Campo de texto con máscara | No | Acepta el código de la obra hija con máscara exacta de 13 caracteres (`99-9999999999`, ej. `24-0000000001`). Si se deja vacío no restringe por este criterio; si se ingresa un patrón incompleto o inválido, bloquea la consulta y muestra `MSG-PAN-009`. |
| **Modal Filtro: Proyecto** | Selector desplegable con autocompletado | No | Lista los proyectos generales disponibles del catálogo (ej. *Cableado de Edificios*). Al seleccionar un proyecto, actualiza en cascada las opciones del selector de Subproyecto. |
| **Modal Filtro: Subproyecto** | Selector desplegable dependiente | No | Lista únicamente los subproyectos asociados al proyecto elegido (ej. *FTTH Edificios*). Si no existe proyecto seleccionado, permanece deshabilitado o muestra la opción general "Seleccionar". |
| **Modal Filtro: Estado Plan** | Selector de selección múltiple | No | Permite elegir uno o varios estados del catálogo oficial (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`) para filtrar simultáneamente (`RN-GLO-001`). |
| **Modal Filtro: Botón "Aceptar"** | Botón de confirmación | **Sí** | Valida la máscara del código (si fue ingresado), cierra la ventana modal, envía los criterios seleccionados al servidor y recarga la grilla posicionándose en la primera página. |
| **Modal Filtro: Botón "Cerrar"** | Botón de cierre | No | Cierra la ventana modal descartando las modificaciones no aplicadas y conservando intacta la grilla actual. |
| **Grilla: Acción "Ingresar"** | Disparador de acción por fila | Solo lectura | Navega hacia la vista completa de Ficha de Detalle Individual de Obra, Última Bitácora y Mapa Georreferenciado (`HU-PAN-011`) con sus pestañas de ciclo de vida (`HU-PAN-012`). |
| **Grilla: Acción "Ver Log"** | Disparador de acción por fila | Solo lectura | Abre la ventana modal con la trazabilidad cronológica de transiciones de estado del Itemplan Hijo (`HU-PAN-008`) sin perder los filtros ni la página activa. |
| **Grilla: Acción "Ver Estaciones"** | Disparador de acción por fila | Solo lectura | Abre la ventana modal de Estaciones de Fibra Óptica con paneles diferenciados de Órdenes de Pedido de Materiales y Mano de Obra (`HU-PAN-009`). |
| **Grilla: Acción "Evidencia"** | Disparador de acción por fila | Solo lectura | Abre la ventana modal para consultar metadatos y descargar archivos de sustento técnico de campo (`HU-PAN-010`). Visible únicamente para obras en estados posteriores a `DISEÑO`. |
| **Grilla: ITEM PLAN** | Texto alfanumérico / Enlace | Solo lectura | Código único de 13 caracteres de la Obra Hija (`YY-XXXXXXXXXX`). Si la obra presenta un quiebre técnico activo, antepone un indicador destacado de alerta con tooltip descriptivo del motivo y observaciones del incidente (`RN-PAN-007`). |
| **Grilla: ITEM PLAN(M)** | Texto alfanumérico | Solo lectura | Código identificador de la Obra Madre asociada (`M-EXT-YY-MM-XXX`) que rige contractualmente sobre la obra hija (`RN-PAN-001`). |
| **Grilla: NOMBRE PLAN(M)** | Texto libre | Solo lectura | Denominación descriptiva de la Obra Madre rectora (ej. *cableado edificios 2024*). |
| **Grilla: NOMBRE PLAN** | Texto libre | Solo lectura | Denominación descriptiva de la Obra Hija (ej. *EDIFICIO RESIDENCIAL LOS ALMENDROS - BLOCK B*). |
| **Grilla: SUBPROYECTO** | Texto libre | Solo lectura | Nombre descriptivo del subproyecto de telecomunicaciones (ej. *FTTH EDIFICIOS*). |
| **Grilla: CANTIDAD** | Valor numérico entero | Solo lectura | Factor planificado de unidades o accesos proyectados en la intervención (ej. `48` departamentos). Muestra guion (`-`) si no aplica. |
| **Grilla: PROVEEDOR** | Texto libre | Solo lectura | Razón social de la Empresa Colaboradora (EECC) o contrata asignada a la ejecución (ej. *COBRA PERU S.A.*). |
| **Grilla: ESTADO** | Etiqueta de estado | Solo lectura | Estado operativo actual de la obra presentado mediante insignia estandarizada del Design System según la fase del ciclo de vida. |
| **Grilla: FECHA REGISTRO** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | Solo lectura | Estampa cronológica de creación inicial de la obra. Soporta ordenamiento ascendente y descendente en servidor. |
| **Paginador y Resumen Cuantitativo** | Texto informativo y controles de navegación | Solo lectura | Expone el resumen: *"Mostrando registros del {inicio} al {fin} de un total de {total_filtrados} (de {total_general} registros)"*, junto con controles Primera, Anterior, Números de página, Siguiente y Última. |
| **Control de Acceso Multitenant (EECC)** | Restricción de sesión en servidor | **Sí** | Aplica filtro obligatorio automático en el servidor para que los usuarios de una Empresa Colaboradora reciban exclusivamente obras asignadas a su contrata (`RN-GLO-002`). |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Acciones transaccionales de creación, alta o importación masiva de nuevos Itemplans Hijos.
* Botón y modal de "Cancelar Itemplan" con carga de sustento comprimido y selección de motivo de anulación (excluido por política estricta de solo lectura).
* Botón y acción de "Mandar a diseño" con actualización directa sobre el estado del plan.
* Mecanismos de edición, reajuste o recálculo de partidas y materiales en Órdenes de Pedido.
* Contenido interno y lógica específica del modal de Log de Estados (`HU-PAN-008`), modal de Estaciones y Detalle de PO (`HU-PAN-009`), modal de Evidencias de Campo (`HU-PAN-010`), vista completa de Ficha Técnica y Mapa (`HU-PAN-011`) y pestañas de ciclo de vida / Bitácora de Situaciones (`HU-PAN-012`).
* Exportación masiva de reportes a formatos externos (`.xlsx`, `.csv`) en background.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Todo Itemplan Hijo solo existe vinculado a su Itemplan Madre y expone obligatoriamente en la bandeja las columnas `ITEM PLAN(M)` y `NOMBRE PLAN(M)`. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | Toda búsqueda, filtrado, paginación y navegación desde la bandeja es 100% idempotente y de solo lectura; bajo ninguna circunstancia dispara transiciones de estado ni escrituras. |
| **`RN-PAN-007`** | Clasificación de Estado de Validación e Indicador de Quiebre | Visualización Operativa | Cuando un Itemplan Hijo registra un quiebre técnico activo, la columna `ITEM PLAN` antepone un indicador destacado de alerta con tooltip contextual que informa el motivo del quiebre y las observaciones registradas. |
| **`RN-PAN-013`** | Consulta Paginada Server-Side y Filtrado Multicriterio | Rendimiento / Validación | La bandeja opera con paginación en servidor (bloques de `10`, `25`, `50`, `100`, por defecto `10`), retorna total general y total filtrado, soporta ordenamiento y procesa filtros combinados (Código Itemplan con máscara de 13 caracteres, Proyecto, Subproyecto dependiente y Estados múltiples). |
| **`RN-GLO-001`** | Secuencia Obligatoria de Estados del Itemplan | Ciclo de Vida Observable | Los estados observables expuestos en el filtro múltiple y en la columna `ESTADO` corresponden al catálogo oficial del ciclo de vida de la obra. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios pertenecientes a una Empresa Colaboradora solo visualizan obras asignadas a su contrata; los perfiles centrales y de auditoría acceden a nivel nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-001`** | Informativo (Estado Vacío) | *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."* | Desplegado en el cuerpo de la grilla cuando la consulta paginada no arroja coincidencias. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Notificación de advertencia cuando la consulta supera el umbral preventivo de espera. |
| **`MSG-PAN-009`** | Error de Validación | *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."* | Alerta de validación en el modal de filtros cuando se ingresa un código Itemplan incompleto o fuera de patrón. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar obras de la empresa colaboradora seleccionada."* | Denegación por control de seguridad multitenant cuando se intenta forzar el acceso a obras de otra contrata o sesión no autorizada. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Carga Paginada Inicial"]
        start_node(["🟢 Inicio: Acceso a Gestión de Obra > Consulta de Itemplan"])
        check_auth{"¿Sesión activa y perfil<br>autorizado (RN-GLO-002)?"}
        err_auth["Bloquear acceso y mostrar MSG-ERR-001"]
        load_initial["Solicitar página 1 al servidor (10 registros/pág., aplicando filtro EECC si corresponde)"]
    end

    subgraph S2 ["2. Búsqueda Rápida y Filtros Multicriterio"]
        decision_filter{"¿Usuario aplica búsqueda rápida<br>o abre modal Filtrar?"}
        open_modal["Abrir modal Filtrar: Itemplan (13 chars), Proyecto -> Subproyecto y Estados múltiples"]
        validate_mask{"¿Código Itemplan vacío o<br>válido (99-9999999999)?"}
        err_mask["Mostrar alerta MSG-PAN-009 y mantener modal abierto"]
        apply_query["Ejecutar consulta server-side reiniciando a página 1"]
        check_timeout{"¿Respuesta dentro<br>del tiempo límite?"}
        err_timeout["Notificar MSG-PAN-005 y sugerir acotar filtros"]
    end

    subgraph S3 ["3. Visualización Tabular y Navegación Solo Lectura"]
        check_data{"¿Existen obras<br>coincidentes?"}
        show_empty["Renderizar estado vacío con mensaje oficial MSG-PAN-001"]
        render_grid["Renderizar grilla con vínculo Obra Madre, alerta de quiebre (RN-PAN-007) y resumen cuantitativo"]
        decision_action{"¿Qué acción de solo lectura<br>ejecuta el usuario?"}
        act_paginate["Cambiar página, tamaño de bloque (10/25/50/100) u orden por Fecha Registro"]
        act_log["Abrir modal Ver Log (HU-PAN-008) sin perder estado"]
        act_est["Abrir modal Ver Estaciones (HU-PAN-009) sin perder estado"]
        act_evi["Abrir modal Evidencia (HU-PAN-010, estados > DISEÑO)"]
        act_det["Navegar a Detalle Individual y Mapa (HU-PAN-011 / HU-PAN-012)"]
        end_node(["🔴 Fin: Consulta de Obra Hija Completada"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> load_initial --> check_timeout
    check_timeout -- "No" --> err_timeout --> decision_filter
    check_timeout -- "Sí" --> check_data
    check_data -- "No" --> show_empty --> decision_filter
    check_data -- "Sí" --> render_grid --> decision_action

    decision_action -- "Filtrar / Buscar" --> decision_filter
    decision_filter -- "Modal Filtrar" --> open_modal --> validate_mask
    decision_filter -- "Buscador Rápido" --> apply_query
    validate_mask -- "No" --> err_mask --> open_modal
    validate_mask -- "Sí" --> apply_query --> check_timeout

    decision_action -- "Paginar / Ordenar" --> act_paginate --> apply_query
    decision_action -- "Ver Log" --> act_log --> end_node
    decision_action -- "Ver Estaciones" --> act_est --> end_node
    decision_action -- "Evidencia" --> act_evi --> end_node
    decision_action -- "Ingresar a Detalle" --> act_det --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Disposición Funcional Esperada en la Consola To-Be
1. **Cabecera y Barra de Utilidades:** Presenta las migas de pan (`Gestión de Obra > Consulta de Itemplan`), el selector de cantidad de registros por página (`10`, `25`, `50`, `100`; inicial en `10`), el buscador rápido global y el botón **"Filtrar"** para invocar el modal de criterios combinados.
2. **Grilla Tabular de 10 Columnas:** Expone de izquierda a derecha la columna `ACCIÓN` (con los disparadores de solo lectura `Ingresar`, `Ver Log`, `Ver Estaciones` y `Evidencia` —este último visible solo en estados posteriores a `DISEÑO`—) seguida por `ITEM PLAN` (con indicador de alerta de quiebre y tooltip cuando exista quiebre activo), `ITEM PLAN(M)`, `NOMBRE PLAN(M)`, `NOMBRE PLAN`, `SUBPROYECTO`, `CANTIDAD`, `PROVEEDOR`, `ESTADO` y `FECHA REGISTRO` (ordenable).
3. **Preservación de Contexto ante Modales:** La apertura y cierre de los modales de auditoría rápida (`HU-PAN-008`, `HU-PAN-009`, `HU-PAN-010`) ocurre de forma asíncrona sobre la misma pantalla sin recargar la página ni perder los filtros, ordenamiento ni la página activa del usuario.

### 5.2 Estados de Interfaz Observables
* **Estado Cargando:** Indicador no bloqueante durante la solicitud server-side de la página o filtros.
* **Estado con Resultados:** Grilla poblada con resumen cuantitativo exacto (*"Mostrando registros del {inicio} al {fin} de un total de {total_filtrados} (de {total_general} registros)"*) y paginador activo.
* **Estado Vacío:** Mensaje oficial `MSG-PAN-001` en el cuerpo de la grilla con acceso inmediato al botón "Filtrar" para ajustar criterios.
* **Estado Error / Timeout:** Aviso contextual `MSG-PAN-005` ante tiempo de espera excedido o `MSG-ERR-001` ante denegación de permisos.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Navegación desde Obra Madre (`HU-PAN-002`)** | Usuario llega a Consulta de Itemplan mediante enlace contextual. | Carga la bandeja paginada en servidor aplicando el filtro o contexto de origen y manteniendo modo 100% solo lectura. |
| **Cambio de Proyecto en Modal Filtrar** | Usuario cambia el Proyecto seleccionado previamente. | Limpia el valor anterior de Subproyecto y recarga en cascada únicamente los subproyectos del nuevo proyecto. |
| **Obra en estado `REGISTRADO` o `DISEÑO`** | Fila corresponde a una obra en etapa temprana sin evidencias de campo. | Mantiene visibles `Ingresar`, `Ver Log` y `Ver Estaciones`, y oculta el disparador `Evidencia` (visible solo en estados posteriores a `DISEÑO`). |
| **Obra sin factor planificado (`CANTIDAD`)** | Registro histórico no tiene cantidad planificada asignada. | La columna `CANTIDAD` despliega un guion (`-`) sin alterar el alineamiento ni generar errores de formato. |
| **Código Itemplan con formato incompleto** | Usuario digita `24-123` y presiona "Aceptar". | Bloquea el envío al servidor y muestra `MSG-PAN-009` junto al campo en el modal. |
| **Cierre de modal de filtros sin aplicar** | Usuario modifica filtros en el modal y pulsa "Cerrar". | Descarta los cambios temporales y mantiene intactos los resultados y la página vigente de la grilla. |
| **Timeout en consulta sobre universo masivo** | Búsqueda libre o sin filtros excede el umbral de espera. | Cancela la petición de forma controlada y muestra `MSG-PAN-005` sugiriendo acotar por proyecto o criterios específicos. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-007 @smoke @happy_path
Scenario: Carga inicial server-side con 10 registros por página y trazabilidad de Obra Madre
  Given que el usuario con perfil "Gestor de Obras Pangea" ha iniciado sesión correctamente
  When accede al módulo "Gestión de Obra > Consulta de Itemplan"
  Then la bandeja solicita al servidor la página 1 con "10" registros por defecto
  And muestra las columnas "ACCIÓN", "ITEM PLAN", "ITEM PLAN(M)", "NOMBRE PLAN(M)", "NOMBRE PLAN", "SUBPROYECTO", "CANTIDAD", "PROVEEDOR", "ESTADO" y "FECHA REGISTRO"
  And presenta el texto resumen con el rango visible, total filtrado y total general de registros

@HU-PAN-007 @happy_path @filters
Scenario: Filtrado multicriterio combinado con Proyecto, Subproyecto en cascada y Estados múltiples
  Given que el usuario pulsa el botón "Filtrar" en la bandeja de Consulta de Itemplan
  When selecciona el proyecto "Cableado de Edificios"
  Then el selector "Subproyecto" carga exclusivamente los subproyectos vinculados a "Cableado de Edificios"
  When selecciona el subproyecto "FTTH Edificios" y los estados "EN OBRA" y "LIQUIDADO"
  And presiona el botón "Aceptar"
  Then el modal se cierra y la grilla muestra desde la página 1 únicamente las obras que cumplen todos los criterios

@HU-PAN-007 @happy_path @quiebre
Scenario: Visualización de alerta de quiebre técnico activo y tooltip en columna ITEM PLAN
  Given que la obra hija "24-0000000001" presenta un quiebre técnico activo en el histórico
  When la obra se visualiza en la bandeja principal
  Then la celda de "ITEM PLAN" muestra el indicador destacado de alerta antes del código "24-0000000001"
  And al pasar el puntero sobre el indicador se visualiza el tooltip con el motivo del quiebre y las observaciones

@HU-PAN-007 @happy_path @actions
Scenario: Visibilidad condicional de Evidencia y preservación de estado al abrir modales
  Given que la bandeja muestra en la página 2 una obra en estado "DISEÑO" y otra en estado "EN OBRA"
  Then la fila en estado "DISEÑO" no exhibe el botón "Evidencia" y la fila en estado "EN OBRA" sí lo exhibe
  When el usuario abre y cierra el modal "Ver Log" de la obra en estado "EN OBRA"
  Then permanece en la página 2 conservando intactos todos los filtros y el ordenamiento aplicados

@HU-PAN-007 @negative @validation
Scenario: Bloqueo por código Itemplan incompleto en modal de filtros
  Given que el usuario abre el modal "Filtrar"
  When ingresa "24-0001" en "Código Itemplan" y pulsa "Aceptar"
  Then el sistema impide enviar la consulta
  And muestra el mensaje de validación "MSG-PAN-009"

@HU-PAN-007 @negative @empty
Scenario: Búsqueda sin coincidencias muestra mensaje oficial MSG-PAN-001
  Given que el usuario ingresa un código Itemplan válido "24-9999999999" sin registros en el histórico
  When pulsa "Aceptar" en el modal de filtros
  Then la grilla exhibe el mensaje oficial "MSG-PAN-001" y contador de registros filtrados igual a cero

@HU-PAN-007 @negative @security
Scenario: Restricción multitenant para usuario de Empresa Colaboradora (EECC)
  Given que el usuario pertenece a la Empresa Colaboradora "COBRA PERU S.A."
  When consulta la bandeja de Itemplans Hijos
  Then visualiza exclusivamente obras asignadas al proveedor "COBRA PERU S.A."
  And ante un intento forzado de consultar obras de otra contrata el sistema bloquea el acceso mostrando "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Bandeja Principal de Consulta de Itemplan en Sistema Legacy

![Bandeja Principal de Consulta de Itemplan As-Is](assets/listado_gestion_obra_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** Sistema Actual (As-Is)
* **Descripción Funcional:** Vista panorámica de la consola principal de Consulta de Itemplan. Exhibe la barra de migas de pan, las utilidades de consulta, el selector de registros por página, el buscador rápido, el botón de filtrado y la grilla tabular con las columnas de acción (`Ingresar`, `Ver Log`, `Ver Estaciones`, `Evidencia`), `ITEM PLAN` (con indicador de alerta de quiebre cuando aplica), `ITEM PLAN(M)`, `NOMBRE PLAN(M)`, `NOMBRE PLAN`, `SUBPROYECTO`, `CANTIDAD`, `PROVEEDOR`, `ESTADO` y `FECHA REGISTRO`. En el sistema To-Be se suprimen definitivamente todos los controles legacy de mutación (cancelación de Itemplan, pase a diseño o carga masiva).

### Referencia Visual 02: Apertura Contextual de Modal de Auditoría Rápida desde la Bandeja

![Modal de Log de Estados invocado desde Bandeja As-Is](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png)

* **Archivo Local:** [modal_log_estados_itemplan_gestion_obra_pangeaco.png](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png)
* **Tipo de Referencia:** Sistema Actual (As-Is)
* **Descripción Funcional:** Ilustra la invocación asíncrona de una ventana modal de auditoría rápida (`HU-PAN-008`) desde la columna de acciones de `HU-PAN-007`, manteniendo al usuario anclado en la consola sin perder la paginación ni los filtros previamente aplicados.
* **Brecha / Mockup To-Be:** Pendiente adjuntar prototipos Figma de alta fidelidad por parte del equipo UX/UI.

---

## 9. Dependencias y Trazabilidad

* **Historias Prerrequisito:** `HU-USR-001` (Autenticación y RBAC) y `HU-PAN-001` (Bandeja Principal de Obras Madre).
* **Dependencia Compartida:** Dominio `usuarios` (autenticación, perfiles RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Subordinadas Invocadas desde esta Bandeja (`HL-PAN-002`):**
  * `HU-PAN-008`: Modal de Log de Estados del Itemplan Hijo.
  * `HU-PAN-009`: Modal de Estaciones (FO) y Detalle de Órdenes de Pedido (`PO MAT/MO`).
  * `HU-PAN-010`: Modal de Consulta y Descarga de Evidencias de Campo.
  * `HU-PAN-011`: Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa.
  * `HU-PAN-012`: Pestañas de Ciclo de Vida (`Licencia`, `En Obra`, `Liquidado`, `Terminado`) y Bitácora de Situaciones.
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 8)
  * Especificación Técnica SDD: [HU-PAN-007-tecnica.md](HU-PAN-007-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Borrador funcional `HU-PAN-007-input.md` auditado y alineado con `FLUJO-PAN-002`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-007`, `RN-PAN-013`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-001`, `MSG-PAN-005`, `MSG-PAN-009`, `MSG-ERR-001` validados contra el SSOT.
- [x] Exclusiones estrictas de solo lectura y fronteras con `HU-PAN-008`..`HU-PAN-012` claramente delimitadas.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/` con enlaces relativos.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando paginación server-side (10/25/50/100), máscara 13 caracteres (`MSG-PAN-009`), cascada Proyecto $\rightarrow$ Subproyecto, alerta de quiebre y estado vacío (`MSG-PAN-001`).
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) y ausencia total de botones legacy de mutación.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
