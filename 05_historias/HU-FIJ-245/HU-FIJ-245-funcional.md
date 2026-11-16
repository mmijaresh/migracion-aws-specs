---
id: HU-FIJ-245
title: "Especificación Funcional: Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-011
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-245 — Creación de PTR de Planta Interna y Cotización de Partidas por Estación y Área

## 1. Declaración de la Historia de Usuario

* **Como:** Operador de Empresa Colaboradora (EECC) titular asignada a la obra (perfil autorizado `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], scope `fija:cotizacion_pin:write`).
* **Quiero:** Acceder desde la Bandeja de Cotización a la consola de Detalle de Itemplan, seleccionar el área técnica de Mano de Obra (`MO_PIN`) dentro de la estación técnica "PIN", ingresar a la pantalla "CREACION PTR DEL ITEMPLAN", seleccionar actividades desde el catálogo superior mediante casillas de verificación (CHECK), ingresar las cantidades requeridas en la tabla inferior calculando en tiempo real los costos de Mano de Obra, Materiales y Total consolidado, y confirmar el guardado para generar la Petición de Trabajo (PTR).
* **Para:** Formular con exactitud técnica y tarifaria la cotización económica de la PTR de Planta Interna, garantizando la correcta integración de baremos y kits de materiales homologados, reflejando la PTR generada en su etapa inicial "No Aprobado" dentro del detalle de obra y encolándola automáticamente en la Bandeja de Aprobación PIN para el dictamen del Gestor TDP.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

Dentro del ciclo de vida integral de obras de Planta Interna, en el Hito 9.2 (Cotización de la Obra), la contratista colaboradora debe convertir el requerimiento técnico del Itemplan en una Petición de Trabajo (PTR) económica formalizada con precios unitarios, coeficientes de baremo y kits de materiales estandarizados.

El módulo conecta operativamente la Bandeja de Cotización con la consola de Detalle de Itemplan (`/detalleIP`), desde la cual se accede a la estación especializada `PIN` y al área de Mano de Obra (`MO_PIN`). En la pantalla "CREACION PTR DEL ITEMPLAN", el operador cuenta con una interfaz de doble tabla sincronizada: una grilla superior que actúa como catálogo de actividades autorizadas y una grilla inferior donde se configura el desglose cuantitativo con cómputo reactivo inmediato.

### 2.1 Disposición Visual de la Pantalla Intermedia `/detalleIP` (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------------------------------+
| DETALLE ITEMPLAN: 26-9913427334                                                                                 [EECC / TDP] [X] |
+----------------------------------------------------------------------------------------------------------------------------------+
| BARRA HORIZONTAL DE PROGRESIÓN DE ETAPAS DE LA PTR / ESTACIÓN (stpProgresionEstados):                                              |
| [ No Aprobado ]---[ Aprobado ]---[ Pendiente de validacion ]---[ Liquidado ]---[ Certificado ]---[ Cancelado ]---[ No tiene det ] |
| (Etapa activa de la PTR resaltada en barra superior con color distintivo)                                                          |
+----------------------------------------------------------------------------------------------------------------------------------+
| ESTACIONES TÉCNICAS DE LA OBRA:                                                                                                  |
| +------------------------------------------------------------------------------------------------------------------------------+ |
| | TARJETA ESTACIÓN: PIN (#crdEstacionPin)                                                                                      | |
| | Subdivisión por Áreas Técnicas:                                                                                              | |
| |                                                                                                                              | |
| | [ MAT_PIN ] (Solo lectura / Materiales integrados en partidas)                                                               | |
| |                                                                                                                              | |
| | [ MO_PIN  ] (#btnAreaMoPin - Clic navega a pantalla 'CREACION PTR DEL ITEMPLAN')                                             | |
| |                                                                                                                              | |
| | (Tras guardar la cotización, aquí se renderiza la tarjeta de la PTR generada: ej. '2026-001928' en etapa 'No Aprobado')      | |
| +------------------------------------------------------------------------------------------------------------------------------+ |
+----------------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Disposición Visual de la Pantalla "CREACION PTR DEL ITEMPLAN" (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------------------------------+
| CREACION PTR DEL ITEMPLAN: 26-9913427334                                                                        [EECC / TDP] [X] |
+----------------------------------------------------------------------------------------------------------------------------------+
| TABLA SUPERIOR: CATÁLOGO DE ACTIVIDADES DISPONIBLES (tblCatalogoActividades)                                                     |
| Toolbar: [Q Buscar registros...                    ]                              [= 5 Filas |v]   [Imprimir] [Expandir] [Export]|
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| | ACTIVIDAD                                                         | BAREMO | COSTO KIT | CHECK |                               |
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| | ACTUALIZACION DE RED HFC                                          |   10.7 |     31.60 |  [ ]  |                               |
| | ADECUACIONES COBRE XDSL EFM CENTRAL HASTA 12M                     |    7.0 |   1359.93 |  [ ]  |                               |
| | ADECUACIONES COBRE XDSL EFM URA HASTA 7.5M                        |    5.5 |    804.25 |  [ ]  |                               |
| | ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M                    |    7.5 |    857.61 |  [X]  | ---> (Seleccionada)           |
| | ADECUACIONES FIBRA ÓPTICA EN URA HASTA 7.5M                       |    6.5 |    620.52 |  [ ]  |                               |
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| Mostrando 1 a 5 de 259 registros                                             [ < ] (1) [2] [3] [4] [5] ... [52] [ > ]            |
+----------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                  |
| TABLA INFERIOR: DESGLOSE DE COTIZACIÓN DE LA PTR (tblCotizacionPtr)                                                              |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+----------+--------+          |
| | PARTIDA                        | PRECIO | BAREMO | CANTIDAD | COSTO MO | PRECIO KIT | COSTO MAT | TOTAL    | ACCIÓN |          |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+----------+--------+          |
| | ADECUACIONES FIBRA ÓPTICA C... |  43.19 |    7.5 | [  2   ] |   647.85 |     857.61 |   1715.22 |  2363.07 |  (🗑)  |          |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+----------+--------+          |
|                                                                                                                                  |
| FILA DE CIERRE Y CONSOLIDADO:                                                                                                    |
| [ Guardar ] (#btnGuardarPtr)                                                                        TOTAL: S/ 2,363.07           |
+----------------------------------------------------------------------------------------------------------------------------------+
```

### 2.3 Matriz Exhaustiva de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

#### Zona A: Vista Intermedia Detalle Itemplan (`/detalleIP`)

| Identificador UI | Cabecera / Elemento | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|---|:---:|---|---|
| `pnlDetalleItemplan` | `DETALLE ITEMPLAN` | Panel Contenedor | Sí | Aloja la cabecera del Itemplan, barra de progreso y tarjetas técnicas. | Despliega el identificador de obra de 10 dígitos y datos generales. |
| `stpProgresionEstados` | Barra de Progresión | Stepper Horizontal | Sí | Visualiza la evolución de la PTR/Estación en 7 etapas operativas (distintas de los 7 estados macro del Itemplan). | Muestra: `No Aprobado`, `Aprobado`, `Pendiente de validacion`, `Liquidado`, `Certificado`, `Cancelado`, `No tiene det`. |
| `crdEstacionPin` | Estación `PIN` | Tarjeta Técnica UI | Sí | Contenedor de la estación de Planta Interna que organiza sus áreas técnicas. | Agrupa los accesos a `MAT_PIN` y `MO_PIN`. |
| `btnAreaMatPin` | `MAT_PIN` | Enlace / Botón | No | Área técnica de Materiales. Solo informativo. | En Planta Interna, los materiales se cotizan integrados dentro de las actividades de Mano de Obra. |
| `btnAreaMoPin` | `MO_PIN` | Botón Primario de Área | Sí | Disparador de acceso a cotización (`onClick`). | Redirige inmediatamente a la consola "CREACION PTR DEL ITEMPLAN". |
| `crdPtrGenerada` | Tarjeta PTR Creada | Card de Etapa PTR | No | Renderizado dinámico post-guardado en la columna de etapa `No Aprobado`. | Muestra el código correlativo oficial generado para la PTR (ej. `2026-00192837`). |

#### Zona B: Tabla Superior - Catálogo de Actividades Disponibles

| Identificador UI | Cabecera / Elemento | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|---|:---:|---|---|
| `txtBuscarActividad` | `Buscar registros...` | Cuadro de Texto | No | Filtro reactivo en tiempo real con debounce de 300 ms (`onInput`). | Busca coincidencias por texto en el nombre de la actividad técnica. |
| `cboPaginacionCatalogo` | `5 Filas` | Selector Desplegable | Sí | Tamaño de página de la grilla de catálogo (`onChange`). | Opciones: 5, 10, 25, 50 registros. Configuración por defecto: 5 filas. |
| `btnImprimirCatalogo` | Ícono Impresora | Botón Utilitario | No | Imprime la relación visible del catálogo (`onClick`). | Dispara cuadro de diálogo de impresión del navegador. |
| `btnExpandirCatalogo` | Ícono Expandir | Botón Toggle | No | Maximiza la vista del catálogo (`onClick`). | Alterna la visualización a panel completo. |
| `btnExportarCatalogo` | Ícono Exportar | Botón Utilitario | No | Descarga el catálogo en formato tabular (`onClick`). | Exporta registros a hoja de cálculo. |
| `tblCatalogoActividades` | Catálogo de Actividades | Grilla DataTable | Sí | Grilla superior que expone las tareas autorizadas del tarifario PIN. | 4 columnas: `ACTIVIDAD`, `BAREMO`, `COSTO KIT`, `CHECK`. |
| `lblColActividadDesc` | `ACTIVIDAD` | Etiqueta Descriptiva | Sí | Nombre oficial y normalizado de la actividad técnica. | Ejemplo: `ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M`. |
| `lblColBaremoCatalogo` | `BAREMO` | Numérico Decimal | Sí | Factor multiplicador de dificultad técnica homologado. | Ejemplo: `7.5`. |
| `lblColCostoKit` | `COSTO KIT` | Moneda Decimal (PEN) | Sí | Costo base del paquete de materiales complementario. | Ejemplo: `857.61`. Formato `S/ #,##0.00`. |
| `chkSeleccionActividad` | `CHECK` | Casilla de Verificación | No | Selecciona o deselecciona la actividad (`onChange`). | Al marcar, agrega la fila a la tabla inferior. Al desmarcar, la remueve. |

#### Zona C: Tabla Inferior - Desglose de Cotización de la PTR

| Identificador UI | Cabecera Oficial | Tipo de Control | Editable | Función Operativa y Validación Algorítmica |
|---|---|---|:---:|---|
| `tblCotizacionPtr` | Desglose de Cotización | Grilla DataTable | No | Tabla inferior reactiva con las partidas seleccionadas para la nueva PTR. |
| `lblColPartidaNombre` | `PARTIDA` | Etiqueta de Texto | No | Nombre descriptivo de la actividad transferida desde el catálogo superior. |
| `lblColPrecioBase` | `PRECIO` | Moneda Decimal (PEN) | No | Tarifa unitaria base contractual pactada con la contrata (ej. `43.19`). |
| `lblColBaremoPartida` | `BAREMO` | Numérico Decimal | No | Coeficiente técnico de baremo heredado de la actividad (ej. `7.5`). |
| `txtCantidadPartida` | `CANTIDAD` | Input Numérico (`txt`) | **Sí** | Metrado o unidades requeridas. Al escribir (`onInput`), dispara recálculo reactivo de MO, MAT y TOTAL. Debe ser número entero mayor a cero. |
| `lblColCostoMoPartida` | `COSTO MO` | Moneda Decimal (PEN) | No | Monto calculado de Mano de Obra: PRECIO * BAREMO * CANTIDAD (ej. `647.85`). |
| `lblColPrecioKitPartida`| `PRECIO KIT` | Moneda Decimal (PEN) | No | Costo unitario del kit de materiales asignado a la partida (ej. `857.61`). |
| `lblColCostoMatPartida` | `COSTO MAT` | Moneda Decimal (PEN) | No | Monto calculado de Materiales: PRECIO KIT * CANTIDAD (ej. `1715.22`). |
| `lblColTotalPartida` | `TOTAL` | Moneda Decimal (PEN) | No | Importe total por partida: COSTO MO + COSTO MAT (ej. `2363.07`). |
| `btnEliminarPartida` | `ACCIÓN` (Tacho Rojo) | Botón de Ícono | **Sí** | Ícono de tacho en círculo rojo. Remueve la fila, desmarca la casilla CHECK en el catálogo y actualiza el totalizador global. |

#### Zona D: Barra Consolidada y Controles de Acción

| Identificador UI | Control / Etiqueta | Tipo de Control | Función Operativa y Comportamiento |
|---|---|---|---|
| `lblTotalConsolidado` | `TOTAL: S/ [Importe]` | Etiqueta Numérica | Sumatoria automática de la columna TOTAL de todas las partidas cotizadas. |
| `btnGuardarPtr` | Botón `Guardar` | Botón Primario Azul | Valida que existan partidas con cantidad > 0, genera la PTR, retorna a `/detalleIP` e inserta tarjeta en etapa de PTR `No Aprobado`. |
| `spnGuardandoPtr` | Spinner de Progreso | Indicador UI | Bloquea la interacción durante el procesamiento transaccional del backend. |
| `tstPtrGenerada` | Toast de Notificación | Notificación Flotante | Mensaje emergente de confirmación con el código de PTR asignado (`MSG-FIJ-726`). |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y SoD):** La formulación, selección de partidas y guardado de cotizaciones de PTR está reservado estrictamente al operador de la Empresa Colaboradora (EECC) titular asignada a la obra (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], scope `fija:cotizacion_pin:write`). Los perfiles de supervisión y gestión TDP solo disponen de permisos de consulta y auditoría en modo de solo lectura.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda creación y guardado de cotización genera un registro de auditoría con estampa de tiempo UTC, usuario de contrata autenticado, Itemplan y detalle analítico de partidas, garantizando la inmutabilidad de la bitácora del plan de obra.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** Para habilitar la pantalla de creación de PTR y permitir la formulación económica, el Itemplan debe encontrarse en estado canónico `PRE-DISEÑO` (`ID 1`), o en estado `DISEÑO` (`ID 2`) con cotización/PTR rechazada desde la Bandeja de Aprobación PIN. En cualquier otro estado operativo del Itemplan, la opción de cotización permanece inhabilitada.
* **`RN-FIJ-002` (Integración Automática de Materiales en PIN):** En el dominio de Planta Interna, las actividades técnicas contemplan su kit de materiales estandarizado dentro del tarifario oficial (`PRECIO KIT`). El costo de materiales se computa automáticamente en función de la cantidad ingresada, sin requerir una cotización aislada en el área de materiales.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Las obras de Planta Interna se ejecutan en centrales y salas técnicas cerradas sin afectación de vía pública, por lo cual la PTR generada avanza en circuito cerrado directamente hacia la Bandeja de Aprobación PIN sin requerir licencias municipales.
* **`RN-FIJ-020` (Enlace Bidireccional con Detalle de Obra):** Existe una navegación fluida y consistente entre la consola de Detalle de Itemplan (`/detalleIP`) y la pantalla de cotización. Al pulsar "Guardar", el Itemplan transiciona a estado `DISEÑO` (`ID 2`), el sistema retorna a `/detalleIP` y actualiza inmediatamente la vista del área técnica mostrando la nueva tarjeta de PTR bajo la columna de etapa `No Aprobado`.

