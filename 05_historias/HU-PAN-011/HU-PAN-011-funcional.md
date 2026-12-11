---
id: HU-PAN-011
title: "Especificación Funcional: Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-005
  - RN-PAN-017
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-011 -- Especificación Funcional: Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-011`
* **Título:** Ficha Técnica de Obra Hija, Última Bitácora y Geolocalización en Mapa Interactivo
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Detalle Consulta Individual
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio)
* **Flujo Oficial Asociado:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-011-input.md` y el flujo oficial `FLUJO-PAN-002`, formalizando la Ficha Técnica de Obra Hija, la tarjeta de última bitácora/observación/quiebre, el visor cartográfico georreferenciado con manejo de estado vacío `MSG-PAN-015`, el contenedor anfitrión de pestañas (`HU-PAN-012`) y la erradicación de efectos secundarios de escritura (`RN-PAN-005`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea / Supervisor Técnico:** Para acceder a una vista panorámica individual de un Itemplan Hijo consultando sus datos maestros de planificación, la descripción de la última situación operativa reportada en campo (junto con posibles observaciones de validación o comentarios de quiebre/rechazo) y la geolocalización exacta del inmueble intervenido sobre un mapa interactivo.
  * **Ingeniero de Campo / Supervisor de Planta Externa:** Para verificar las coordenadas geográficas (Latitud y Longitud) asignadas al predio, validar visualmente el entorno urbano del proyecto mediante el visor cartográfico y cotejar la coherencia entre la ubicación física de la obra y lo reportado por la contrata.
  * **Gestor de Empresa Colaboradora (EECC):** Para revisar la ficha técnica consolidada de las obras adjudicadas a su empresa, verificando plazos vigentes, observaciones de supervisión y ubicación georreferenciada.
  * **Auditor Técnico / Control de Calidad:** Para fiscalizar los datos maestros de origen, la coherencia cronológica entre el registro inicial y el último estado operativo, las alertas de quiebre y el emplazamiento cartográfico sin riesgo de alterar datos históricos.
* **Quiero:** Disponer de una pantalla dedicada de **Detalle Consulta Individual** que, al ser invocada desde una fila de la bandeja principal (`HU-PAN-007`) mediante la acción **"Ingresar"**, presente de forma estructurada y en modalidad estrictamente de solo lectura la **Ficha Técnica** del plan, una tarjeta destacada con la **Descripción última bitácora** (acompañada de la observación de validación técnica y del comentario de rechazo/quiebre cuando existan), un **Panel de Ubicación** con métricas geográficas y proveedor acompañado de un visor cartográfico interactivo centrado automáticamente en las coordenadas registradas de la obra con marcador y zoom urbano (desplegando el aviso oficial `MSG-PAN-015` si no registra coordenadas válidas), y sirviendo como contenedor anfitrión para la navegación contextual entre las pestañas del ciclo de vida (`HU-PAN-012`); garantizando un entorno 100% idempotente, sin escrituras en segundo plano ni geolocalización basada en el dispositivo del usuario.
* **Para:** Centralizar la supervisión técnica, temporal y geográfica de cada obra en una única interfaz ejecutiva de alta fidelidad, erradicando discrepancias de ubicación en campo, preservando la inmutabilidad del repositorio histórico y eliminando la anomalía del sistema anterior donde la consulta de un registro disparaba cambios silenciosos de estado.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea / Supervisor Técnico** | Nacional (todas las obras hijas en cualquier estado) | Consultar Ficha Técnica, última bitácora, observaciones/quiebres, explorar mapa interactivo y navegar hacia pestañas (`HU-PAN-012`) o retornar por miga de pan. | Solo lectura estricta; sin controles de edición, recálculo ni cambio de estado. |
| **Ingeniero de Campo / Supervisor de Planta Externa** | Nacional | Verificar coordenadas geográficas, revisar entorno urbano en el visor cartográfico y cotejar última situación reportada. | Solo lectura estricta; sin edición de coordenadas ni captura GPS del dispositivo. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre obras hijas asignadas a su contrata (`RN-GLO-002`) | Consultar Ficha Técnica, plazos, observaciones y mapa georreferenciado de sus obras adjudicadas. | Acceso bloqueado a obras de otras contratas (`MSG-ERR-001`), incluso mediante URL directa. |
| **Auditor Técnico / Control de Calidad** | Nacional (todas las contratas) | Auditar trazabilidad cronológica, alertas de quiebre y ubicación georreferenciada histórica. | Solo lectura estricta; cero facultades operativas de modificación. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En los despliegues de redes FTTH y cableado de edificios de PangeaCo, cada Itemplan Hijo constituye la unidad física de ejecución que recorre las etapas de registro, diseño, gestión de licencias municipales, ejecución en obra, pre-liquidación, liquidación técnica, terminación y certificación. Supervisores, ingenieros de planta externa y auditores requieren consultar el expediente individual de cualquier obra (independientemente de su estado actual: `REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN OBRA`, `LIQUIDADO`, `TERMINADO` o `CERTIFICADO`) para verificar sus especificaciones, plazos, la última contingencia reportada en campo y su ubicación espacial exacta.

En el sistema legacy, esta vista acoplaba la ficha de consulta con formularios mutativos y presentaba dos defectos críticos: (a) la simple apertura de la pantalla disparaba una transición silenciosa hacia el estado `TERMINADO` si la obra cumplía ciertas condiciones de planta externa, y (b) el componente cartográfico podía intentar centrar o sobrescribir la ubicación con la geolocalización del navegador del usuario. En la nueva plataforma, la vista se rediseña como un expediente 100% de solo lectura e idempotente (`RN-PAN-005`), manteniendo una disposición estructurada con la Ficha Técnica y Última Bitácora, el Panel de Ubicación con Mapa Interactivo y el contenedor inferior de pestañas del ciclo de vida (`HU-PAN-012`).

### 2.2 Matriz de Controles y Campos de "Detalle Consulta Individual"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Acción "Ingresar"** | Botón de acción por fila | Sí | Ubicado en la columna de acciones de la bandeja principal (`HU-PAN-007`). Captura el identificador de la obra hija y abre la pantalla de Detalle Consulta Individual. |
| **Miga de Pan (Breadcrumb)** | Navegación jerárquica | Sí | Presenta la ruta `Bienvenido > Consulta Obra > Detalle Consulta`. El enlace **"Consulta Obra"** permite retornar a la bandeja principal (`HU-PAN-007`). |
| **Cabecera: Título "DETALLE CONSULTA"** | Encabezado de página | Sí | Muestra el título principal **"DETALLE CONSULTA"** y el subtítulo **"Info. Detalle"**. |
| **Panel Info. Obra: Código Itemplan** | Encabezado de panel | Sí | Muestra el código de 13 caracteres de la obra consultada con el formato `itemplan: {código}` (ej. `itemplan: 25-5592500056`). |
| **Panel Info. Obra: "Fecha Registro"** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | Sí | Expone la marca temporal original de alta de la obra en el sistema (ej. `2025-03-26 10:53:42`). |
| **Panel Info. Obra: "Fecha Último Estado"** | Fecha y hora (`YYYY-MM-DD HH:mm:ss`) | Sí | Expone la marca temporal de la transición operativa más reciente de la obra (ej. `2025-04-01 16:53:55`). |
| **Panel Info. Obra: "NOMBRE PLAN"** | Texto de solo lectura | Sí | Muestra la denominación técnica o comercial asignada a la obra (ej. `Halcones III(Oled Inmobiliaria)-SURQUILLO`), o guion (`-`) si no dispone de nombre. |
| **Panel Info. Obra: "SUBPROYECTO"** | Texto de solo lectura | Sí | Muestra el subproyecto específico al que pertenece la obra (ej. `CABLEADO DE EDIFICIOS (CV)`). |
| **Panel Info. Obra: "ESTADO PLAN"** | Indicador de estado | Sí | Expone el estado operativo vigente del Itemplan Hijo (ej. `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`). |
| **Panel Info. Obra: "CANTIDAD"** | Texto numérico entero | Sí | Muestra el factor planificado asignado a la obra (ej. cantidad de departamentos o accesos proyectados: `50`). |
| **Panel Info. Obra: "FASE"** | Texto descriptivo / Año | Sí | Muestra el año o fase de despliegue al que pertenece la obra (ej. `2025`). |
| **Panel Info. Obra: "FECHA INICIO"** | Fecha (`YYYY-MM-DD`) | Sí | Muestra la fecha de inicio programada o efectiva de los trabajos (ej. `2025-03-26`), o guion (`-`) si no está registrada. |
| **Panel Info. Obra: "FECHA PREV. EJECUCIÓN"** | Fecha (`YYYY-MM-DD`) | Sí | Muestra la fecha comprometida o prevista para la culminación de la obra (ej. `2025-04-25`), o guion (`-`) si no está registrada. |
| **Tarjeta: "Descripción última bitácora"** | Tarjeta informativa destacada | Sí | Muestra la descripción de la situación técnica más reciente reportada en la bitácora de campo (ej. `Terminado con Potencia`). Si no existen reportes registrados, muestra `"Sin situaciones registradas"`. |
| **Tarjeta: "Observación" (Validación Técnica)** | Bloque informativo condicional | No | Presenta las observaciones técnicas registradas durante la supervisión o validación de la obra. Si no existen observaciones, el bloque se oculta o expone guion (`-`). |
| **Panel Ubicación: Cabecera "Ubicación de la Obra"** | Encabezado de panel | Sí | Expone el título **"Ubicación de la Obra"** con el subtítulo **"Coordenadas en el mapa"**. |
| **Panel Ubicación: "Latitud"** | Valor numérico decimal con signo | Sí | Muestra la latitud registrada de la obra (ej. `-12.104796807737209`), o guion (`-`) cuando no esté registrada o resulte inválida. |
| **Panel Ubicación: "Longitud"** | Valor numérico decimal con signo | Sí | Muestra la longitud registrada de la obra (ej. `-77.02197521925275`), o guion (`-`) cuando no esté registrada o resulte inválida. |
| **Panel Ubicación: "Proveedor"** | Texto de solo lectura | Sí | Muestra el nombre comercial o razón social de la Empresa Colaboradora (`EECC`) asignada (ej. `PANGEA` o `COBRA PERU S.A.`). |
| **Panel Ubicación: "ZONAL"** | Texto informativo | No | Muestra la demarcación o zonal geográfica asignada (ej. `LIMA METROPOLITANA`), o guion (`-`) si no está registrada. |
| **Panel Ubicación: "CÓDIGO CENTRAL"** | Código alfanumérico / Texto | No | Muestra la central de telecomunicaciones o nodo ancla vinculado (ej. `CENTRAL SAN ISIDRO`), o guion (`-`) si no está registrado. |
| **Panel Ubicación: Visor Cartográfico Interactivo** | Mapa interactivo | Sí | Renderiza el mapa interactivo centrado automáticamente en las coordenadas (`Latitud`, `Longitud`) de la obra con zoom urbano (`14-16`), marcador geográfico con etiqueta de la obra y controles de acercamiento, desplazamiento y vista Mapa/Satélite. |
| **Panel Ubicación: Estado Vacío por Coordenadas** | Aviso informativo condicional | No | Cuando la obra carece de coordenadas válidas o se encuentran fuera del rango territorial admisible, reemplaza el mapa por un contenedor centrado con el mensaje oficial `MSG-PAN-015`, sin afectar la visualización del resto de la ficha. |
| **Panel Ubicación: "Comentario de rechazo" / Quiebre** | Bloque de alerta condicional | No | Se despliega únicamente cuando la obra presenta condición activa de rechazo o quiebre, mostrando el comentario explicativo del incidente. |
| **Contenedor Inferior: "Gestionar Obra"** | Contenedor maestro de pestañas | Sí | Franja inferior **"Gestionar Obra — Situación actual de la obra"** con la barra de pestañas (`Licencia`, `En Obra`, `Liquidado`, `Terminado`), seleccionando por defecto la pestaña correspondiente al estado actual de la obra y alojando el detalle operativo de `HU-PAN-012`. |
| **Control Multitenant EECC** | Validación transparente de seguridad | Sí | Verifica en servidor que el usuario `EECC` pertenezca a la contrata de la obra consultada (`RN-GLO-002`); ante intento no autorizado bloquea la vista con `MSG-ERR-001`. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Contenido interno detallado de las cuatro pestañas del ciclo de vida (`Licencia`, `En Obra`, `Liquidado`, `Terminado`), sub-modal de comprobantes y modal de Bitácora de Situaciones (cubiertos por `HU-PAN-012`).
* Formularios o modales legacy de edición de Órdenes de Pedido (`PO`), alta de partidas, modificación de cantidades o recálculo de costos.
* Botones operativos de **"Agregar Entidad"**, registro de expedientes de licencia o alta de comprobantes de pago.
* Modales de **"Ejecutar Diseño"**, **"Cargar Evidencias"** o subida de archivos comprimidos (`.zip`/`.rar`).
* Acciones de cancelación de obra o cancelación de órdenes de pedido.
* Uso de geolocalización basada en el dispositivo o navegador del usuario.
* Efecto secundario legacy de actualización silenciosa del estado de la obra a `TERMINADO` al abrir la vista.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Todo Itemplan Hijo consultado en detalle conserva su vínculo de trazabilidad técnica y presupuestaria hacia su Obra Madre rectora. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La apertura de la vista y la exploración de sus paneles son 100% de solo lectura e idempotentes; cero transiciones silenciosas de estado y cero escrituras secundarias. |
| **`RN-PAN-017`** | Ficha Técnica, Última Bitácora y Renderizado Georreferenciado | Visualización / Georreferenciación | Presenta los datos maestros de la obra, la descripción de la última bitácora (más observaciones y comentario de quiebre si aplica) y el mapa interactivo centrado en las coordenadas registradas con zoom urbano; ante coordenadas ausentes o fuera de rango despliega `MSG-PAN-015` y prohíbe geolocalización por dispositivo. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Usuarios `EECC` solo pueden visualizar el detalle de obras asignadas a su contrata; perfiles centrales, ingeniería y auditoría poseen acceso nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-015`** | Informativo (Estado Vacío Mapa) | *"Las coordenadas geográficas no se encuentran registradas para esta obra o presentan valores no válidos para su geolocalización."* | Reemplaza el visor cartográfico cuando la obra no registra latitud/longitud o los valores exceden el rango territorial válido. |
| **`MSG-PAN-001`** | Advertencia (Obra No Encontrada) | *"No se encontró la obra solicitada o el código de Itemplan no existe en el repositorio histórico."* | Cuando el identificador consultado no existe en el repositorio histórico. |
| **`MSG-PAN-009`** | Validación (Formato Código) | *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."* | Cuando se accede con un código de Itemplan de formato inválido. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* | Ante degradación o superación del tiempo máximo de respuesta del servicio. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* | Cuando falla la autorización multitenant EECC o el usuario carece de permisos vigentes. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Control de Seguridad"]
        start_node(["🟢 Inicio: Clic en Ingresar desde HU-PAN-007"])
        check_code{"¿Código de Itemplan<br>válido y existente?"}
        err_notfound["Mostrar MSG-PAN-009 o MSG-PAN-001"]
        check_auth{"¿Usuario autorizado y obra<br>dentro de su EECC (RN-GLO-002)?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear vista"]
    end

    subgraph S2 ["2. Proyección de Ficha Técnica y Última Bitácora"]
        load_ficha["Cargar datos maestros en modo 100% solo lectura (RN-PAN-005)"]
        render_info["Desplegar panel Info. Obra y tarjeta Descripción última bitácora"]
        check_quiebre{"¿Presenta observación técnica<br>o condición de quiebre activa?"}
        show_alerts["Mostrar bloque Observación y/o Comentario de rechazo"]
    end

    subgraph S3 ["3. Georreferenciación y Contenedor de Pestañas"]
        check_coords{"¿Coordenadas Latitud y Longitud<br>válidas dentro del territorio?"}
        render_map["Renderizar visor cartográfico con marcador y zoom urbano"]
        show_empty_map["Mostrar guiones '-' y estado vacío oficial MSG-PAN-015"]
        mount_tabs["Montar contenedor Gestionar Obra con pestaña por defecto (HU-PAN-012)"]
        opt_nav{"¿Acción siguiente<br>del usuario?"}
        go_tabs["Explorar pestañas del ciclo de vida (HU-PAN-012)"]
        back_list["Clic en miga de pan Consulta Obra"]
        end_node(["🔴 Fin: Retorno a Bandeja Principal HU-PAN-007"])
    end

    start_node --> check_code
    check_code -- "No" --> err_notfound --> end_node
    check_code -- "Sí" --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> load_ficha --> render_info --> check_quiebre
    check_quiebre -- "Sí" --> show_alerts --> check_coords
    check_quiebre -- "No" --> check_coords
    check_coords -- "Sí" --> render_map --> mount_tabs
    check_coords -- "No" --> show_empty_map --> mount_tabs
    mount_tabs --> opt_nav
    opt_nav -- "Auditar Ciclo de Vida" --> go_tabs --> opt_nav
    opt_nav -- "Regresar" --> back_list --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Ficha Técnica (`ItemPlan: 25-5592500056`)

| Sección | Campo | Valor Referencial |
| :--- | :--- | :--- |
| **Panel Info. Obra** | `itemplan` | `25-5592500056` |
| **Panel Info. Obra** | `Fecha Registro` / `Fecha Último Estado` | `2025-03-26 10:53:42` / `2025-04-01 16:53:55` |
| **Panel Info. Obra** | `NOMBRE PLAN` | `Halcones III(Oled Inmobiliaria)-SURQUILLO` |
| **Panel Info. Obra** | `SUBPROYECTO` | `CABLEADO DE EDIFICIOS (CV)` |
| **Panel Info. Obra** | `ESTADO PLAN` / `CANTIDAD` | `CERTIFICADO` / `50` |
| **Panel Info. Obra** | `FASE` / `FECHA INICIO` / `FECHA PREV. EJECUCIÓN` | `2025` / `2025-03-26` / `2025-04-25` |
| **Tarjeta Bitácora** | `Descripción última bitácora` | `Terminado con Potencia` |
| **Panel Ubicación** | `Latitud` / `Longitud` / `Proveedor` | `-12.104796807737209` / `-77.02197521925275` / `PANGEA` |
| **Panel Ubicación** | `ZONAL` / `CÓDIGO CENTRAL` | `LIMA METROPOLITANA` / `CENTRAL SURQUILLO` |

### 5.2 Estados de Interfaz Esperados
1. **Estado Integral con Coordenadas Válidas:** Disposición en dos bloques superiores (Panel Info. Obra + Tarjeta Última Bitácora a la izquierda; Panel Ubicación + Visor Cartográfico centrado con marcador urbano a la derecha) y contenedor inferior **"Gestionar Obra"** con la pestaña del ciclo de vida activa por defecto.
2. **Estado Sin Coordenadas Válidas:** Ficha técnica y última bitácora completamente visibles; métricas `Latitud` y `Longitud` normalizadas con guion (`-`) y contenedor de mapa sustituido por el aviso centrado `MSG-PAN-015`.
3. **Estado con Quiebre/Rechazo Activo:** Se habilita la franja destacada **"Comentario de rechazo"** exponiendo la causal registrada del incidente técnico.
4. **Estado Sin Bitácoras Registradas:** La tarjeta **"Descripción última bitácora"** muestra el texto estandarizado `"Sin situaciones registradas"`.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Consulta de obra en cualquier estado del ciclo de vida** | Obra en estado `REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN OBRA`, `LIQUIDADO`, `TERMINADO` o `CERTIFICADO`. | Permite abrir la Ficha Técnica completa sin restringir por estado y sin alterar el estado persistido (`RN-PAN-005`). |
| **Obra con coordenadas fuera de rango o nulas** | `Latitud` y/o `Longitud` nulas, cero (`0, 0`) o fuera del territorio nacional. | Muestra `-` en `Latitud`/`Longitud`, reemplaza el mapa con `MSG-PAN-015` y mantiene operativa toda la Ficha Técnica. |
| **Obra sin situaciones en bitácora de campo** | Itemplan recién registrado sin eventos en la bitácora. | La tarjeta `"Descripción última bitácora"` muestra `"Sin situaciones registradas"`. |
| **Obra con rechazo o quiebre técnico activo** | Itemplan marcado con quiebre en validación técnica. | Expone el bloque condicional `"Comentario de rechazo"` con la causal explicativa del quiebre. |
| **Acceso directo por URL a código inexistente** | Usuario navega con código `25-9999999999` inexistente. | Presenta el mensaje oficial `MSG-PAN-001` y enlace de retorno a la bandeja principal. |
| **Acceso directo por URL de usuario EECC a obra ajena** | Usuario de `CONTRATA_A` intenta consultar obra de `CONTRATA_B`. | Deniega la vista y muestra el mensaje oficial `MSG-ERR-001` (`RN-GLO-002`). |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-011 @smoke @happy_path
Scenario: Apertura de Detalle Consulta Individual con Ficha Técnica, última bitácora y mapa georreferenciado
  Given que el usuario ha accedido a la bandeja principal de Consulta de Itemplan (HU-PAN-007)
  And la obra hija "25-5592500056" posee estado "CERTIFICADO", última bitácora "Terminado con Potencia" y coordenadas (-12.104796807737209, -77.02197521925275)
  When pulsa la acción "Ingresar" en la fila del Itemplan "25-5592500056"
  Then visualiza la pantalla "DETALLE CONSULTA" con miga de pan "Bienvenido > Consulta Obra > Detalle Consulta"
  And el panel "Info. Obra" exhibe código, fechas de registro y último estado, nombre del plan, subproyecto, estado, cantidad, fase, fecha de inicio y fecha prevista de ejecución
  And la tarjeta "Descripción última bitácora" exhibe "Terminado con Potencia"
  And el visor cartográfico posiciona el marcador en las coordenadas de la obra con zoom urbano sin invocar geolocalización del dispositivo
  And la sección "Gestionar Obra" presenta la barra de pestañas "Licencia", "En Obra", "Liquidado" y "Terminado"

@HU-PAN-011 @happy_path @quiebre_observacion
Scenario: Visualización condicional de observación técnica y comentario de rechazo en obra con quiebre
  Given que el Itemplan Hijo "25-5592500060" registra observación de validación y condición activa de quiebre con motivo "Falta sustento fotográfico de caja NAP"
  When el usuario abre su pantalla "DETALLE CONSULTA"
  Then visualiza la tarjeta "Observación" con el texto técnico registrado
  And visualiza el bloque "Comentario de rechazo" mostrando "Falta sustento fotográfico de caja NAP"

@HU-PAN-011 @happy_path @empty_coordinates
Scenario: Estado vacío MSG-PAN-015 cuando la obra no posee coordenadas válidas
  Given que el Itemplan Hijo "25-5592500088" no registra coordenadas geográficas válidas
  When el usuario abre la pantalla "DETALLE CONSULTA"
  Then los datos maestros del panel "Info. Obra" y la tarjeta de última bitácora se visualizan normalmente
  And "Latitud" y "Longitud" exponen guion "-"
  And el contenedor del mapa despliega el aviso oficial "MSG-PAN-015"

@HU-PAN-011 @negative @readonly_invariant
Scenario: Garantía de inmutabilidad sin transiciones silenciosas de estado al consultar la ficha
  Given que el Itemplan Hijo "25-5592500077" se encuentra en estado "PRE-LIQUIDADO"
  When el usuario ingresa a "DETALLE CONSULTA" y luego retorna mediante "Consulta Obra"
  Then el sistema no ejecuta ninguna escritura ni transición automática de estado
  And la obra "25-5592500077" conserva intacto su estado "PRE-LIQUIDADO"

@HU-PAN-011 @negative @security
Scenario: Bloqueo de acceso multitenant para usuario EECC sobre obra de otra contrata
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta acceder al detalle del Itemplan Hijo "25-5592500056" perteneciente a "CONTRATA_B"
  Then el sistema deniega el acceso y despliega el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Disparador "Ingresar" en Bandeja Principal de Consulta de Itemplan

![Disparador Ingresar en Bandeja Principal de Consulta de Itemplan](assets/listado_gestion_obra_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Vista general de la bandeja principal (`HU-PAN-007`). En la columna de acciones cada obra hija presenta la acción **"Ingresar"** para abrir la pantalla de Detalle Consulta Individual (`HU-PAN-011`).

### Referencia Visual 02: Pantalla As-Is de Detalle Consulta Individual con Ficha Técnica, Última Bitácora y Mapa Georreferenciado

![Vista As-Is de Detalle Consulta Individual con Ficha Técnica y Mapa](assets/detalle_consulta_individual_gestion_obra_pangeaco.png)

* **Archivo Local:** [detalle_consulta_individual_gestion_obra_pangeaco.png](assets/detalle_consulta_individual_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is de `"DETALLE CONSULTA"` para el Itemplan `25-5592500056`, mostrando a la izquierda el panel `"Info. Obra"` y la tarjeta `"Descripción ultima bitácora"` (`Terminado con Potencia`), a la derecha `"Ubicación de la Obra"` con `Latitud`, `Longitud`, `Proveedor` y el mapa interactivo con marcador sobre el predio, y en la parte inferior el contenedor `"Gestionar Obra"` hacia `HU-PAN-012`. En la versión To-Be se refuerza la modalidad 100% de solo lectura (`RN-PAN-005`), se suprime la geolocalización por dispositivo y se incorpora el estado vacío `MSG-PAN-015`.
* **Brecha / Mockup To-Be:** Pendiente adjuntar prototipo To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio).
* **Historia Complementaria / Contenida:** `HU-PAN-012` (Consulta de Pestañas de Ciclo de Vida y Bitácora de Situaciones — se aloja dentro del contenedor inferior **"Gestionar Obra"** de esta pantalla).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT, RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-002`:** `HU-PAN-008` (Log de Estados), `HU-PAN-009` (Estaciones y PO), `HU-PAN-010` (Evidencias de Campo).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 12)
  * Especificación Técnica SDD: [HU-PAN-011-tecnica.md](HU-PAN-011-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Matriz de campos de Ficha Técnica, tarjeta de última bitácora, alertas condicionales de observación/quiebre y visor cartográfico confirmados en `HU-PAN-011-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-017`, `RN-GLO-002` y mensajes `MSG-PAN-015`, `MSG-PAN-001`, `MSG-PAN-009`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas (mutaciones legacy, geolocalización de dispositivo y transición silenciosa a Terminado) delimitadas expresamente.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde verificando ficha completa, última bitácora, mapa georreferenciado con zoom urbano, estado vacío `MSG-PAN-015` y retorno por miga de pan.
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) e inmutabilidad absoluta en lectura (`RN-PAN-005`).
- [ ] Validación funcional aprobada por Product Owner e Integratel.
