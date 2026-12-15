---
id: HU-PAN-009
title: "Especificación Funcional: Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)"
epic: HL-PAN-002 Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-007
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-015
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-009 -- Especificación Funcional: Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-002` Consulta, Detalle Técnico, Georreferenciación y Auditoría Histórica de Obras Hijas (Itemplan)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-009`
* **Título:** Consulta de Estaciones (FO) y Detalle de Órdenes de Pedido (PO MAT/MO y Log PO)
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión de Obra / Consulta de Itemplan
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisito Obligatorio:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio)
* **Flujo Oficial Asociado:** [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio de la especificación funcional a partir del borrador auditado `HU-PAN-009-input.md` y el flujo oficial `FLUJO-PAN-002`, incorporando paneles paralelos `MAT` y `MO` (`RN-PAN-015`), valorización diferenciada por tipo de recurso (`RN-PAN-004`), pestañas de solo lectura `LOG PO` y `DETALLE`, y estados vacíos oficiales `MSG-PAN-011`, `MSG-PAN-012` y `MSG-PAN-013`. |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor de Obras Pangea / Control de Costos:** Para consultar las estaciones técnicas configuradas en el Itemplan Hijo (por defecto Fibra Óptica `FO`), visualizando en paralelo las Órdenes de Pedido asociadas discriminadas entre Materiales (`MAT`) y Mano de Obra (`MO`), y revisando el desglose valorizado de partidas baremadas e insumos físicos.
  * **Gestor de Empresa Colaboradora (EECC):** Para revisar el estado operativo, el historial de transiciones y el desglose económico de las órdenes de pedido vinculadas a las obras asignadas a su contrata.
  * **Auditor Técnico / Supervisor de Obra:** Para fiscalizar la consistencia aritmética entre las partidas baremadas o materiales registrados en cada orden de pedido frente al monto total valorizado, verificando la bitácora inmutable de cambios de estado.
* **Quiero:** Disponer de una interfaz modal interactiva (**"ESTACIONES"**) que, al ser invocada desde la fila de un Itemplan Hijo en la bandeja principal (`HU-PAN-007`) mediante la acción **"Ver Estaciones"**, permita visualizar las estaciones técnicas de la obra y presente dos paneles paralelos: uno para Órdenes de Pedido de **Materiales (`MAT`)** y otro para Órdenes de Pedido de **Mano de Obra (`MO`)**; presentando dentro de cada panel tarjetas colapsables con código de orden, estado operativo, Empresa Colaboradora responsable y monto total en Soles (`S/.`); y que mediante la acción **"Ver Detalle"** despliegue un modal secundario (**"DETALLE PO"**) con dos pestañas de solo lectura: **`LOG PO`** (cronología inmutable de estados con Estado, Fecha y Usuario) y **`DETALLE`** (tabla de partidas baremadas para `MO` o tabla de materiales con unidad de medida para `MAT`, con subtotales y total general en Soles), garantizando un entorno 100% de solo lectura sin acciones de edición, cancelación, alta manual ni recálculo.
* **Para:** Garantizar la transparencia técnico-económica y la auditoría ágil del presupuesto operativo asignado a cada obra hija, permitiendo diferenciar costos por naturaleza de recurso y verificar la trazabilidad histórica de cada orden de pedido sin riesgo de alteraciones accidentales sobre los datos contractuales.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor de Obras Pangea / Control de Costos** | Nacional (todas las obras hijas y POs) | Abrir modal "ESTACIONES", alternar estación, expandir/colapsar tarjetas PO, consultar modal "DETALLE PO" (`LOG PO` y `DETALLE`). | Solo lectura estricta; sin edición, cancelación ni alta manual de POs o partidas. |
| **Gestor de Empresa Colaboradora (EECC)** | Exclusivo sobre obras hijas y POs asignadas a su contrata (`RN-GLO-002`) | Revisar estado, historial `LOG PO` y desglose valorizado `DETALLE` de las POs de su contrata. | Acceso bloqueado sobre obras u órdenes de pedido de otras contratas (`MSG-ERR-001`). |
| **Auditor Técnico / Supervisor de Obra** | Nacional (todas las contratas) | Fiscalizar consistencia entre partidas/materiales, cantidades iniciales/finales, totales valorizados y cronología de estados. | Solo lectura estricta; cero facultades de modificación operativa. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
Dentro del modelo de despliegue de telecomunicaciones de PangeaCo, cada obra hija (`Itemplan`, código de 13 caracteres `YY-XXXXXXXXXX`) agrupa sus intervenciones en estaciones técnicas especializadas, siendo **Fibra Óptica (`FO`)** la estación principal. Bajo cada estación se emiten y controlan **Órdenes de Pedido (`PO`)**, que representan la unidad presupuestaria y operativa del trabajo en campo.

Las órdenes de pedido se segregan estrictamente en dos naturalezas:
1. **Materiales (`MAT`):** Insumos y componentes físicos (cables drop, splitters, conectores) medidos por unidad de medida (`UDM`) y valorizados mediante `Precio * Cantidad Final`.
2. **Mano de Obra (`MO`):** Actividades de instalación y tendido (ej. `PANG-CABLEADO-1: Cableado Edificios Timbrado`) valorizadas mediante partidas baremadas con la fórmula `Baremo * Precio * Cantidad Final`.

La consulta está habilitada para obras hijas en cualquier estado de su ciclo de vida (`REGISTRADO`, `DISEÑO`, `EN LICENCIA`, `EN APROBACIÓN`, `EN OBRA`, `LIQUIDADO`, `TERMINADO`, `CERTIFICADO`, `CANCELADO`). Al concluir la revisión y cerrar los modales, el usuario retorna a la bandeja principal (`HU-PAN-007`) preservando sus filtros y paginación, pudiendo continuar hacia el detalle integral y mapa (`HU-PAN-011`) o hacia evidencias de campo (`HU-PAN-010`).

### 2.2 Matriz de Controles y Campos — Modal Principal "ESTACIONES"

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Bandeja: Acción "Ver Estaciones"** | Botón de acción por fila | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-007`). Al pulsarlo, abre el modal `"ESTACIONES"` de la obra hija seleccionada. |
| **Cabecera: Título y Subtítulo** | Encabezado informativo | Solo lectura | Muestra el título fijo **"ESTACIONES"** y debajo el código de la obra hija en formato `"ItemPlan: {codigo_obra}"` (ej. `ItemPlan: 25-5592500061`). |
| **Selector de Estación Técnica** | Selector / Pestaña de estación | Sí | Permite alternar entre las estaciones técnicas vinculadas a la obra. Presenta seleccionada por defecto la estación principal (ej. Fibra Óptica `FO`). |
| **Panel Materiales (`MAT`)** | Contenedor de tarjetas | Sí | Panel izquierdo que agrupa todas las Órdenes de Pedido de naturaleza Materiales vinculadas a la estación seleccionada (`RN-PAN-015`). |
| **Panel Mano de Obra (`MO`)** | Contenedor de tarjetas | Sí | Panel derecho que agrupa todas las Órdenes de Pedido de naturaleza Mano de Obra vinculadas a la estación seleccionada (`RN-PAN-015`). |
| **Tarjeta PO: Cabecera Colapsable** | Encabezado interactivo | Sí | Muestra el código de la orden y su estado operativo (ej. `2025-551300061 - CERTIFICADO`) con un control para expandir o colapsar el cuerpo de la tarjeta. |
| **Tarjeta PO: Empresa Colaboradora** | Campo informativo | Sí | Muestra el rótulo `"EECC :"` y la razón social de la contrata responsable de la orden (ej. `PANGEA`). |
| **Tarjeta PO: Estado Operativo** | Campo informativo | Sí | Muestra el rótulo `"ESTADO :"` y el estado actual de la orden (`REGISTRADO`, `APROBADO`, `LIQUIDADO`, `VALIDADO`, `CERTIFICADO`, `CANCELADO`). |
| **Tarjeta PO: Monto Total** | Valor numérico monetario | Sí | Muestra el rótulo `"MONTO :"` y el importe total valorizado con separador de miles y dos decimales (ej. `3,611.10`). |
| **Tarjeta PO: Acción "Ver Detalle"** | Botón de acción | Sí | Ubicado en el cuerpo de cada tarjeta PO. Al pulsarlo, abre el modal secundario `"DETALLE PO"` para la orden seleccionada. |
| **Contenedor Estado Vacío** | Aviso informativo | No | Cuando la estación no registra órdenes de pedido en ninguno de sus paneles (o en un panel específico), despliega el mensaje oficial `MSG-PAN-011`. |
| **Botón Cerrar ("X")** | Botón de cierre | Sí | Cierra el modal de estaciones retornando a la bandeja principal (`HU-PAN-007`) sin perder los filtros ni la página activa. |

### 2.3 Matriz de Controles y Campos — Modal Secundario "DETALLE PO"

| Sección / Columna en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera: Título y Subtítulo** | Encabezado informativo | Solo lectura | Muestra el título fijo **"DETALLE PO"** y el subtítulo `"PO: {codigo_po}"` (ej. `PO: 2025-551300061`). |
| **Pestaña "LOG PO"** | Selector de pestaña | Sí | Despliega la tabla cronológica e inmutable de transiciones de estado de la orden de pedido. |
| **Pestaña "DETALLE"** | Selector de pestaña | Sí | Despliega la tabla de desglose valorizado adaptada automáticamente a `MO` o `MAT` (`RN-PAN-004`). |
| **Log PO: `ESTADO`** | Texto / Etiqueta | Sí | Estado alcanzado por la orden en cada transición histórica (ej. `REGISTRADO`, `VALIDADO`, `CERTIFICADO`). |
| **Log PO: `FECHA`** | Fecha y hora | Sí | Marca temporal exacta del cambio de estado (`YYYY-MM-DD HH:mm:ss`) ordenada de forma cronológica ascendente (`RN-GLO-001`). |
| **Log PO: `USUARIO`** | Texto alfanumérico | Sí | Nombre completo o identificador del usuario que registró la transición (ej. `LUCAS PARODI`, `SOLANGE GRANDE SANDOVAL`, `JORGE VASQUEZ`). |
| **Detalle `MO`: `CÓDIGO`** | Texto alfanumérico | Sí (en `MO`) | Código de la partida baremada de mano de obra (ej. `PANG-CABLEADO-1`). |
| **Detalle `MO`: `PARTIDA`** | Texto descriptivo | Sí (en `MO`) | Denominación de la actividad de instalación o tendido (ej. `Cableado Edificios Timbrado`). |
| **Detalle `MO`: `BAREMO`** | Numérico decimal (2 dec.) | Sí (en `MO`) | Factor de esfuerzo técnico de la partida (ej. `1.00`). |
| **Detalle `MO`: `PRECIO`** | Numérico monetario (2 dec.) | Sí (en `MO`) | Preciario unitario contractual en Soles (ej. `240.74`). |
| **Detalle `MO`: `CANTIDAD INICIAL`** | Numérico decimal (2 dec.) | Sí (en `MO`) | Cantidad proyectada al emitirse la orden (ej. `15.00`). |
| **Detalle `MO`: `CANTIDAD FINAL`** | Numérico decimal (2 dec.) | Sí (en `MO`) | Cantidad efectivamente ejecutada y reconocida (ej. `15.00`). |
| **Detalle `MO`: `TOTAL`** | Numérico monetario (2 dec.) | Sí (en `MO`) | Subtotal calculado mediante `Baremo * Precio * Cantidad Final` (`RN-PAN-004`), ej. `3,611.10`. |
| **Detalle `MAT`: `MATERIAL`** | Texto alfanumérico | Sí (en `MAT`) | Código de catálogo del insumo o material (ej. `00010715`). |
| **Detalle `MAT`: `DESCRIPCIÓN`** | Texto descriptivo | Sí (en `MAT`) | Nombre descriptivo del componente físico (ej. `Cable Drop Fibra Optica 1 Hilo`). |
| **Detalle `MAT`: `UDM`** | Texto alfanumérico corto | Sí (en `MAT`) | Unidad de medida del material (ej. `MTR`, `UND`, `PZA`). |
| **Detalle `MAT`: `PRECIO`** | Numérico monetario (2 dec.) | Sí (en `MAT`) | Costo unitario contractual del material en Soles (ej. `2.77`). |
| **Detalle `MAT`: `CANTIDAD INICIAL`** | Numérico decimal (2 dec.) | Sí (en `MAT`) | Cantidad solicitada inicialmente en la orden (ej. `40.00`). |
| **Detalle `MAT`: `CANTIDAD FINAL`** | Numérico decimal (2 dec.) | Sí (en `MAT`) | Cantidad efectivamente consumida y validada (ej. `30.00`). |
| **Detalle `MAT`: `TOTAL`** | Numérico monetario (2 dec.) | Sí (en `MAT`) | Subtotal calculado mediante `Precio * Cantidad Final` (`RN-PAN-004`), ej. `83.10`. |
| **Pie Detalle: `TOTAL: S/.`** | Texto numérico destacado | Sí | Sumatoria consolidada de todos los subtotales del desglose en Soles formateada con dos decimales (ej. `TOTAL: S/. 3,611.10`). |
| **Botón "Cerrar" y Control ("X")** | Botones de cierre | Sí | Cierran el modal secundario `"DETALLE PO"` y retornan el foco al modal `"ESTACIONES"`. |

### 2.4 Alcance Excluido (Fuera de Alcance)
* Acciones mutativas de PO del sistema legacy: botones **"Editar PO"**, **"Cancelar PO"**, enlaces para registrar PO manual y controles para agregar, editar o eliminar partidas o materiales.
* Transiciones automáticas de estado o escrituras colaterales al consultar estaciones o abrir el detalle de una PO (`RN-PAN-005`).
* Gestión y aprobación de solicitudes de exceso presupuestal o asignación de vales de reserva de materiales.
* Mantenimiento administrativo de catálogos de baremos, precios contractuales o materiales.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Certificación / Alcance | Las órdenes de pedido aportan el sustento valorizado a nivel de Obra Hija; la consolidación contractual y emisión de órdenes de compra permanecen en la Obra Madre. |
| **`RN-PAN-004`** | Valorización Diferenciada de PO por Área (`MAT` vs. `MO`) | Cálculo / Presentación | En `MO` el subtotal se calcula como `Baremo * Precio * Cantidad Final` y expone `Código`, `Partida`, `Baremo`, `Precio`, `Cantidad Inicial`, `Cantidad Final`, `Total`. En `MAT` el subtotal se calcula como `Precio * Cantidad Final` y expone `Material`, `Descripción`, `UDM`, `Precio`, `Cantidad Inicial`, `Cantidad Final`, `Total`. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | La consulta de estaciones y del detalle de PO es 100% idempotente y de solo lectura; prohibida toda mutación o recálculo persistente. |
| **`RN-PAN-015`** | Trazabilidad y Consulta de Órdenes de Pedido en Estaciones | Auditoría / Visualización | Clasifica las órdenes de la estación en paneles paralelos `MAT` y `MO` con tarjetas colapsables y acceso al modal `DETALLE PO` (`LOG PO` y `DETALLE`). |
| **`RN-GLO-001`** | Estandarización Tabular y Secuencia de Estados | Presentación / Ciclo de Vida | Ordenamiento cronológico ascendente en `LOG PO` y formato numérico estandarizado a 2 decimales en tablas de desglose. |
| **`RN-GLO-002`** | Segregación Multitenant por EECC / RBAC | Seguridad / Bloqueante | Usuarios `EECC` visualizan únicamente estaciones y POs asociadas a su razón social; perfiles centrales y auditoría acceden a la vista nacional. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-011`** | Informativo (Estado Vacío) | *"La estación seleccionada no cuenta con órdenes de pedido (PO) registradas en el repositorio histórico."* | Cuando la estación técnica no registra órdenes de pedido asociadas. |
| **`MSG-PAN-012`** | Informativo (Estado Vacío) | *"La orden de pedido seleccionada no registra transiciones de estado en su bitácora histórica (Log PO)."* | Cuando la pestaña `LOG PO` no registra eventos de cambio de estado. |
| **`MSG-PAN-013`** | Informativo (Estado Vacío) | *"La orden de pedido seleccionada no registra desglose de partidas ni materiales asociados."* | Cuando la pestaña `DETALLE` no presenta ítems registrados. |
| **`MSG-PAN-009`** | Validación (Formato) | *"El código de Itemplan ingresado no cumple con el formato requerido de 13 caracteres (ej. 24-0000000001)."* | Cuando se invoca la consulta con un identificador de obra hija con formato inválido. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta supera el umbral preventivo de tiempo de respuesta. |
| **`MSG-PAN-001`** | Informativo (Bandeja) | *"No se encontraron obras con los criterios de búsqueda seleccionados. Por favor ajuste los filtros e intente nuevamente."* | Referencia heredada de la bandeja principal (`HU-PAN-007`). |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."* | Cuando la sesión caduca o un usuario EECC intenta consultar una obra o PO de otra contrata. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Invocación y Modal de Estaciones"]
        start_node(["🟢 Inicio: Clic en Ver Estaciones desde HU-PAN-007"])
        check_auth{"¿Sesión activa y Obra Hija<br>autorizada (RN-GLO-002)?"}
        err_auth["Mostrar mensaje MSG-ERR-001 y bloquear apertura"]
        load_est["Consultar estaciones técnicas y clasificar POs en MAT y MO"]
        check_pos{"¿Existen POs en<br>la estación seleccionada?"}
        show_empty_est["Mostrar estado vacío oficial MSG-PAN-011"]
        render_est["Desplegar modal ESTACIONES con paneles paralelos MAT y MO"]
    end

    subgraph S2 ["2. Modal Secundario DETALLE PO (Solo Lectura)"]
        click_detail["Usuario pulsa Ver Detalle en una tarjeta PO"]
        load_po["Consultar detalle valorizado y bitácora histórica de la PO"]
        choose_tab{"¿Qué pestaña consulta<br>el usuario?"}
        check_log{"¿Existen transiciones<br>en LOG PO?"}
        empty_log["Mostrar aviso oficial MSG-PAN-012"]
        show_log["Renderizar tabla LOG PO (ESTADO, FECHA ASC, USUARIO)"]
        check_items{"¿Existen partidas o<br>materiales en DETALLE?"}
        empty_items["Mostrar aviso oficial MSG-PAN-013"]
        branch_area{"¿Naturaleza de la PO<br>(RN-PAN-004)?"}
        show_mo["Mostrar tabla MO (Baremo * Precio * Cantidad Final) y TOTAL S/."]
        show_mat["Mostrar tabla MAT (Precio * Cantidad Final + UDM) y TOTAL S/."]
    end

    subgraph S3 ["3. Cierre y Retorno al Contexto"]
        close_po["Cerrar modal DETALLE PO retornando a ESTACIONES"]
        close_est["Cerrar modal ESTACIONES retornando a HU-PAN-007"]
        end_node(["🔴 Fin: Consulta de Estaciones y PO Completada"])
    end

    start_node --> check_auth
    check_auth -- "No" --> err_auth --> end_node
    check_auth -- "Sí" --> load_est --> check_pos
    check_pos -- "No" --> show_empty_est --> close_est
    check_pos -- "Sí" --> render_est --> click_detail --> load_po --> choose_tab

    choose_tab -- "LOG PO" --> check_log
    check_log -- "No" --> empty_log --> close_po
    check_log -- "Sí" --> show_log --> close_po

    choose_tab -- "DETALLE" --> check_items
    check_items -- "No" --> empty_items --> close_po
    check_items -- "Sí" --> branch_area
    branch_area -- "MO" --> show_mo --> close_po
    branch_area -- "MAT" --> show_mat --> close_po

    close_po --> close_est --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Desglose `MO` (`PO: 2025-551300061`)