### 3.2 Mensajería Oficial del Sistema (SSOT Desduplicada)

* `MSG-FIJ-722`: *"Acceso denegado: No cuenta con permisos para formular cotizaciones de PTR."* (Alerta de seguridad desplegada si un perfil sin scope de escritura intenta acceder a la pantalla o disparar el guardado).
* `MSG-FIJ-726`: *"Operación exitosa: Se generó la PTR [CÓDIGO_PTR] para el Itemplan [CÓDIGO_ITEMPLAN] correctamente."* (Notificación de confirmación tras el registro y persistencia de la PTR en el sistema).
* `MSG-FIJ-727`: *"Debe ingresar una cantidad mayor a cero para las partidas seleccionadas."* (Validación bloqueante si se intenta guardar con una o más partidas con cantidad vacía, nula o menor o igual a cero).
* `MSG-FIJ-728`: *"Debe seleccionar al menos una actividad del catálogo para generar la cotización de la PTR."* (Validación bloqueante si se pulsa "Guardar" y la tabla inferior de cotización no registra ninguna partida).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

```mermaid
flowchart TD
    Start(["🟢 Inicio: Operador EECC en Bandeja de Cotización"]) --> ClickItemplan["Hacer clic en código de Itemplan ej. 26-9913427334"]
    ClickItemplan --> OpenDetalle["Abrir consola DETALLE ITEMPLAN /detalleIP"]
    
    OpenDetalle --> ValidateState{"¿Itemplan en PRE-DISEÑO o con cotización rechazada en Aprobación PIN?"}
    ValidateState -->|No| BlockEdit["Visualización en solo lectura sin opción de cotizar"]
    BlockEdit --> EndRead(["🔴 Fin: Modo Consulta"])
    
    ValidateState -->|Sí| ViewStation["Visualizar tarjeta de estación PIN"]
    ViewStation --> ClickMoPin["Pulsar botón MO_PIN en área técnica"]
    
    ClickMoPin --> OpenCreacionPtr["Abrir pantalla CREACION PTR DEL ITEMPLAN"]
    OpenCreacionPtr --> LoadCatalogo["Cargar catálogo superior tblCatalogoActividades (5 filas por defecto)"]
    
    LoadCatalogo --> UserAction{"¿Qué acción realiza el operador?"}
    
    UserAction -->|Buscar / Paginar| FilterCatalogo["Usa txtBuscarActividad o cambia selector cboPaginacionCatalogo"]
    FilterCatalogo --> LoadCatalogo
    
    UserAction -->|Marcar Actividad| CheckItem["Marcar casilla CHECK de una actividad"]
    CheckItem --> AddRow["Incorporar partida en tabla inferior tblCotizacionPtr"]
    AddRow --> InputCantidad["Ingresar CANTIDAD requerida en txtCantidadPartida"]
    
    InputCantidad --> CalcLive["Cálculo algorítmico inmediato de COSTO MO, COSTO MAT y TOTAL"]
    CalcLive --> UpdateConsolidado["Actualizar sumatoria global en TOTAL: S/"]
    UpdateConsolidado --> UserAction
    
    UserAction -->|Eliminar Partida| DeleteItem["Pulsar botón tacho rojo btnEliminarPartida"]
    DeleteItem --> RemoveRow["Remover fila de tblCotizacionPtr"]
    RemoveRow --> UncheckCatalogo["Desmarcar casilla CHECK en catálogo superior"]
    UncheckCatalogo --> UpdateConsolidado
    
    UserAction -->|Guardar Cotización| ClickGuardar["Pulsar botón azul Guardar (btnGuardarPtr)"]
    ClickGuardar --> ValidatePartidas{"¿Tabla inferior tiene partidas con CANTIDAD > 0?"}
    
    ValidatePartidas -->|Sin partidas| ErrorNoPartidas["Mostrar advertencia MSG-FIJ-728"]
    ErrorNoPartidas --> UserAction
    
    ValidatePartidas -->|Cantidad inválida| ErrorCantidad["Mostrar advertencia MSG-FIJ-727"]
    ErrorCantidad --> UserAction
    
    ValidatePartidas -->|Válido| PersistPtr["Backend genera código unívoco de PTR ej. 2026-00192837"]
    PersistPtr --> SaveDetail["Persistir partidas, importes y registrar bitácora de auditoría"]
    SaveDetail --> EmitEvent["Emitir evento asíncrono PtrCreadaEvent hacia Kafka"]
    EmitEvent --> RedirectDetalle["Redirigir automáticamente a consola /detalleIP"]
    RedirectDetalle --> RenderCard["Renderizar tarjeta de PTR en área MO_PIN bajo etapa No Aprobado"]
    RenderCard --> EnqueueApproval["Expediente disponible en Bandeja de Aprobación PIN para Gestor TDP"]
    EnqueueApproval --> EndSuccess(["🟢 Fin: PTR Generada Exitosamente"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Arquitectura Reactiva en Angular 18+ (Signals y FormArray)

* **Enlace Bidireccional de Grillas:** La sincronización entre la tabla superior de catálogo (`tblCatalogoActividades`) y la tabla inferior de cotización (`tblCotizacionPtr`) se gestiona mediante Signals y Formularios Reactivos (`FormArray`).
* **Marcado de Casilla `CHECK`:** Cuando el usuario marca la casilla de una actividad en el catálogo, el sistema valida que no exista previamente en la tabla inferior y añade una nueva fila con los valores de `PRECIO`, `BAREMO`, `PRECIO KIT` pre-poblados y `CANTIDAD` inicializada en 1.
* **Desmarcado de Casilla `CHECK`:** Si el usuario desmarca la casilla en la tabla superior o pulsa el botón de tacho rojo en la tabla inferior, la fila es purgada del formulario reactivo y el catálogo actualiza el estado de la casilla a desmarcada.
* **Debounce en Búsqueda:** El campo de búsqueda `txtBuscarActividad` implementa un retardo reactivo (*debounce*) de 300 milisegundos para optimizar el filtrado de registros sobre el catálogo de más de 250 tareas homologadas.

### 5.2 Modelo Matemático de Fórmulas en Tiempo Real

El motor de cálculo opera de manera síncrona en cliente ejecutando los siguientes algoritmos matemáticos ante cualquier pulsación en el campo `CANTIDAD`:

1. **Mano de Obra:**
   $$\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$$
   *Ejemplo:* Con tarifa `43.19`, baremo `7.5` y cantidad `2`:
   $$\text{COSTO MO} = 43.19 \times 7.5 \times 2 = 647.85$$

2. **Materiales:**
   $$\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$$
   *Ejemplo:* Con precio de kit `857.61` y cantidad `2`:
   $$\text{COSTO MAT} = 857.61 \times 2 = 1715.22$$

3. **Total por Partida:**
   $$\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$$
   *Ejemplo:*
   $$\text{TOTAL} = 647.85 + 1715.22 = 2363.07$$

4. **Total Consolidado de la PTR:**
   $$\text{TOTAL CONSOLIDADO} = \sum_{i=1}^{n} \text{TOTAL}_i$$
   *El valor resultante actualiza en tiempo real la etiqueta `TOTAL: S/` al pie de la tabla.*

### 5.3 Renderizado Dinámico en Detalle de Itemplan (`/detalleIP`)

Tras confirmarse el guardado, la interfaz redirige a la consola `/detalleIP`. En la sección de la estación `PIN`, bajo la subdivisión técnica `MO_PIN`, se genera dinámicamente una tarjeta que exhibe:
* Código oficial de la PTR (formato `YYYY-XXXXXXXX`, ej. `2026-00192837`).
* Importe económico total cotizado (ej. `S/ 2,363.07`).
* Ubicación de la tarjeta en la columna de etapa de PTR `No Aprobado`, reflejando que la propuesta se encuentra a la espera del dictamen del Gestor TDP.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Selección, Cotización y Guardado)
1. El operador de la contrata titular accede a la Bandeja de Cotización (`/bandejaCotizacion`) y localiza el Itemplan `26-9913427334`.
2. Pulsa sobre el código del Itemplan, abriendo la vista intermedia `/detalleIP`.
3. En la tarjeta de la estación `PIN`, hace clic en el botón `MO_PIN`.
4. El sistema despliega la pantalla "CREACION PTR DEL ITEMPLAN: 26-9913427334" con el catálogo superior de 5 filas y la tabla inferior vacía.
5. El operador localiza la actividad `ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M` y marca la casilla `CHECK`.
6. La actividad se traslada a la tabla inferior. El operador ingresa `2` en el campo `CANTIDAD`.
7. El sistema calcula inmediatamente `COSTO MO = 647.85`, `COSTO MAT = 1715.22`, `TOTAL = 2363.07` y actualiza la sumatoria global a `TOTAL: S/ 2,363.07`.
8. El operador pulsa el botón "Guardar".
9. El backend persiste la cotización, asigna el código correlativo `2026-00192837` y redirige a `/detalleIP`.
10. La pantalla `/detalleIP` presenta la tarjeta de la PTR `2026-00192837` en el área `MO_PIN` bajo la etapa `No Aprobado`.

### 6.2 Caso de Uso Alternativo (Búsqueda Rápida y Paginación en Catálogo)
1. El operador necesita cotizar una partida de tendido de fibra óptica entre más de 250 actividades disponibles.
2. Escribe `FIBRA OPTICA` en el cuadro de búsqueda `txtBuscarActividad`.
3. Con un debounce de 300 ms, la grilla del catálogo filtra dinámicamente las actividades coincidentes.
4. El operador cambia el selector de paginación a `25 Filas` para revisar el listado completo sin necesidad de navegar múltiples páginas.

### 6.3 Caso de Uso Alternativo (Eliminación de Partida con Desmarcado Automático)
1. El operador tiene una partida agregada en la tabla inferior pero decide retirarla por ajuste de ingeniería.
2. Pulsa el botón con ícono de tacho de basura en círculo rojo de dicha fila.
3. La fila se elimina inmediatamente de la tabla inferior.
4. La casilla `CHECK` correspondiente en el catálogo superior se desmarca automáticamente.
5. El totalizador `TOTAL: S/` descuenta el importe de la partida eliminada en tiempo real.

### 6.4 Caso de Uso de Excepción (Intento de Guardado con Cantidades Inválidas o Tabla Vacía)
1. El operador intenta pulsar "Guardar" sin haber marcado ninguna actividad.
2. El sistema intercepta la acción y despliega la notificación de advertencia `MSG-FIJ-728`.
3. En otro intento, marca una actividad pero deja el campo `CANTIDAD` vacío o ingresa `0`.
4. El sistema bloquea el guardado y emite el mensaje `MSG-FIJ-727`.

### 6.5 Caso de Uso de Excepción (Intento de Formulación por Perfil sin Atribuciones)
1. Un usuario autenticado con perfil de supervisión TDP o de contrata no asignada intenta forzar el guardado de la PTR.
2. El sistema valida los permisos y scopes (`fija:cotizacion_pin:write`).
3. Al no coincidir las atribuciones de seguridad, bloquea la petición con error HTTP 403 Forbidden y presenta el mensaje `MSG-FIJ-722`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-245 @smoke @happy_path
Escenario: Acceso a la consola de Detalle de Itemplan y apertura de creación de PTR
  Dado que el operador de la EECC con rol "TERRITORIO_INGENIERIA_CONTRATAS" está autenticado
  Y el Itemplan "26-9913427334" se encuentra en estado "PRE-DISEÑO"
  Cuando pulsa sobre el enlace del Itemplan en la Bandeja de Cotización
  Entonces el sistema navega a la vista "/detalleIP?item=26-9913427334"
  Y muestra la barra horizontal de 7 etapas de PTR/Estación y la tarjeta técnica "PIN"
  Cuando el operador hace clic sobre el área "MO_PIN"
  Entonces el sistema abre la pantalla "CREACION PTR DEL ITEMPLAN: 26-9913427334"
  Y presenta la tabla superior "tblCatalogoActividades" con paginador de 5 filas
  Y la tabla inferior "tblCotizacionPtr" vacía con totalizador "TOTAL: S/ 0.00".

@HU-FIJ-245 @happy_path @calculation
Escenario: Selección de actividad técnica, ingreso de metrado y cálculo reactivo en tiempo real
  Dado que el operador visualiza la actividad "ADECUACIONES FIBRA ÓPTICA EN CENTRAL HASTA 12M"
  Y dicha actividad registra PRECIO contractual 43.19, BAREMO 7.5 y COSTO KIT 857.61
  Cuando marca la casilla "CHECK" de la fila en el catálogo superior
  Entonces la actividad se incorpora inmediatamente a la tabla inferior de cotización
  Cuando el operador ingresa "2" en el campo CANTIDAD
  Entonces el sistema computa de forma sincrónica:
    * COSTO MO  = 43.19 * 7.5 * 2 = 647.85
    * COSTO MAT = 857.61 * 2       = 1715.22
    * TOTAL     = 647.85 + 1715.22 = 2363.07
  Y actualiza la sumatoria global al pie de la tabla a "TOTAL: S/ 2,363.07".

@HU-FIJ-245 @happy_path @delete
Escenario: Eliminación de partida desde la grilla inferior y desmarcado en catálogo
  Dado que la tabla inferior contiene una partida seleccionada con TOTAL "2363.07"
  Cuando el operador pulsa el botón con ícono de tacho rojo en la columna ACCIÓN
  Entonces la partida es eliminada de la tabla inferior
  Y la casilla "CHECK" de la actividad en el catálogo superior se desmarca automáticamente
  Y el consolidado al pie de la tabla se actualiza a "TOTAL: S/ 0.00".

@HU-FIJ-245 @happy_path @save
Escenario: Guardado exitoso de cotización, persistencia de PTR y visualización en etapa No Aprobado
  Dado que la tabla inferior registra partidas con cantidades válidas mayores a cero
  Cuando el operador pulsa el botón azul "Guardar"
  Entonces el backend genera el código correlativo de PTR unívoco "2026-00192837"
  Y persiste el desglose de partidas y la bitácora transaccional
  Y redirige al operador a la consola "/detalleIP"
  Y en el área "MO_PIN" de la estación "PIN" renderiza una tarjeta con la PTR "2026-00192837" bajo la etapa de PTR "No Aprobado"
  Y la orden queda disponible en la Bandeja de Aprobación PIN para el Gestor TDP.

@HU-FIJ-245 @negative @validation
Escenario: Validación bloqueante al intentar guardar sin partidas o con cantidad cero
  Dado que el operador se encuentra en la pantalla de cotización sin partidas agregadas
  Cuando pulsa el botón "Guardar"
  Entonces el sistema bloquea la operación y despliega el mensaje "MSG-FIJ-728"
  Y cuando agrega una partida pero mantiene la CANTIDAD en cero
  Entonces el sistema bloquea el guardado y despliega el mensaje "MSG-FIJ-727".

@HU-FIJ-245 @negative @security
Escenario: Bloqueo de formulación a perfiles no autorizados
  Dado que un usuario sin scope "fija:cotizacion_pin:write" intenta ejecutar el guardado de la PTR
  Cuando el sistema evalúa sus permisos
  Entonces deniega el acceso con error HTTP 403 Forbidden
  Y despliega la alerta de seguridad "MSG-FIJ-722".
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/DetallePI.png`](assets/DetallePI.png) | Captura de pantalla del sistema en producción correspondiente a la vista intermedia `/detalleIP?item=26-9913427334`. | Valida el título superior `DETALLE ITEMPLAN: 26-9913427334`, la barra horizontal de 7 etapas de progresión PTR/Estación (`No Aprobado`, `Aprobado`, `Pendiente de validacion`, `Liquidado`, `Certificado`, `Cancelado`, `No tiene detalle`) y la tarjeta técnica de la estación `PIN` con los accesos por área técnica `MAT_PIN` y `MO_PIN`. |
| [`assets/Creacion PTR.png`](assets/Creacion%20PTR.png) | Captura de pantalla de la pantalla operativa de cotización desplegada al accionar `MO_PIN`. | Valida el título `CREACION PTR DEL ITEMPLAN: 26-9913427334`, la tabla superior de catálogo con buscador rápido, selector de `5 Filas` y columnas `ACTIVIDAD`, `BAREMO`, `COSTO KIT`, `CHECK`, la tabla inferior con desglose de partidas (`PARTIDA`, `PRECIO`, `BAREMO`, `CANTIDAD`, `COSTO MO`, `PRECIO KIT`, `COSTO MAT`, `TOTAL`, botón tacho rojo en `ACCIÓN`), el totalizador al pie `TOTAL:S/. 0.00` y el botón azul `Guardar`. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores e Historias Previas:**
  * [bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md): Flujo macro de cotización de Planta Interna.
  * `HU-FIJ-243`: Consulta y filtrado de obras en la Bandeja de Cotización de Planta Interna.
