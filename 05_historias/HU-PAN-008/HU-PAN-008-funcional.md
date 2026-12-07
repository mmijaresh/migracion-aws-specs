---
id: HU-PAN-008
title: "Especificación Funcional: Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)"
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
  - RN-PAN-014
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-008 -- Especificación Funcional: Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-008`
* **Título:** Trazabilidad Histórica de Estados del Itemplan Hijo (Log de Estados)
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan
* **Prioridad:** Media
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio)
* **Flujo Oficial Asociado:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-008-input.md` y el flujo oficial `FLUJO-PAN-002`, incorporando orden cronológico ascendente (`RN-PAN-014`), paginación ligera de 10 registros por página, normalización de usuario en mayúsculas, estandarización con guion (`-`) para motivos y comentarios ausentes, y estado vacío oficial `MSG-PAN-010`. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea / Control de Despliegue:** Para inspeccionar la línea de tiempo inmutable y la cronología completa de transiciones de estado experimentadas por cualquier obra hija (`Itemplan`) a nivel nacional, auditando qué usuario registró cada cambio, en qué fecha y hora exacta, y revisando los motivos o comentarios consignados.
  * **Gestor de Empresa Colaboradora (EECC):** Para auditar el historial de estados de las obras hijas asignadas a su contrata, verificando cuándo ingresaron a obra, cuándo pasaron a liquidado, terminado o certificado, y corroborar las observaciones técnicas registradas por la supervisión ante eventuales devoluciones o reprocesos.
  * **Auditor de Operaciones / Control Financiero:** Para fiscalizar la conformidad y el cumplimiento del ciclo de vida de la obra hija, validando la secuencia estricta de transiciones, la no existencia de saltos arbitrarios o no autorizados, y analizando los motivos de cancelación u observaciones críticas con fines de cumplimiento y rendición de cuentas, sin facultades de alteración operativa.