| Código | Partida | Baremo | Precio | Cantidad Inicial | Cantidad Final | Total |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `PANG-CABLEADO-1` | Cableado Edificios Timbrado | `1.00` | `240.74` | `15.00` | `15.00` | `3,611.10` |

* **Pie de Tabla:** `TOTAL: S/. 3,611.10` (`1.00 * 240.74 * 15.00 = 3,611.10`).

### 5.2 Ejemplo Referencial de Desglose `MAT`

| Material | Descripción | UDM | Precio | Cantidad Inicial | Cantidad Final | Total |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `00010715` | Cable Drop Fibra Optica 1 Hilo | `MTR` | `2.77` | `40.00` | `30.00` | `83.10` |

* **Pie de Tabla:** `TOTAL: S/. 83.10` (`2.77 * 30.00 = 83.10`).

### 5.3 Ejemplo Referencial de Cronología `LOG PO` (`PO: 2025-551300061`)

| ESTADO | FECHA | USUARIO |
| :--- | :---: | :--- |
| `REGISTRADO` | `2025-03-26 16:00:14` | `LUCAS PARODI` |
| `VALIDADO` | `2025-03-28 21:29:27` | `SOLANGE GRANDE SANDOVAL` |
| `CERTIFICADO` | `2025-04-01 21:53:55` | `JORGE VASQUEZ` |