* **Flujos Sucesores e Historias Hijas:**
  * [bandeja_aprobacion_interna_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md): Bandeja de Aprobación PIN para fiscalización y dictamen del Gestor TDP.
  * `HU-FIJ-240`: Consulta, filtrado y auditoría de cotizaciones PIN en Bandeja de Aprobación.
  * `HU-FIJ-241`: Dictamen Aprobatorio de Cotización PIN y generación de Solicitud de Creación OC.
  * `HU-FIJ-242`: Dictamen de Rechazo de Cotización PIN y reversión a bandeja de EECC.
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo maestro de actores, roles RBAC y scopes JWT OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Requerimiento formalizado con base en evidencias de producción (`DetallePI.png` y `Creacion PTR.png`), matriz de controles UI estructurada con nomenclatura oficial Java/.NET, catálogo de actividades y fórmulas de cálculo de Mano de Obra y Materiales conciliadas con tarifas homologadas.
* **DoD Funcional:** 6 escenarios BDD Gherkin especificados cubriendo happy path, cálculo reactivo, eliminación de partidas, validaciones de cantidad y seguridad RBAC, wireframes ASCII validados, diagramas Mermaid con sintaxis Poka-Yoke y suite documental completa generada en `05_historias/HU-FIJ-245/` con estado `Generated`.