* **Quiero:** Disponer de una ventana modal interactiva e inmutable, disparada desde la columna de acciones de la bandeja principal de consulta de obras hijas (`HU-PAN-007`), que exhiba en **orden cronológico ascendente** (desde el estado inicial `REGISTRADO` hasta el estado más reciente) la relación completa de transiciones de estado experimentadas por el Itemplan Hijo seleccionado, visualizando el estado alcanzado, la fecha y hora exacta de registro, el nombre o identificador del usuario responsable en mayúsculas, el motivo de la transición (estandarizado con un guion `-` cuando no aplique causal formal) y los comentarios u observaciones detalladas (o `-` si no existen), disponiendo de paginación ligera de **10 registros por página** y un mecanismo de cierre rápido para retornar a la bandeja de origen sin perder el contexto ni los filtros de búsqueda aplicados.
* **Para:** Garantizar la total transparencia, gobernanza y trazabilidad forense del avance operativo de cada obra hija en AWS, asegurando evidencia inmutable del responsable y momento exacto de cada cambio operativo bajo una arquitectura 100% de solo lectura, previniendo manipulaciones indebidas y facilitando la resolución expedita de controversias contractuales o auditorías de certificación.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea / Control de Despliegue** | Nacional (todas las obras hijas) | Abrir modal "LOG DE ESTADOS", recorrer páginas del historial (10/pág.) y cerrar retornando a `HU-PAN-007`. | Solo lectura estricta; sin alterar estados, cancelar obras ni editar/eliminar historial. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre obras hijas asignadas a su contrata (`RN-GLO-002`) | Auditar fechas, transiciones, devoluciones y observaciones técnicas de sus obras hijas. | Acceso bloqueado sobre obras hijas de otras contratas (`MSG-ERR-001`). |
| **Auditor de Operaciones / Control Financiero** | Nacional (todas las contratas) | Fiscalizar la secuencia cronológica de estados, usuarios responsables, motivos y comentarios. | Solo lectura estricta; cero facultades de alteración operativa. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En el modelo operativo de despliegue de telecomunicaciones de PangeaCo, cada obra hija (`Itemplan`, código de 13 caracteres `YY-XXXXXXXXXX`) atraviesa un ciclo de vida compuesto por múltiples estados sucesivos (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO` o `CANCELADO`), admitiendo incluso retornos históricos entre fases durante la revisión técnica (por ejemplo, observaciones en liquidación que devuelven la obra de `LIQUIDADO` a `EN OBRA`).

La consulta del log de estados está habilitada para cualquier obra hija histórica sin importar su estado operativo actual. Desde la bandeja principal de Consulta de Itemplan (`HU-PAN-007`), el usuario presiona el botón de acción **"Ver Log"** de la fila deseada y visualiza el historial en una ventana modal desacoplada de solo lectura. Al cerrar la ventana modal, retorna a la bandeja principal manteniendo intactos la página y los filtros previamente aplicados, pudiendo continuar la auditoría hacia Estaciones y Órdenes de Pedido (`HU-PAN-009`), Evidencias de Campo (`HU-PAN-010`) o Detalle Individual con mapa interactivo (`HU-PAN-011`).

### 2.2 Matriz de Controles y Columnas del Modal "LOG DE ESTADOS"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Botón "Ver Log"** | Botón de acción (icono de lupa) | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-007`). Al pulsarlo, solicita las transiciones históricas y despliega el modal de la obra hija seleccionada. |
| **Cabecera: Título del Modal** | Texto de cabecera | Solo lectura | Muestra la denominación fija **"LOG DE ESTADOS"**. |
| **Cabecera: Subtítulo con Código de Obra** | Texto secundario de cabecera | Solo lectura | Exhibe el prefijo `"ItemPlan: "` seguido del código identificador de 13 caracteres de la Obra Hija consultada (ej. `ItemPlan: 25-5592500061` o `ItemPlan: 22-2111100462`). |
| **Cabecera: Botón "Cerrar" (X)** | Botón de acción | No | Cierra la ventana modal y devuelve el foco a la fila correspondiente de la bandeja principal (`HU-PAN-007`) sin perder filtros ni paginación. |
| **Grilla: Columna ESTADO** | Etiqueta informativa | Solo lectura | Muestra la denominación textual del estado operativo alcanzado en cada transición histórica (ej. `REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`). |
| **Grilla: Columna FECHA** | Texto de fecha y hora (`YYYY-MM-DD HH:mm:ss`) | Solo lectura | Muestra la marca temporal exacta en que se registró la transición en el sistema (ej. `2025-03-26 11:00:14`, `2025-03-27 14:30:35`, `2025-03-28 11:13:56`). |
| **Grilla: Columna USUARIO** | Texto en mayúsculas | Solo lectura | Muestra el identificador o nombre del operador, supervisor o validador que ejecutó o autorizó la transición, normalizado en mayúsculas (ej. `LPARODI`, `IPORTOCARRERO2`, `DARIOU`, `SGRANDE`, `JVASQUEZ2`). |
| **Grilla: Columna MOTIVO** | Texto descriptivo | Solo lectura | Muestra la causal formal de la transición cuando aplique (ej. motivos de cancelación administrativa o causales de devolución). Se estandariza exhibiendo un **guion (`-`)** cuando no aplique causal formal. |
| **Grilla: Columna COMENTARIO** | Texto descriptivo / Observaciones | Solo lectura | Exhibe el comentario u observación libre ingresada durante la transición (ej. `"CERTIFICADO OC"`, `"cancelado por pedido."`, `"GENERACIÓN DE VR - PEDIDO CARLOS ALVAREZ"`). Si no se registró comentario, se visualiza un **guion (`-`)**. |
| **Grilla: Ordenamiento Cronológico** | Regla de presentación | Solo lectura | **Cronológico ascendente por defecto** (desde el estado inicial `REGISTRADO` hasta el estado más reciente), preservando el orden secuencial incluso ante eventos registrados en el mismo segundo (`RN-PAN-014`). |
| **Grilla: Paginación Interna del Modal** | Controles de paginación tabular | No | Paginación ligera configurada a **10 registros por página**, con indicador de registros, selector de página y controles de avance/retroceso para obras con múltiples transiciones o reprocesos. |
| **Pie: Botón "Cerrar"** | Botón secundario | No | Cierra la ventana modal y devuelve el foco a la bandeja de consulta de origen sin alterar el contexto activo. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Formularios o controles interactivos para forzar cambios manuales de estado de la obra hija.
* Edición, modificación o eliminación de registros históricos de transiciones pasadas (el log es 100% inmutable).
* Campos o modales para agregar comentarios, notas o bitácoras extemporáneas sobre transiciones ya concluidas.
* Botón y modal de **"Cancelar Itemplan"** con carga de sustento en archivo comprimido y selección de motivo de anulación (funcionalidad transaccional legacy excluida por política de solo lectura).
* Botón y acción de **"Mandar a diseño"** con actualización directa sobre el estado del plan (funcionalidad transaccional legacy excluida).
* Contenido interno y comportamiento del modal de Estaciones y Órdenes de Pedido (`HU-PAN-009`).
* Contenido interno y descarga de archivos del modal de Evidencias de Campo (`HU-PAN-010`).
* Navegación hacia la Ficha de Detalle Individual, mapa interactivo y pestañas del ciclo de vida (`HU-PAN-011` y `HU-PAN-012`).

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | El log de estados audita exclusivamente el ciclo de vida operativo de la entidad Obra Hija (`YY-XXXXXXXXXX`) vinculada unívocamente a su Obra Madre rectora, sin mezclar eventos de obras madre ni de otros dominios. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La apertura del modal, la paginación de resultados y el cierre son operaciones 100% de solo lectura e idempotentes; queda prohibida cualquier mutación o efecto secundario. |
| **`RN-PAN-014`** | Trazabilidad Cronológica de Transición de Estados del Itemplan Hijo | Trazabilidad / Presentación | Presenta la cronología inalterable ordenada de forma ascendente (desde `REGISTRADO` hasta el estado más reciente) con estado, marca temporal exacta, usuario responsable en mayúsculas, motivo estandarizado (`-` cuando no aplique causal formal) y comentarios (`-` si ausente), con paginación ligera de 10 registros por página. |
| **`RN-GLO-001`** | Secuencia Obligatoria de Estados del Itemplan | Auditoría del Ciclo de Vida | Permite verificar el cumplimiento de la secuencia oficial del ciclo de vida y auditar devoluciones o excepciones registradas históricamente. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Los usuarios `EECC` solo pueden consultar el historial de obras hijas asignadas a su propia contrata. Los perfiles centrales de Pangea, supervisión y auditoría poseen acceso nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-010`** | Informativo (Estado Vacío) | *"El Itemplan seleccionado no registra transiciones de estado en la bitácora histórica."* | Cuando por inconsistencia histórica la obra hija no registra filas en la bitácora de estados. |
| **`MSG-PAN-009`** | Validación (Formato Código) | *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."* | Cuando se invoca la consulta con un identificador de obra hija que incumple el formato de 13 caracteres. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta supera el umbral preventivo de espera configurado. |
| **`MSG-PAN-001`** | Informativo (Contexto Bandeja) | *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."* | Referencia heredada de la bandeja principal (`HU-PAN-007`). |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."* | Al detectar sesión expirada, falta de permisos o intento de acceso de una EECC sobre una obra hija ajena. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Validación de Seguridad"]
        start_node(["🟢 Inicio: Clic en Ver Log desde HU-PAN-007"])
        check_auth{"¿Sesión activa y Obra Hija<br>autorizada (RN-GLO-002)?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear apertura"]
    end

    subgraph S2 ["2. Consulta Cronológica e Inmutable"]
        fetch_log["Consultar bitácora de estados en orden ascendente (10 registros/pág.)"]
        check_timeout{"¿Respuesta dentro<br>del tiempo límite?"}
        err_timeout["Notificar MSG-PAN-005 y permitir reintento"]
        check_rows{"¿Existen transiciones<br>registradas?"}
        show_empty["Desplegar modal con mensaje oficial MSG-PAN-010"]
    end

    subgraph S3 ["3. Visualización Forense y Retorno a Bandeja"]
        normalize_fields["Normalizar usuario en mayúsculas y motivo/comentario ausente con guion '-'"]
        render_modal["Desplegar modal LOG DE ESTADOS (5 columnas + paginación 10/pág.)"]
        opt_page{"¿Usuario navega entre<br>páginas del historial?"}
        load_next["Cargar página solicitada preservando orden cronológico ascendente"]
        close_modal["Pulsar botón Cerrar o icono X"]
        end_node(["🔴 Fin: Retorno a HU-PAN-007 conservando filtros y página"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> fetch_log --> check_timeout
    check_timeout -- "No" --> err_timeout --> end_node
    check_timeout -- "Sí" --> check_rows
    check_rows -- "No" --> show_empty --> close_modal
    check_rows -- "Sí" --> normalize_fields --> render_modal --> opt_page
    opt_page -- "Sí" --> load_next --> render_modal
    opt_page -- "No" --> close_modal --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Secuencia Esperada en la Bitácora Cronológica (Orden Ascendente)

| Orden | Estado Observable | Fecha y Hora (Ejemplo) | Usuario (Mayúsculas) | Motivo | Comentario de Ejemplo |
| :---: | :--- | :---: | :--- | :---: | :--- |
| 1 | `REGISTRADO` | `2025-03-26 11:00:14` | `LPARODI` | `-` | `-` |
| 2 | `EN OBRA` | `2025-03-26 11:00:14` | `LPARODI` | `-` | `-` |
| 3 | `LIQUIDADO` | `2025-03-27 14:30:35` | `IPORTOCARRERO2` | `-` | `-` |
| 4 | `EN OBRA` *(retorno por reproceso)* | `2025-03-28 11:13:56` | `DARIOU` | `-` | `"GENERACIÓN DE VR - PEDIDO CARLOS ALVAREZ"` |
| 5 | `TERMINADO` | `2025-04-02 09:45:12` | `SGRANDE` | `-` | `-` |
| 6 | `CERTIFICADO` *(o `CANCELADO`)* | `2025-04-05 16:20:00` | `JVASQUEZ2` | `-` *(o causal formal)* | `"CERTIFICADO OC"` *(o `"cancelado por pedido."`)* |

### 5.2 Estados de Interfaz Esperados
1. **Estado con Historial:** Modal responsivo con cabecera `"LOG DE ESTADOS"` y `"ItemPlan: YY-XXXXXXXXXX"`, tabla de 5 columnas (`ESTADO`, `FECHA`, `USUARIO`, `MOTIVO`, `COMENTARIO`) ordenada cronológicamente de forma ascendente desde `REGISTRADO`, guion (`-`) en motivos y comentarios sin valor, y paginación ligera a **10 registros por página**.
2. **Estado Vacío:** Si el Itemplan Hijo no cuenta con eventos registrados en la bitácora, el modal se despliega sin errores mostrando el mensaje informativo oficial `MSG-PAN-010` y el botón `Cerrar`.
3. **Retorno Limpio sin Recarga:** Al presionar `X` o `Cerrar`, se restituye el foco sobre la fila correspondiente en la bandeja principal (`HU-PAN-007`) preservando íntegramente los filtros y la página consultada.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Obra con reproceso histórico y más de 10 eventos** | Obra `25-5592500061` posee 13 transiciones incluyendo retorno `LIQUIDADO` $\rightarrow$ `EN OBRA` y dos eventos en el mismo segundo (`2025-03-26 11:00:14`). | Muestra 10 registros en página 1 y 3 en página 2 en orden estrictamente ascendente (`REGISTRADO` antes que `EN OBRA`), normalizando usuarios en mayúsculas y mostrando `-` en motivos/comentarios vacíos. |
| **Obra en estado `CANCELADO`** | Obra `22-2111100462` presenta transición final a `CANCELADO` con motivo formal y comentario `"cancelado por pedido."`. | El último registro cronológico muestra `CANCELADO`, su fecha y hora exacta, usuario en mayúsculas, motivo formal y comentario completo. |
| **Bitácora vacía por inconsistencia legacy** | Obra hija existe en bandeja pero no registra eventos en la bitácora de estados. | El modal se abre sin error de pantalla y exhibe el estado vacío oficial `MSG-PAN-010`. |
| **Usuario EECC consulta obra de otra contrata** | Petición manipulada o fuera de ámbito de contrata. | El sistema bloquea la apertura mostrando el mensaje oficial `MSG-ERR-001`. |
| **Timeout preventivo de consulta** | Latencia excede el umbral operativo establecido. | Se cancela la consulta y se informa al usuario mediante `MSG-PAN-005`, permitiéndole reintentar sin perder la bandeja. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-008 @smoke @happy_path
Scenario: Visualización del Log de Estados del Itemplan Hijo en orden cronológico ascendente
  Given que el usuario ha accedido a la bandeja de Consulta de Itemplan (HU-PAN-007)
  And el Itemplan Hijo "25-5592500061" registra transiciones desde "REGISTRADO" hasta "CERTIFICADO"
  When presiona el botón "Ver Log" en la fila del Itemplan "25-5592500061"
  Then el sistema abre el modal "LOG DE ESTADOS" con el subtítulo "ItemPlan: 25-5592500061"
  And presenta las columnas "ESTADO", "FECHA", "USUARIO", "MOTIVO" y "COMENTARIO" en modo estrictamente solo lectura
  And ordena las filas cronológicamente de forma ascendente desde "REGISTRADO" hasta el estado más reciente
  And normaliza los identificadores de usuario en mayúsculas y muestra un guion "-" cuando no exista motivo formal o comentario

@HU-PAN-008 @happy_path @reprocess
Scenario: Auditoría de retornos de estado y cancelaciones con comentario detallado
  Given que el Itemplan Hijo "22-2111100462" registra devoluciones operativas y una transición final a "CANCELADO" con comentario "cancelado por pedido."
  When el usuario abre el modal "LOG DE ESTADOS" de dicha obra hija
  Then visualiza cada evento de retorno y la transición final "CANCELADO" con su fecha exacta, usuario en mayúsculas, motivo y comentario íntegro

@HU-PAN-008 @happy_path @pagination
Scenario: Paginación ligera de 10 registros por página y retorno sin pérdida de filtros
  Given que el Itemplan Hijo "25-5592500061" cuenta con 13 transiciones históricas
  When el usuario abre el modal "LOG DE ESTADOS"
  Then visualiza los primeros 10 registros en la página 1 y los 3 registros restantes en la página 2 en orden ascendente
  And al pulsar "Cerrar" retorna a la bandeja principal (HU-PAN-007) manteniendo intactos sus filtros y página activa

@HU-PAN-008 @negative @empty
Scenario: Visualización de estado vacío cuando el Itemplan Hijo no registra transiciones
  Given que el Itemplan Hijo "22-2111100000" no posee eventos en la bitácora histórica
  When el usuario presiona el botón "Ver Log"
  Then el modal despliega el mensaje informativo oficial "MSG-PAN-010"

@HU-PAN-008 @negative @security
Scenario: Denegación de acceso a usuario EECC sobre bitácora de Itemplan Hijo de otra contrata
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta consultar el log de estados de un Itemplan Hijo asignado a "CONTRATA_B"
  Then el sistema bloquea la consulta y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Modal As-Is de Log de Estados del Itemplan Hijo

![Modal As-Is de Log de Estados del Itemplan Hijo](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png)

* **Archivo Local:** [modal_log_estados_itemplan_gestion_obra_pangeaco.png](assets/modal_log_estados_itemplan_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura de la interfaz legacy en producción mostrando el modal `"LOG DE ESTADOS"` con subtítulo `"ItemPlan: 25-5592500061"`, botón de cierre `X`, grilla de 5 columnas (`ESTADO`, `FECHA`, `USUARIO`, `MOTIVO`, `COMENTARIO`), secuencia histórica con retorno `LIQUIDADO` $\rightarrow$ `EN OBRA`, paginación y botón `Cerrar`. En el nuevo sistema se estandariza el orden cronológico ascendente, paginación ligera a **10 registros por página**, normalización de usuarios en mayúsculas y guion (`-`) cuando no exista motivo formal o comentario.

### Referencia Visual 02: Bandeja Principal de Consulta de Itemplan y Disparador de Log de Estados

![Bandeja Principal de Consulta de Itemplan y Disparador Ver Log](assets/listado_gestion_obra_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Muestra la bandeja principal de Consulta de Itemplan (`HU-PAN-007`) y el botón con icono de lupa (`"Ver Log"`) en la columna `ACCIÓN` de cada obra hija.
* **Brecha / Mockup To-Be:** Pendiente adjuntar mockups To-Be en Figma alineados al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT, RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-002`:** `HU-PAN-009` (Estaciones y Órdenes de Pedido PO), `HU-PAN-010` (Evidencias de Campo), `HU-PAN-011` (Ficha de Detalle Individual y Mapa Interactivo), `HU-PAN-012` (Pestañas de Ciclo de Vida y Bitácora de Situaciones).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 8)
  * Especificación Técnica SDD: [HU-PAN-008-tecnica.md](HU-PAN-008-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Orden cronológico ascendente, paginación ligera (10 registros/página), normalización de usuarios en mayúsculas y estandarización de guion (`-`) en `MOTIVO` y `COMENTARIO` confirmados en `HU-PAN-008-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-005`, `RN-PAN-014`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-010`, `MSG-PAN-009`, `MSG-PAN-005`, `MSG-ERR-001` verificados contra SSOT.
- [x] Exclusiones transaccionales legacy (cancelación de Itemplan, pase a diseño, edición de bitácora) delimitadas expresamente.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando orden ascendente, desempate de marcas temporales idénticas, guion `-` en motivos/comentarios vacíos, paginación 10/pág., estado vacío `MSG-PAN-010` y retorno sin pérdida de filtros.
- [ ] Confirmada segregación multitenant EECC y ausencia total de acciones de modificación o cambio de estado.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