### 5.4 Estados de Interfaz Esperados
1. **Paneles Paralelos Activos:** Estación `FO` seleccionada por defecto con columna izquierda `MAT` y columna derecha `MO`, tarjetas colapsables de solo lectura y botón `"Ver Detalle"`.
2. **Estación sin Órdenes:** Cuando una estación carece de POs en ambos paneles, despliega el aviso oficial `MSG-PAN-011`. Si solo uno de los paneles (`MAT` o `MO`) está vacío (como en el caso de obras con únicamente PO de `MO`), ese panel muestra estado vacío sin bloquear la visualización del panel hermano.
3. **Pestañas Sin Registros en `DETALLE PO`:** Si `LOG PO` carece de transiciones muestra `MSG-PAN-012`; si `DETALLE` carece de partidas o materiales muestra `MSG-PAN-013`.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Obra con PO únicamente de `MO` (panel `MAT` vacío)** | Obra `25-5592500061` registra `PO: 2025-551300061` en `MO` y ninguna PO en `MAT`. | El panel `MO` muestra la tarjeta colapsable con `EECC: PANGEA`, `ESTADO: CERTIFICADO` y `MONTO: 3,611.10`; el panel `MAT` indica ausencia de órdenes sin generar errores. |
| **Diferencia entre Cantidad Inicial y Cantidad Final** | Una PO de `MAT` solicita `40.00` unidades iniciales y liquida `30.00` finales a S/. `2.77`. | Ambas columnas se exhiben para auditoría; el subtotal `Total` y el `TOTAL: S/.` se calculan estrictamente con la **Cantidad Final** (`2.77 * 30.00 = 83.10`). |
| **Estación sin ninguna PO generada** | Obra hija en etapa de diseño preliminar sin órdenes de pedido. | El modal `"ESTACIONES"` se despliega limpiamente mostrando el mensaje oficial `MSG-PAN-011`. |
| **PO sin historial `LOG PO` o sin desglose de ítems** | Inconsistencia histórica en datos migrados de una PO antigua. | La pestaña `LOG PO` muestra `MSG-PAN-012` y la pestaña `DETALLE` muestra `MSG-PAN-013` sin romper el visor. |
| **Aislamiento Multitenant por Contrata (`RN-GLO-002`)** | Usuario `EECC` consulta una obra o intenta abrir una PO asignada a otra empresa colaboradora. | El sistema bloquea el acceso y despliega `MSG-ERR-001`. |
| **Timeout preventivo de consulta** | Demora superior al límite operativo configurado. | Se notifica `MSG-PAN-005` permitiendo cerrar o reintentar sin perder la bandeja principal. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-009 @smoke @happy_path
Scenario: Visualización de Estación FO con tarjetas PO colapsables y detalle de Mano de Obra (MO)
  Given que el usuario se encuentra en la bandeja principal de Consulta de Itemplan (HU-PAN-007)
  And el Itemplan Hijo "25-5592500061" registra la estación "FO" con la orden de pedido MO "2025-551300061"
  When pulsa la acción "Ver Estaciones" en la fila del Itemplan "25-5592500061"
  Then se abre el modal "ESTACIONES" con el subtítulo "ItemPlan: 25-5592500061" y la estación "FO" activa
  And visualiza los paneles paralelos "MAT" y "MO" con la tarjeta colapsable de la PO "2025-551300061" exponiendo EECC "PANGEA", Estado "CERTIFICADO" y Monto "3,611.10"
  When pulsa "Ver Detalle" en la tarjeta de la PO "2025-551300061"
  Then se abre el modal "DETALLE PO" con subtítulo "PO: 2025-551300061" en modo estrictamente solo lectura
  And la pestaña "DETALLE" muestra las columnas "Código", "Partida", "Baremo", "Precio", "Cantidad Inicial", "Cantidad Final" y "Total" con la partida "PANG-CABLEADO-1" y total general "TOTAL: S/. 3,611.10"

