---
id: HU-PAN-014
title: "Especificación Funcional: Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación"
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-013
  - HU-PAN-010
  - HU-PAN-012
applicable_business_rules:
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-020
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-014 -- Especificación Funcional: Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-003` Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-014`
* **Título:** Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Bandeja Validación de Obras
* **Prioridad:** Media
* **Estado:** `Validado_Funcional`
* **Prerrequisitos Obligatorios:** `HU-PAN-013` (Bandeja de Consulta de Validación de Obras), `HU-PAN-010` (Evidencias de Campo), `HU-PAN-012` (Bitácora de Situaciones)
* **Flujo Oficial Asociado:** [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md) (`FLUJO-PAN-003`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-014-input.md` y el flujo oficial `FLUJO-PAN-003`, formalizando el modal de `"Detalle General"` de partidas de Mano de Obra con cantidades efectivas y no efectivas (`RN-PAN-004`, `RN-PAN-006`, `RN-PAN-020`), el modal de solo lectura `"OBSERVACIÓN"` y los estados vacíos oficiales (`MSG-PAN-021` y `MSG-PAN-022`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Validador Técnico / Gestor Pangea:** Para auditar en profundidad la composición física y económica de las obras en pre-liquidación técnica antes de su cierre definitivo, inspeccionando el desglose tabular de todas las partidas de mano de obra por orden de pedido con sus cantidades efectivas y no efectivas reconocidas, así como revisar las anotaciones u observaciones técnicas registradas en bandeja sobre el expediente.
  * **Empresa Colaboradora (EECC):** Para verificar la valorización de sus partidas ejecutadas de mano de obra asociadas a sus órdenes de pedido vigentes, constatando los volúmenes computados como efectivos y no efectivos y consultando las observaciones asentadas por la supervisión técnica con plena transparencia e inmutabilidad.
  * **Auditor Técnico / Jefatura de Obra:** Para fiscalizar las cubicaciones ejecutadas, asegurando que las partidas baremadas coincidan con los términos contractuales y que las observaciones emitidas durante la revisión permanezcan custodiadas sin riesgo de alteración o borrado.
* **Quiero:** Disponer de dos modales especializados de auditoría técnica en solo lectura accesibles desde cada fila de la Bandeja de Validación de Obras (`HU-PAN-013`):
  1. Un modal **"Detalle General"** que liste de forma estructurada y paginada la totalidad de partidas de Mano de Obra vinculadas a las órdenes de pedido vigentes de la obra, exponiendo número correlativo, código de obra, código de orden de pedido, código de partida, descripción formal, factor de baremo técnico, precio unitario contractual, volumen planificado, volumen ejecutado efectivo real reconocido, volumen ejecutado no efectivo y monto total valorizado en Soles.
  2. Un modal **"OBSERVACIÓN"** que exponga en un contenedor de solo lectura el texto íntegro del comentario técnico registrado en bandeja sobre la obra identificada en la cabecera, o el mensaje informativo correspondiente cuando no existan observaciones históricas.
  Excluyendo de manera terminante cualquier acción legacy de edición de cotizaciones, modificación de partidas/cantidades o formulario de guardado de observaciones.
* **Para:** Brindar una auditoría técnica precisa, transparente e inalterable sobre la ejecución física y económica de las obras pre-liquidadas, facilitando la conciliación de cubicaciones efectivas frente a planificadas sin riesgo de modificaciones no autorizadas ni escrituras secundarias.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Validador Técnico / Gestor Pangea** | Nacional (todas las obras pre-liquidadas) | Abrir `"Detalle General"`, buscar/paginar partidas de mano de obra, verificar cantidades efectivas/no efectivas y leer `"OBSERVACIÓN"`. | Solo lectura estricta; sin editar cotizaciones, ajustar cantidades ni guardar observaciones. |
| **Empresa Colaboradora (EECC)** | Exclusivo sobre obras asignadas a su contrata (`RN-GLO-002`) | Auditar sus partidas valorizadas, cotejar cantidades efectivas/no efectivas y consultar las observaciones registradas sobre sus obras. | Acceso denegado para obras de otras contratas (`MSG-ERR-001`). |
| **Auditor Técnico / Jefatura de Obra** | Nacional (todas las contratas) | Fiscalizar la correspondencia entre baremo, precio, cantidad y total valorizado, y revisar anotaciones históricas de validación. | Solo lectura estricta; cero facultades de modificación. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
Antes de cerrar definitivamente una obra pre-liquidada de PangeaCo, validadores, contratistas y auditores necesitan inspeccionar partida por partida los trabajos de mano de obra ejecutados, distinguiendo las cantidades efectivamente reconocidas de las unidades ejecutadas no efectivas (no computables para liquidación), y comprobar su valorización según baremo y precio contractual (`RN-PAN-004`). Asimismo, deben consultar las observaciones técnicas asentadas durante la revisión en bandeja.

En el sistema legacy, los accesos `"Ver detalle antes de validar"` y `"Observación"` incluían acciones de mutación (`ACTUALIZAR PARTIDAS`, edición de cotizaciones, caja de texto editable y botón `"Aceptar"` para guardar/sobrescribir comentarios). En el sistema target, ambos componentes se estandarizan como modales 100% de solo lectura e idempotentes (`RN-PAN-005`), garantizando la exclusión de órdenes de pedido canceladas o anuladas (`RN-PAN-006`) y el aislamiento multitenant por contrata (`RN-GLO-002`).

### 2.2 Matriz de Controles y Campos por Modal

#### A. Modal "Detalle General" (Partidas de Mano de Obra por PO)

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera de Modal: "Detalle General"** | Encabezado modal | Sí | Muestra el título `"Detalle General"` junto al control de cierre. |
| **Columna `Nro`** | Entero correlativo | Sí | Número secuencial ascendente (`1`, `2`, `3`...) de cada partida dentro de la grilla. |
| **Columna `Itemplan`** | Texto alfanumérico | Sí | Código de 13 caracteres de la obra auditada (ej. `22-2130726983`). |
| **Columna `Código PO`** | Texto alfanumérico | Sí | Código de la Orden de Pedido vigente de Mano de Obra a la que pertenece la partida (ej. `2022-211300233`). |
| **Columna `Código Partida`** | Texto alfanumérico | Sí | Código técnico estandarizado de la partida baremada (ej. `PQT-INTEGRAL-12`). |
| **Columna `Partida`** | Texto descriptivo | Sí | Descripción formal de la actividad de mano de obra (ej. `CABLEADO DE EDIFICIOS TIMBRADO`). |
| **Columna `Baremo`** | Número decimal | Sí | Factor de baremo técnico pactado con dos decimales (ej. `1.00`). |
| **Columna `Precio`** | Valor monetario decimal | Sí | Precio unitario contractual asignado a la partida con dos decimales (ej. `115.00`). |
| **Columna `Cantidad`** | Número decimal | Sí | Volumen final planificado o presupuestado de la partida con dos decimales (ej. `15.00`). |
| **Columna `Cantidad Ejec. Efectiva`** | Número decimal | Sí | Volumen ejecutado efectivo reconocido en obra; prioriza la cantidad efectiva ajustada si existe o, en su defecto, la cantidad efectiva base registrada (`RN-PAN-020`). |
| **Columna `Cantidad Ejec. No Efectiva`** | Número decimal | Sí | Volumen ejecutado reportado como no efectivo o no computable para liquidación (ej. `0.00`). |
| **Columna `Total`** | Métrica monetaria (S/.) | Sí | Importe valorizado en Soles calculado como `Baremo * Precio * Cantidad` redondeado a dos decimales (`RN-PAN-004`). |
| **Buscador y Paginador Interno** | Controles de filtrado y paginación | No | Permite filtrar por código de PO, código o descripción de partida y navegar por bloques en tablas extensas. |
| **Estado Vacío de Partidas** | Contenedor de aviso | No | Muestra `MSG-PAN-021` si la obra no registra órdenes de pedido ni partidas de mano de obra vigentes. |
| **Botón "Cerrar"** | Botón de cierre | Sí | Cierra el modal y retorna el foco a la Bandeja de Validación (`HU-PAN-013`) sin alterar filtros ni estado. |

#### B. Modal "OBSERVACIÓN" (Observación Técnica de Validación)

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera de Modal: "OBSERVACIÓN"** | Encabezado modal | Sí | Despliega `"OBSERVACIÓN"` acompañado del código de obra auditada (ej. `OBSERVACIÓN 22-2130726983`). |
| **Área de Texto: Descripción de Observación** | Contenedor de texto solo lectura | Sí | Expone el texto íntegro de la observación técnica registrada en bandeja, con desplazamiento vertical cuando el contenido exceda el área visible, sin capacidad de edición ni borrado. |
| **Estado Vacío de Observación** | Texto informativo | No | Despliega `MSG-PAN-022` cuando la obra no registra observaciones técnicas de validación en el repositorio histórico. |
| **Botón "Cerrar"** | Botón de cierre | Sí | Cierra el modal y retorna a la Bandeja de Validación (`HU-PAN-013`). |
| **Control Multitenant (EECC) e Inmutabilidad** | Validación de seguridad | Sí | Restringe la consulta a las obras asignadas a la contrata del usuario (`RN-GLO-002`) y garantiza cero mutaciones (`RN-PAN-005`). |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Botón **"Aceptar"** y acción operativa de registro, edición o sobrescritura de observaciones en el modal `"OBSERVACIÓN"`.
* Campo de texto editable para redacción de nuevas observaciones.
* Botón **"Editar Cotización"** y formulario para actualizar partidas o kits de órdenes de pedido.
* Edición interactiva de cantidades planificadas, ejecutadas efectivas o ejecutadas no efectivas.
* Casillas interactivas o controles de validación individual de partidas.
* Acciones de la bandeja principal (`HU-PAN-013`) y modales transversales de Evidencias de Campo (`HU-PAN-010`), Bitácora de Situaciones (`HU-PAN-012`) o Estaciones/PO (`HU-PAN-009`).
* Escrituras o registros secundarios silenciosos en base de datos al consultar cualquiera de los dos modales.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-004`** | Valorización Diferenciada de Orden de Pedido (`MO`) | Cálculo Técnico-Económico | En partidas de Mano de Obra (`MO`), calcula `Total = Baremo * Precio * Cantidad Final` redondeado a dos decimales. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La apertura y consulta de los modales `"Detalle General"` y `"OBSERVACIÓN"` es 100% de solo lectura e idempotente; cero efectos secundarios. |
| **`RN-PAN-006`** | Exclusión de POs Canceladas | Consistencia Financiera | El listado de partidas de mano de obra incluye únicamente órdenes de pedido vigentes, descartando órdenes canceladas o anuladas. |
| **`RN-PAN-020`** | Detalle de Partidas Efectivas/No Efectivas y Observaciones | Auditoría Técnica | Consolida partidas de `MO` con cantidades planificadas, efectivas reconocidas (ajustada o base) y no efectivas, y expone la observación técnica de bandeja en solo lectura sin controles de edición ni guardado. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Usuarios `EECC` solo consultan partidas y observaciones de obras asignadas a su contrata; perfiles centrales y auditores disponen de cobertura nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-021`** | Informativo (Estado Vacío) | *"La obra seleccionada no registra órdenes de pedido ni partidas de mano de obra en el repositorio histórico."* | Cuando la obra consultada en `"Detalle General"` no cuenta con órdenes vigentes ni partidas de mano de obra. |
| **`MSG-PAN-022`** | Informativo (Estado Vacío) | *"La obra seleccionada no registra observaciones técnicas de validación en el repositorio histórico."* | Cuando la obra consultada en `"OBSERVACIÓN"` no presenta comentarios registrados en bandeja. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Ante demora que exceda el tiempo máximo de respuesta del servidor. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"No cuenta con los permisos necesarios para consultar el detalle de esta obra."* | Ante incumplimiento de segregación multitenant por contrata o falta de permisos vigentes. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso desde Bandeja Validación (HU-PAN-013)"]
        start_node(["🟢 Inicio: Fila seleccionada en Bandeja Validación"])
        choice_modal{"¿Qué modal de auditoría<br>selecciona el usuario?"}
    end

    subgraph S2 ["2. Consulta Especializada Read-Only (RN-PAN-005 / RN-PAN-020)"]
        btn_det["Pulsar acción: Ver Detalle de Partidas"]
        check_part{"¿Existen partidas MO<br>en POs vigentes (RN-PAN-006)?"}
        empty_part["Desplegar estado vacío oficial MSG-PAN-021"]
        show_part["Mostrar tabla Detalle General (11 cols, RN-PAN-004) con buscador y paginador"]

        btn_obs["Pulsar acción: Ver Observación"]
        check_obs{"¿Registra observación<br>histórica en bandeja?"}
        empty_obs["Desplegar aviso informativo oficial MSG-PAN-022"]
        show_obs["Mostrar comentario técnico íntegro en modo solo lectura"]

        close_modal["Pulsar botón Cerrar y retornar a Bandeja Validación"]
        end_node(["🔴 Fin: Auditoría de Detalle / Observación Completada"])
    end

    start_node --> choice_modal
    choice_modal -- "Detalle Partidas" --> btn_det --> check_part
    check_part -- "No" --> empty_part --> close_modal
    check_part -- "Sí" --> show_part --> close_modal

    choice_modal -- "Observación" --> btn_obs --> check_obs
    check_obs -- "No" --> empty_obs --> close_modal
    check_obs -- "Sí" --> show_obs --> close_modal

    close_modal --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Modal "Detalle General" (`Itemplan: 22-2130726983`)

| Nro | Itemplan | Código PO | Código Partida | Partida | Baremo | Precio | Cantidad | Cantidad Ejec. Efectiva | Cantidad Ejec. No Efectiva | Total |
| :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | `22-2130726983` | `2022-211300233` | `PQT-INTEGRAL-12` | `CABLEADO DE EDIFICIOS TIMBRADO` | `1.00` | `115.00` | `15.00` | `15.00` | `0.00` | `S/. 1,725.00` |
| `2` | `22-2130726983` | `2022-211300233` | `PQT-INTEGRAL-18` | `INSTALACIÓN DE CAJA TERMINACIÓN ÓPTICA` | `1.50` | `161.92` | `5.00` | `4.00` | `1.00` | `S/. 1,214.43` |

### 5.2 Ejemplo Referencial de Modal "OBSERVACIÓN 22-2130726983"
* **Cabecera:** `OBSERVACIÓN 22-2130726983`
* **Contenido (Solo Lectura):** *"Se verifican pruebas reflectométricas conformes para 15 departamentos; pendiente revisión documental del plano As-Built en Nivel 2."*
* **Acción Disponible:** Botón `Cerrar` (sin campo editable ni botón `Aceptar`).

### 5.3 Estados de Interfaz Esperados
1. **Resolución de Cantidad Efectiva:** Cuando una partida posee un ajuste histórico de cantidad efectiva, la columna `Cantidad Ejec. Efectiva` expone el valor ajustado; en caso contrario, expone el valor base registrado (`RN-PAN-020`).
2. **Estados Vacíos Controlados:** Ante ausencia de partidas vigentes o de observaciones, se presenta respectivamente `MSG-PAN-021` o `MSG-PAN-022` manteniendo el modal limpio y libre de formularios de captura.
3. **Retorno Sin Pérdida de Contexto:** Al cerrar cualquiera de los dos modales, la bandeja padre (`HU-PAN-013`) conserva su página actual y criterios de búsqueda.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Obra con POs vigentes y POs anuladas** | Itemplan con 1 PO vigente (2 partidas) y 1 PO cancelada (3 partidas). | `"Detalle General"` exhibe exclusivamente las 2 partidas de la PO vigente (`RN-PAN-006`). |
| **Partida con cantidad efectiva ajustada vs. base** | Partida 1 tiene cantidad efectiva ajustada (`14.00`); Partida 2 solo tiene cantidad base (`10.00`). | Expone `14.00` en Partida 1 y `10.00` en Partida 2 (`RN-PAN-020`). |
| **Obra sin partidas de mano de obra** | Obra pre-liquidada sin POs de `MO` o con todas sus POs anuladas. | Despliega estado vacío oficial `MSG-PAN-021` sin errores de renderizado. |
| **Observación técnica extensa** | Texto de observación superior a 1,000 caracteres. | Expone el texto completo en contenedor de solo lectura con desplazamiento vertical habilitado. |
| **Obra sin observaciones registradas** | Obra cuyo campo de observación está vacío o nulo. | Despliega el estado vacío informativo oficial `MSG-PAN-022`. |
| **Usuario EECC intenta consultar otra contrata** | Usuario de `HF TELECOM` solicita detalle u observación de obra asignada a `COMFICA`. | Deniega la operación presentando `MSG-ERR-001` (`RN-GLO-002`). |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-014 @smoke @happy_path
Scenario: Auditoría del modal Detalle General de Partidas Efectivas y No Efectivas
  Given que el usuario visualiza la obra "22-2130726983" en la Bandeja de Validación (HU-PAN-013)
  When pulsa el botón "Ver Detalle de Partidas"
  Then visualiza el modal "Detalle General" con las columnas "Nro", "Itemplan", "Código PO", "Código Partida", "Partida", "Baremo", "Precio", "Cantidad", "Cantidad Ejec. Efectiva", "Cantidad Ejec. No Efectiva" y "Total"
  And comprueba que el "Total" de cada fila equivale a "Baremo * Precio * Cantidad" redondeado a dos decimales (RN-PAN-004)
  And confirma que solo se incluyen partidas de órdenes de pedido vigentes (RN-PAN-006)
  And confirma que no existen botones de "Editar Cotización" ni edición de cantidades (RN-PAN-005)

@HU-PAN-014 @happy_path @filtrado_modal
Scenario: Búsqueda y paginación interna dentro del modal Detalle General
  Given que el modal "Detalle General" de la obra "22-2130726983" contiene múltiples partidas de mano de obra
  When el usuario ingresa un código de partida o PO en el buscador interno del modal
  Then la tabla filtra las partidas coincidentes y actualiza la paginación sin recargar la bandeja principal

@HU-PAN-014 @happy_path @observacion
Scenario: Lectura de observación técnica en modo estrictamente de solo lectura
  Given que la obra "22-2130726983" cuenta con una observación de validación registrada en bandeja
  When el usuario pulsa "Ver Observación"
  Then se despliega el modal "OBSERVACIÓN 22-2130726983" con el texto íntegro en un contenedor de solo lectura
  And confirma la ausencia de edición y del botón "Aceptar", contando únicamente con "Cerrar"

@HU-PAN-014 @negative @empty
Scenario: Estados vacíos oficiales MSG-PAN-021 y MSG-PAN-022 cuando no existen datos
  Given que la obra "22-3211100075" no cuenta con partidas vigentes de mano de obra ni observaciones registradas
  When el usuario abre el modal "Detalle General"
  Then visualiza el mensaje oficial "MSG-PAN-021"
  When abre el modal "OBSERVACIÓN"
  Then visualiza el mensaje oficial "MSG-PAN-022"

@HU-PAN-014 @negative @security
Scenario: Bloqueo multitenant para usuario EECC sobre modales de otra contrata
  Given que el usuario pertenece a la Empresa Colaboradora "HF TELECOM"
  When intenta consultar el detalle de partidas o la observación de una obra asignada a "COMFICA"
  Then el sistema deniega la consulta mostrando el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Bandeja de Validación y Disparadores de Modales de Auditoría As-Is

![Bandeja de Validación y Disparadores de Modales As-Is](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)

* **Archivo Local:** [listado_bandeja_validacion_gestion_obra_pangeaco.png](assets/listado_bandeja_validacion_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is de la Bandeja de Validación de Obras donde la columna `Acción` aloja los botones disparadores de los dos modales especificados en esta historia: el acceso `"Ver detalle antes de validar"` (que despliega `"Detalle General"` de partidas efectivas y no efectivas por PO) y el acceso `"Observación"` (que despliega el modal `"OBSERVACIÓN"` con el comentario técnico registrado). En la versión To-Be ambos modales operan estrictamente en modo solo lectura, suprimiendo el botón `"Aceptar"` y cualquier opción de edición de cotizaciones.
* **Brecha / Mockup To-Be:** Pendiente adjuntar prototipos To-Be en Figma de los modales `"Detalle General"` y `"OBSERVACIÓN"`.

---

## 9. Dependencias y Trazabilidad

* **Historia Anfitriona / Prerrequisito Directo:** `HU-PAN-013` (Bandeja de Consulta de Validación de Obras, Estado por Niveles y Alertas de Quiebre).
* **Prerrequisitos Relacionados en la Consola:** `HU-PAN-010` (Evidencias de Campo) y `HU-PAN-012` (Bitácora de Situaciones).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT, RBAC y segregación multitenant `RN-GLO-002`).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_validacion_obras.md](../../02_contexto/flujos/pangeaco/consulta_validacion_obras.md) (`FLUJO-PAN-003`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 15)
  * Especificación Técnica SDD: [HU-PAN-014-tecnica.md](HU-PAN-014-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Estructura de las 11 columnas del modal `"Detalle General"`, comportamiento del modal `"OBSERVACIÓN"` y reglas de prioridad de cantidad efectiva confirmadas en `HU-PAN-014-input.md`.
- [x] Reglas `RN-PAN-004`, `RN-PAN-005`, `RN-PAN-006`, `RN-PAN-020`, `RN-GLO-002` y mensajes `MSG-PAN-021`, `MSG-PAN-022`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas legacy (botón `"Aceptar"`, texto editable, `"Editar Cotización"`, edición de kits/cantidades) delimitadas expresamente.
- [x] Evidencia visual As-Is copiada localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde verificando valorización `RN-PAN-004`, exclusión de POs anuladas (`RN-PAN-006`), resolución de cantidad efectiva/no efectiva (`RN-PAN-020`), estados vacíos (`MSG-PAN-021`, `MSG-PAN-022`) y solo lectura estricta (`RN-PAN-005`).
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) en ambos modales.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