@HU-PAN-009 @happy_path @materiales
Scenario: Valorización de Orden de Pedido de Materiales (MAT) usando Cantidad Final
  Given que la estación "FO" cuenta con la PO de Materiales "2025-551300099" con material "00010715", UDM "MTR", Precio 2.77, Cantidad Inicial 40.00 y Cantidad Final 30.00
  When el usuario pulsa "Ver Detalle" sobre la PO "2025-551300099"
  Then la pestaña "DETALLE" exhibe las columnas de Materiales incluyendo "UDM" y sin columna "Baremo"
  And calcula el subtotal como 83.10 (2.77 * 30.00) y el pie de tabla muestra "TOTAL: S/. 83.10"

@HU-PAN-009 @happy_path @audit_log
Scenario: Auditoría cronológica ascendente en la pestaña LOG PO
  Given que el usuario tiene abierto el modal "DETALLE PO" para la PO "2025-551300061"
  When selecciona la pestaña "LOG PO"
  Then visualiza las transiciones en orden cronológico ascendente: "REGISTRADO", "VALIDADO" y "CERTIFICADO"
  And cada fila presenta las columnas "ESTADO", "FECHA" y "USUARIO" sin controles de edición ni cancelación

@HU-PAN-009 @negative @empty
Scenario: Estación sin órdenes de pedido y pestañas de detalle sin registros
  Given que un Itemplan Hijo no posee órdenes de pedido en su estación "FO"
  When el usuario abre el modal "ESTACIONES"
  Then visualiza el mensaje oficial "MSG-PAN-011"
  And ante una PO histórica sin transiciones o sin desglose de ítems el modal "DETALLE PO" muestra respectivamente "MSG-PAN-012" y "MSG-PAN-013"

@HU-PAN-009 @negative @security
Scenario: Bloqueo de acceso a estaciones y detalle PO para usuario EECC de otra contrata
  Given que el usuario pertenece a la Empresa Colaboradora "CONTRATA_A"
  When intenta consultar las estaciones o el detalle de una PO asignada a "CONTRATA_B"
  Then el sistema bloquea la operación y presenta el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Modal de Estaciones de Obra (Paneles Paralelos MAT y MO)

![Modal As-Is de Estaciones con Paneles MAT y MO](assets/modal_estaciones_itemplan_gestion_obra_pangeaco.png)

* **Archivo Local:** [modal_estaciones_itemplan_gestion_obra_pangeaco.png](assets/modal_estaciones_itemplan_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is del modal `"ESTACIONES"` para `ItemPlan: 25-5592500061` con el selector de estación `FO` activo, el panel izquierdo `MAT` y el panel derecho `MO` conteniendo la tarjeta colapsable `2025-551300061 - CERTIFICADO` (`EECC: PANGEA`, `ESTADO: CERTIFICADO`, `MONTO: 3,611.10`) y el botón `"Ver Detalle"`. En el sistema To-Be se suprimen todos los controles legacy de alta manual, edición o cancelación de órdenes.

### Referencia Visual 02: Modal Detalle de PO — Pestaña Detalle de Partidas Baremadas (`MO`)

![Modal As-Is Detalle PO Pestaña Detalle](assets/modal_detalle_po_gestion_obra_pangeaco.png)

* **Archivo Local:** [modal_detalle_po_gestion_obra_pangeaco.png](assets/modal_detalle_po_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is del modal `"DETALLE PO"` para `PO: 2025-551300061` con la pestaña `"DETALLE"` activa, mostrando la tabla de partidas baremadas (`Código: PANG-CABLEADO-1`, `Partida: Cableado Edificios Timbrado`, `Baremo: 1.00`, `Precio: 240.74`, `Cantidad Inicial: 15.00`, `Cantidad Final: 15.00`, `Total: 3611.10`), el consolidado `TOTAL: S/. 3611.10` y el botón `"Cerrar"`.

### Referencia Visual 03: Modal Detalle de PO — Pestaña Log de Estados (`LOG PO`)

![Modal As-Is Detalle PO Pestaña LOG PO](assets/modal_detalle_log_po_gestion_obra_pangeaco.png)

* **Archivo Local:** [modal_detalle_log_po_gestion_obra_pangeaco.png](assets/modal_detalle_log_po_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Captura As-Is de la pestaña `"LOG PO"` para `PO: 2025-551300061`, presentando la bitácora ascendente con las columnas `ESTADO`, `FECHA` y `USUARIO` (`REGISTRADO` / `LUCAS PARODI`, `VALIDADO` / `SOLANGE GRANDE SANDOVAL`, `CERTIFICADO` / `JORGE VASQUEZ`) y paginación inferior.

### Referencia Visual 04: Disparador en Bandeja Principal de Consulta de Itemplan

![Bandeja Principal de Consulta de Itemplan As-Is](assets/listado_gestion_obra_pangeaco.png)

* **Archivo Local:** [listado_gestion_obra_pangeaco.png](assets/listado_gestion_obra_pangeaco.png)
* **Descripción Funcional:** Bandeja principal de Consulta de Itemplan (`HU-PAN-007`) donde cada fila expone la acción `"Ver Estaciones"` para invocar el modal de estaciones y órdenes de pedido.
* **Brecha / Mockup To-Be:** Pendiente adjuntar prototipo To-Be en Figma alineado al Design System corporativo.

---

## 9. Dependencias y Trazabilidad

* **Historia Prerrequisito:** `HU-PAN-007` (Bandeja Paginada Server-Side de Itemplans Hijos y Filtros Multicriterio).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación JWT, RBAC y segregación multitenant `RN-GLO-002`).
* **Historias Hermanas en `HL-PAN-002`:** `HU-PAN-008` (Log de Estados), `HU-PAN-010` (Evidencias de Campo), `HU-PAN-011` (Ficha Integral y Mapa Interactivo), `HU-PAN-012` (Pestañas de Ciclo de Vida y Bitácora de Situaciones).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_obra_hija.md](../../02_contexto/flujos/pangeaco/consulta_obra_hija.md) (`FLUJO-PAN-002`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 10)
  * Especificación Técnica SDD: [HU-PAN-009-tecnica.md](HU-PAN-009-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Distribución en paneles paralelos `MAT`/`MO`, tarjetas colapsables, fórmulas diferenciadas `RN-PAN-004` y pestañas `LOG PO` / `DETALLE` confirmados en `HU-PAN-009-input.md`.
- [x] Reglas `RN-PAN-002`, `RN-PAN-004`, `RN-PAN-005`, `RN-PAN-015`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-011`, `MSG-PAN-012`, `MSG-PAN-013`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones transaccionales legacy (edición, cancelación, alta manual de PO, gestión de excesos/vales de reserva) delimitadas explícitamente.
- [x] Evidencias visuales As-Is copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando clasificación paralela `MAT`/`MO`, valorización exacta `MO` y `MAT`, orden cronológico ascendente en `LOG PO` y avisos vacíos `MSG-PAN-011`, `MSG-PAN-012`, `MSG-PAN-013`.
- [ ] Confirmada segregación multitenant EECC (`RN-GLO-002`) y ausencia total de botones de edición, cancelación o recálculo (`RN-PAN-005`).
- [ ] Validación funcional aprobada por Product Owner e Integratel.
