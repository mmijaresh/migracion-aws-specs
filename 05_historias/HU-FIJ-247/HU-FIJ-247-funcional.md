---
id: HU-FIJ-247
title: "Especificación Funcional: Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-019
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-247 — Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Redes de Integratel (TDP) autorizado (perfiles técnicos con Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106], con scope de escritura `fija:po_rechazadas:write`).
* **Quiero:** Acceder desde la Bandeja de PTR Rechazadas a la pantalla operativa "EDITAR PTR: [CÓDIGO_PTR]", visualizar el catálogo superior de actividades y la tabla inferior con las partidas preexistentes de la orden, seleccionar nuevas actividades mediante casillas CHECK, eliminar partidas improcedentes mediante el ícono de tacho de basura, modificar las cantidades en tiempo real recalculando automáticamente los montos de Mano de Obra (MO), Materiales (MAT) y Total acumulado según precios y baremos contractuales, y al pulsar "Guardar", desplegar el modal "SOLICITUD EXCESO" para adjuntar obligatoriamente el archivo probatorio de sustento técnico y registrar el comentario explicativo antes de confirmar la actualización.
* **Para:** Reajustar técnicamente la composición y volumetría presupuestal de la orden desestimada garantizando la exactitud tarifaria, el estricto respaldo documental de la modificación y la formalización automática de la Solicitud de Exceso para su oportuna tramitación financiera downstream.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

Dentro del ciclo de vida operativo de obras de Planta Interna, cuando una Petición de Trabajo (PTR / PO) es rechazada durante el dictamen técnico o financiero de cotización o liquidación, el personal especializado de Redes TDP debe disponer de un mecanismo ágil pero estrictamente fiscalizado para reconfigurar la orden desestimada fuera del flujo regular de alta.

La pantalla "EDITAR PTR: [CÓDIGO_PTR]" provee una consola de doble grilla sincronizada en tiempo real: una tabla superior que despliega el catálogo de actividades homologadas de Planta Interna y una tabla inferior precargada con las partidas existentes de la orden. El gestor puede alterar cantidades, añadir nuevas tareas técnicas o retirar partidas que ya no apliquen.

Para salvaguardar la coherencia presupuestal y prevenir desviaciones sin control, la confirmación de las modificaciones está supeditada al despliegue obligatorio del modal emergente "SOLICITUD EXCESO". En este diálogo modal, el gestor debe adjuntar obligatoriamente el archivo de sustento técnico (informe de replanteo, metrados en Excel, diagramas o fotos) y registrar un comentario explicativo formal antes de que el sistema autorice la persistencia y dispare la correspondiente Solicitud de Exceso.

### 2.1 Disposición Visual de la Pantalla "EDITAR PTR" (Wireframe Conceptual Markdown)

```text
+----------------------------------------------------------------------------------------------------------------------------------+
| EDITAR PTR: 2019-25060013                                                                                       [GESTOR TDP] [X] |
+----------------------------------------------------------------------------------------------------------------------------------+
| TABLA SUPERIOR: CATÁLOGO DE ACTIVIDADES DISPONIBLES (tblCatalogoActividades)                                                     |
| Toolbar: [Q Buscar registros...                    ]                              [= 5 Filas |v]   [Imprimir] [Expandir] [Export]|
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| | ACTIVIDAD                                                         | BAREMO | COSTO KIT | CHECK |                               |
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| | ADECUACIONES INDOOR                                               |      7 |    300.00 |  [ ]  |                               |
| | AMPLIACION DE TARJETAS INDOOR                                     |      7 |         0 |  [ ]  |                               |
| | AMPLIACION MDF                                                    |     11 |   2828.57 |  [X]  | ---> (Seleccionada)           |
| | AMPLIACIÓN ENLACES X SATURACIÓN                                   |      5 |    156.55 |  [ ]  |                               |
| | APAGADO DE EQUIPOS                                                |      5 |     41.32 |  [ ]  |                               |
| +-------------------------------------------------------------------+--------+-----------+-------+                               |
| Mostrando 1 a 5 de 34 registros                                              [ < ] (1) [2] [3] [4] [5] [6] [7] [ > ]              |
+----------------------------------------------------------------------------------------------------------------------------------+
|                                                                                                                                  |
| TABLA INFERIOR: DESGLOSE DE COTIZACIÓN DE LA PTR (tblCotizacionPtr)                                                              |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+--------------+--------+    |
| | PARTIDA                        | PRECIO | BAREMO | CANTIDAD | COSTO MO | PRECIO KIT | COSTO MAT | TOTAL        | ACCIÓN |    |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+--------------+--------+    |
| | TECHNICAL SITE SURVEY RESID... |  45.77 |      3 | [  1   ] |   129.57 |          0 |      0.00 |       129.57 |  (🗑)  |    |
| | AMPLIACION MDF                 |  45.77 |     11 | [  4   ] |  2013.88 |    2828.57 |  11314.28 | S/. 13328.16 |  (🗑)  |    |
| +--------------------------------+--------+--------+----------+----------+------------+-----------+--------------+--------+    |
|                                                                                                                                  |
| FILA DE CIERRE Y CONSOLIDADO:                                                                                                    |
| [ Guardar ] (#btnGuardarPtr)                                                                       TOTAL:S/. 13457.73            |
+----------------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Disposición Visual del Modal Emergente "SOLICITUD EXCESO" (Wireframe Conceptual Markdown)

```text
+------------------------------------------------------------------------------+
|                                     (!)                                      |
|                              SOLICITUD EXCESO                                |
+------------------------------------------------------------------------------+
|                                                                              |
|  SUBIR EVIDENCIA EXCESO  [ Elegir archivo ] No se eligió ningún archivo      |
|  (#fupEvidenciaExceso)                                                       |
|                                                                              |
|  +------------------------------------------------------------------------+  |
|  | Ingresar Comentario...                                                 |  |
|  | (#txtComentarioExceso)                                                 |  |
|  +------------------------------------------------------------------------+  |
|                                                                              |
|                     [ Si, generar Solicitud! ]    [ Cancel ]                 |
|                     (#btnGenerarSolicitudExceso)  (#btnCancelarSolicitud)    |
+------------------------------------------------------------------------------+
```

### 2.3 Matriz Exhaustiva de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

#### Zona A: Tabla Superior - Catálogo de Actividades Disponibles

| Identificador UI | Cabecera / Elemento | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación |
|---|---|---|:---:|---|---|
| `pnlCatalogoActividades` | Panel de Catálogo | Panel Contenedor | Sí | Aloja la barra de herramientas y la grilla superior de tareas técnicas. | Estructura visual de tarjeta con bordes redondeados y sombra suave. |
| `txtBuscarActividad` | `Buscar registros...` | Cuadro de Texto | No | Filtro reactivo en tiempo real con debounce de 300 ms (`onInput`). | Busca coincidencias de texto sobre la columna ACTIVIDAD. |
| `cboPaginacionCatalogo` | `5 Filas` | Selector Desplegable | Sí | Tamaño de página de la grilla de catálogo (`onChange`). | Opciones: 5, 10, 20 registros por vista. Valor predeterminado: 5 filas. |
| `btnImprimirCatalogo` | Ícono Impresora | Botón Utilitario | No | Imprime el catálogo filtrado (`onClick`). | Dispara el diálogo de impresión del navegador. |
| `btnFullscreenCatalogo` | Ícono Expandir | Botón Toggle | No | Maximiza el área visual del catálogo (`onClick`). | Alterna entre vista normal y pantalla completa. |
| `btnExportarCatalogo` | Ícono Exportar | Botón Utilitario | No | Descarga las actividades en formato tabular (`onClick`). | Exporta a formato CSV o Excel. |
| `tblCatalogoActividades` | Catálogo de Actividades | Grilla DataTable | Sí | Grilla con las 34 actividades autorizadas de Planta Interna. | 4 columnas: ACTIVIDAD, BAREMO, COSTO KIT, CHECK. |
| `lblColActividadDesc` | `ACTIVIDAD` | Etiqueta Descriptiva | Sí | Nombre oficial y técnico de la actividad (ej. `AMPLIACION MDF`). | Texto informativo de solo lectura. |
| `lblColBaremoCatalogo` | `BAREMO` | Numérico Decimal | Sí | Coeficiente de dificultad técnica asignado en tarifario (ej. `11`). | Valor numérico de solo lectura. |
| `lblColCostoKit` | `COSTO KIT` | Moneda Decimal (PEN) | Sí | Costo base del kit de materiales asignado en tarifario (ej. `2828.57`). | Formato monetario `S/ #,##0.00`. |
| `chkSeleccionActividad` | `CHECK` | Casilla de Verificación | No | Selección de actividad para la cotización (`onChange`). | Al marcar, agrega la partida a la tabla inferior con cantidad 1. Al desmarcar, la retira y recalcula. |

#### Zona B: Tabla Inferior - Desglose de Cotización de la PTR

| Identificador UI | Cabecera Oficial | Tipo de Control | Editable | Función Operativa y Regla de Cálculo |
|---|---|---|:---:|---|
| `tblCotizacionPtr` | Desglose Cotización | Grilla DataTable | No | Tabla inferior reactiva con las partidas precargadas y agregadas de la PTR. |
| `lblColPartidaNombre` | `PARTIDA` | Etiqueta de Texto | No | Nombre descriptivo de la actividad (ej. `TECHNICAL SITE SURVEY RESIDENCIAL`, `AMPLIACION MDF`). |
| `lblColPrecioBase` | `PRECIO` | Moneda Decimal (PEN) | No | Tarifa unitaria base pactada en el contrato de la orden (ej. `45.77`). |
| `lblColBaremoPartida` | `BAREMO` | Numérico Decimal | No | Factor de baremo transferido desde la actividad (ej. `3`, `11`). |
| `txtCantidadPartida` | `CANTIDAD` | Input Numérico (`txt`) | **Sí** | Metrado o unidades requeridas. Al escribir (`onInput`), dispara recálculo reactivo de MO, MAT y TOTAL. Debe ser número mayor a cero. |
| `lblColCostoMoPartida` | `COSTO MO` | Moneda Decimal (PEN) | No | Monto calculado de Mano de Obra: PRECIO * BAREMO * CANTIDAD (ej. `2,013.88`). |
| `lblColPrecioKitPartida`| `PRECIO KIT` | Moneda Decimal (PEN) | No | Precio base del kit de materiales asociado (ej. `0.00`, `2,828.57`). |
| `lblColCostoMatPartida` | `COSTO MAT` | Moneda Decimal (PEN) | No | Monto calculado de Materiales: PRECIO KIT * CANTIDAD (ej. `11,314.28`). |
| `lblColTotalPartida` | `TOTAL` | Moneda Decimal (PEN) | No | Importe total de la partida: COSTO MO + COSTO MAT (ej. `13,328.16`). |
| `btnEliminarPartida` | `ACCIÓN` (Tacho Rojo) | Botón de Ícono (`btn`) | **Sí** | Ícono de tacho en círculo rojo. Remueve la fila, desmarca la casilla CHECK en el catálogo y actualiza el totalizador consolidado. |

#### Zona C: Fila de Cierre y Consolidado Económico

| Identificador UI | Control / Etiqueta | Tipo de Control | Función Operativa y Comportamiento |
|---|---|---|---|
| `btnGuardarPtr` | Botón `Guardar` | Botón Primario Azul | Valida que la tabla registre al menos una partida con cantidad válida y despliega el modal `mdlSolicitudExceso`. |
| `lblTotalConsolidado` | `TOTAL:S/. [Importe]` | Etiqueta Numérica | Sumatoria automática de la columna TOTAL de todas las partidas añadidas (ej. `TOTAL:S/. 13457.73`). |

#### Zona D: Modal Emergente "SOLICITUD EXCESO" (`mdlSolicitudExceso`)

| Identificador UI | Elemento / Control | Tipo de Control | ¿Oblig.? | Función Operativa y Reglas de Interacción |
|---|---|---|:---:|---|
| `mdlSolicitudExceso` | Contenedor Modal | Diálogo Modal Centrado | Sí | Ventana emergente con fondo bloqueante (backdrop) e ícono de advertencia `(!)`. |
| `lblTituloModalExceso` | `SOLICITUD EXCESO` | Etiqueta de Título | Sí | Título centrado del diálogo modal. |
| `fupEvidenciaExceso` | `SUBIR EVIDENCIA EXCESO` | Cargador de Archivos | **Sí** | **Campo estrictamente obligatorio (RN-FIJ-016).** Admite documentos técnicos de respaldo en formatos PDF, XLSX, ZIP, PNG y JPG con peso máximo de 25 MB. |
| `txtComentarioExceso` | Placeholder: `Ingresar Comentario...` | Área de Texto Multilínea | **Sí** | **Campo estrictamente obligatorio (RN-FIJ-016).** Explicación técnica detallada de la justificación del ajuste. Mínimo 10 caracteres. |
| `btnGenerarSolicitudExceso` | `Si, generar Solicitud!` | Botón Primario Azul | Sí | Valida la presencia de archivo y comentario, procesa la actualización de la PTR, genera la Solicitud de Exceso y emite confirmación. |
| `btnCancelarSolicitud` | `Cancel` | Botón Secundario Blanco | No | Cierra el diálogo modal sin alterar la pantalla ni persistir cambios, permitiendo continuar editando las partidas. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Funciones):** La edición y reconfiguración de partidas sobre órdenes rechazadas constituye un procedimiento de mantenimiento técnico excepcional reservado exclusivamente a personal autorizado de Redes TDP (Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119] y `DESPLIEGUE_SOPORTE` [106]). Queda terminantemente prohibido el acceso a operadores de empresas colaboradoras contratas (`TERRITORIO_INGENIERIA_CONTRATAS` [127]), quienes deben limitarse a formular cotizaciones en el flujo estándar.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda modificación efectuada sobre la PTR desestimada, incluyendo el archivo de sustento adjunto, la justificación textual del gestor y el detalle comparativo de partidas previas vs modificadas, se registra de forma inmutable en la bitácora del plan de obra con sello de tiempo UTC y usuario gestor.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** La PTR a intervenir debe encontrarse en estado rechazado (`estado = '01'`) y estar asociada a un Itemplan activo de Planta Interna que no haya sido cancelado o cerrado administrativamente.
* **`RN-FIJ-015` (Segmentación PIN):** Las partidas técnicas disponibles para adición o modificación pertenecen estrictamente al catálogo especializado de Planta Interna (`idTipoPlanta = 2`), garantizando que no se incorporen partidas ajenas al ámbito técnico de la orden.
* **`RN-FIJ-016` (Obligatoriedad de Sustento en Modificaciones):** Ninguna edición de partidas sobre una PTR rechazada puede confirmarse sin el cumplimiento conjunto de dos condiciones mandatorias: (1) Carga efectiva de un archivo de sustento técnico válido en `fupEvidenciaExceso`, y (2) Redacción de un comentario justificativo no vacío en `txtComentarioExceso` con una extensión mínima de 10 caracteres. El incumplimiento de cualquiera de estos requisitos bloquea la confirmación.
* **`RN-FIJ-019` (Formulación Matemática de Costos):** Los valores monetarios computados de forma reactiva deben apegarse estrictamente a las siguientes fórmulas aritméticas:
  $$\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$$
  $$\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$$
  $$\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$$
  $$\text{TOTAL CONSOLIDADO} = \sum_{i=1}^{n} \text{TOTAL}_i$$

### 3.2 Mensajería Oficial del Sistema (SSOT Desduplicada)

* `MSG-FIJ-734`: *"Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo."* (Validación bloqueante desplegada al pulsar "Si, generar Solicitud!" si el gestor no adjuntó archivo o dejó el área de comentario vacía o con menos de 10 caracteres).
* `MSG-FIJ-704`: *"Debe completar todos los campos obligatorios del formulario"* (Validación bloqueante si una partida en la tabla inferior tiene cantidad nula, vacía o menor o igual a cero).
* `MSG-FIJ-731`: *"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."* (Notificación de bloqueo de seguridad al detectar un usuario sin el rol o scope requerido para edición de órdenes rechazadas).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Alerta informativa y cierre automático ante expiración de sesión del usuario).
* `MSG-FIJ-735`: *"Solicitud de exceso generada exitosamente con código [CÓDIGO_SOLICITUD]."* (Mensaje de éxito que confirma la persistencia de las partidas editadas y la emisión de la solicitud de exceso).

---

## 4. Flujo Operativo Funcional en Diagramas Mermaid Nativo

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor TDP en Bandeja de PTR Rechazadas"]) --> ClickEditar["Hacer clic en botón con ícono de lápiz 'Editar PTR'"]
    ClickEditar --> ValidateRbac{"¿Usuario cuenta con Permiso DB ID 103?"}
    
    ValidateRbac -->|No| BlockAccess["Bloquear acceso con alerta MSG-FIJ-731"]
    BlockAccess --> EndDenied(["🔴 Fin: Acceso Denegado"])
    
    ValidateRbac -->|Sí| OpenEdicion["Abrir pantalla EDITAR PTR: [CÓDIGO_PTR]"]
    OpenEdicion --> LoadData["Cargar catálogo superior (tblCatalogoActividades) y partidas existentes en tabla inferior (tblCotizacionPtr)"]
    
    LoadData --> UserAction{"¿Qué acción realiza el gestor?"}
    
    UserAction -->|Buscar o Paginar Catálogo| FilterCat["Escribe en txtBuscarActividad o cambia cboPaginacionCatalogo"]
    FilterCat --> LoadData
    
    UserAction -->|Seleccionar Actividad| CheckItem["Marcar casilla CHECK en fila de actividad"]
    CheckItem --> AddPartida["Incorporar actividad en tabla inferior con CANTIDAD = 1"]
    AddPartida --> RecalcLive["Recálculo reactivo de COSTO MO, COSTO MAT y TOTAL"]
    RecalcLive --> UpdateConsolidado["Actualizar sumatoria en TOTAL:S/."]
    UpdateConsolidado --> UserAction
    
    UserAction -->|Editar Cantidad| ChangeQty["Modificar valor en txtCantidadPartida"]
    ChangeQty --> RecalcLive
    
    UserAction -->|Eliminar Partida| DeleteItem["Hacer clic en botón tacho rojo btnEliminarPartida"]
    DeleteItem --> RemovePartida["Remover fila de tabla inferior"]
    RemovePartida --> UncheckCat["Desmarcar casilla CHECK en catálogo superior"]
    UncheckCat --> UpdateConsolidado
    
    UserAction -->|Pulsar Guardar| ClickGuardar["Pulsar botón azul Guardar (btnGuardarPtr)"]
    ClickGuardar --> CheckTable{"¿Tabla inferior tiene al menos 1 partida con CANTIDAD > 0?"}
    
    CheckTable -->|No| ShowErrQty["Mostrar alerta bloqueante MSG-FIJ-704"]
    ShowErrQty --> UserAction
    
    CheckTable -->|Sí| OpenModalExceso["Desplegar diálogo modal emergente SOLICITUD EXCESO"]
    OpenModalExceso --> ModalAction{"¿Acción en el modal?"}
    
    ModalAction -->|Clic en Cancel| CloseModal["Cerrar modal y regresar a pantalla de edición sin persistir"]
    CloseModal --> UserAction
    
    ModalAction -->|Clic en Si generar Solicitud| ValidateModalReq{"¿Se adjuntó archivo y comentario >= 10 caracteres?"}
    
    ValidateModalReq -->|No| ShowErrModal["Mostrar alerta bloqueante MSG-FIJ-734"]
    ShowErrModal --> OpenModalExceso
    
    ValidateModalReq -->|Sí| ProcessSave["Backend procesa actualización atómica de partidas y subida de sustento"]
    ProcessSave --> GenExceso["Generar Solicitud de Exceso con código unívoco y registrar bitácora"]
    GenExceso --> ShowSuccess["Desplegar confirmación MSG-FIJ-735 con código de solicitud"]
    ShowSuccess --> RedirectBandeja["Retornar automáticamente a la Bandeja de PTR Rechazadas"]
    RedirectBandeja --> EndSuccess(["🟢 Fin: PTR Actualizada y Exceso Encolado"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Arquitectura Reactiva en Angular 18+ (Signals y Sincronización de Grillas)

* **Sincronización Reactiva Bidireccional:** La pantalla de edición implementa una arquitectura desacoplada basada en Signals de Angular 18+ gestionada por el servicio `EdicionPtrStateService`. Las dos grillas se comunican de forma síncrona:
  * Cuando se marca la casilla `chkSeleccionActividad` en el catálogo superior, el estado reactivo inserta de inmediato un nuevo objeto en la señal de partidas activas (`partidasSignal`), poblando la tarifa unitaria base, el coeficiente de baremo y el costo del kit de materiales, inicializando la cantidad en 1.
  * Si el usuario desmarca la casilla en el catálogo o presiona el botón con ícono de tacho rojo (`btnEliminarPartida`) en la tabla inferior, la partida se purga del estado y la casilla correspondiente en la tabla superior se actualiza instantáneamente a desmarcada.
* **Filtrado Reactivo con Debounce:** El buscador `txtBuscarActividad` aplica un retardo de 300 ms mediante operadores reactivos (`debounceTime(300)`), optimizando la consulta local sobre el listado de 34 actividades técnicas sin generar bloqueos en el hilo de renderizado del navegador.
* **Control de Formulario Dinámico (`FormArray`):** La tabla inferior enlaza cada fila a un grupo de formulario reactivo (`FormGroup`) dentro de un `FormArray`. La columna `txtCantidadPartida` cuenta con validadores de enteros positivos (`Validators.min(1)` y `Validators.required`).

### 5.2 Modelo Matemático de Fórmulas y Recálculo en Tiempo Real

El motor de cómputo en cliente evalúa de forma inmediata cada pulsación de tecla sobre `txtCantidadPartida`:

1. **Cálculo de Mano de Obra (MO):**
   $$\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$$
   *Ejemplo real:* Para la actividad `AMPLIACION MDF`, con tarifa `45.77`, baremo `11` y cantidad `4`:
   $$\text{COSTO MO} = 45.77 \times 11 \times 4 = \mathbf{2,013.88}$$

2. **Cálculo de Materiales (MAT):**
   $$\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$$
   *Ejemplo real:* Para la misma actividad, con precio de kit `2828.57` y cantidad `4`:
   $$\text{COSTO MAT} = 2828.57 \times 4 = \mathbf{11,314.28}$$

3. **Total por Partida:**
   $$\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$$
   *Ejemplo real:*
   $$\text{TOTAL} = 2,013.88 + 11,314.28 = \mathbf{13,328.16}$$

4. **Consolidado General de la Orden:**
   $$\text{TOTAL:S/.} = \sum_{i=1}^{n} \text{TOTAL}_i$$
   *Ejemplo real con dos partidas:* Partida existente `TECHNICAL SITE SURVEY RESIDENCIAL` (`129.57`) más partida añadida `AMPLIACION MDF` (`13,328.16`):
   $$\text{TOTAL:S/.} = 129.57 + 13,328.16 = \mathbf{13,457.73}$$

### 5.3 Diálogo Modal "SOLICITUD EXCESO" y Garantía de Respaldo Documental

* **Fondo Bloqueante (Backdrop):** El modal se despliega centrado con un fondo oscuro semitransparente que bloquea cualquier interacción accidental sobre la pantalla de edición inferior mientras el diálogo permanezca abierto.
* **Cargador de Evidencia (`fupEvidenciaExceso`):** Admite la selección de un archivo único que no supere los 25 MB. El componente visualiza el nombre del archivo seleccionado y su tamaño formateado. Si el usuario intenta confirmar sin archivo, el cargador resalta sus bordes en color rojo de advertencia.
* **Justificación Textual (`txtComentarioExceso`):** Campo de texto multilínea que exhibe un contador dinámico de caracteres ingresados. Exige un mínimo de 10 caracteres significativos para evitar justificaciones vacías o evasivas (ej. *"ok"*, *"ajuste"*).

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Adición de Partida, Recálculo y Formalización de Exceso)
1. El gestor técnico de TDP accede a la Bandeja de PTR Rechazadas (`HU-FIJ-246`), localiza la orden `2019-25060013` y pulsa el botón "Editar PTR".
2. El sistema abre la pantalla "EDITAR PTR: 2019-25060013". La tabla inferior presenta precargada la partida existente `TECHNICAL SITE SURVEY RESIDENCIAL` con cantidad 1 y total `129.57`.
3. El gestor escribe `AMPLIACION` en el buscador `txtBuscarActividad` del catálogo superior.
4. La grilla superior filtra los registros coincidentes. El gestor ubica la actividad `AMPLIACION MDF` y marca su casilla `CHECK`.
5. La actividad se inserta de inmediato en la tabla inferior. El gestor modifica el campo `CANTIDAD` ingresando el valor `4`.
6. El sistema calcula reactivamente: `COSTO MO = 2013.88`, `COSTO MAT = 11314.28`, `TOTAL = 13328.16` y actualiza la sumatoria global a `TOTAL:S/. 13457.73`.
7. El gestor hace clic en el botón primario "Guardar".
8. El sistema valida la consistencia de las cantidades y despliega el modal interactivo "SOLICITUD EXCESO".
9. En el control `fupEvidenciaExceso`, el gestor selecciona el documento `sustento_replanteo_pin.pdf`.
10. En el área `txtComentarioExceso`, redacta: *"Ampliación de MDF por requerimiento de capacidad en sala técnica"*.
11. Presiona el botón "Si, generar Solicitud!".
12. El backend procesa atómicamente la actualización de la PTR, carga el archivo probatorio, genera la Solicitud de Exceso en base de datos y registra la auditoría inmutable en la bitácora.
13. El frontend muestra la notificación de confirmación `MSG-FIJ-735` con el identificador de la solicitud y redirige a la Bandeja de PTR Rechazadas.

### 6.2 Caso de Uso Alternativo (Eliminación de Partida Existente y Descuento en Consolidado)
1. El gestor se encuentra en la pantalla de edición y determina que la partida original `TECHNICAL SITE SURVEY RESIDENCIAL` ya no debe figurar en la orden.
2. Hace clic en el botón con ícono de tacho de basura en círculo rojo en la columna `ACCIÓN` de dicha fila.
3. La partida es eliminada de inmediato de la tabla inferior.
4. La casilla `CHECK` en el catálogo superior se desmarca automáticamente.
5. El totalizador consolidado al pie de la tabla descuenta los `129.57` de la partida eliminada en tiempo real.

### 6.3 Caso de Uso Alternativo (Cancelación desde el Modal de Exceso)
1. El gestor ha modificado las partidas y tiene abierto el modal "SOLICITUD EXCESO".
2. Decide revisar previamente otros antecedentes técnicos antes de formalizar la solicitud de exceso y pulsa el botón "Cancel".
3. El diálogo modal se cierra inmediatamente.
4. La pantalla de edición permanece activa preservando las modificaciones realizadas sin haber enviado ninguna transacción de persistencia a la base de datos.

### 6.4 Caso de Uso de Excepción (Intento de Confirmación sin Archivo o con Comentario Vacío)
1. El gestor pulsa "Guardar" y se despliega el modal "SOLICITUD EXCESO".
2. Sin seleccionar ningún archivo en `fupEvidenciaExceso` o dejando el campo de comentario vacío, presiona el botón "Si, generar Solicitud!".
3. El sistema intercepta la acción, detiene el procesamiento y muestra la notificación bloqueante `MSG-FIJ-734`.
4. El diálogo permanece abierto resaltando los campos obligatorios en rojo y no se ejecuta ninguna llamada de mutación en el backend.

### 6.5 Caso de Uso de Excepción (Bloqueo de Acceso a Contratistas EECC por Política SoD)
1. Un usuario autenticado con perfil de Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS` [127]) intenta ingresar directamente a la URL de edición de PTR rechazada.
2. El sistema evalúa sus roles y permisos en el frontend y backend.
3. Al carecer del Permiso DB ID 103 y del scope `fija:po_rechazadas:write`, el sistema bloquea inmediatamente la navegación emitiendo la alerta de seguridad `MSG-FIJ-731` y retornándolo a su consola permitida.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-247 @smoke @happy_path
Escenario: Edición conforme de partidas, recálculo automático y confirmación de Solicitud de Exceso
  Dado que el gestor técnico de TDP con scope "fija:po_rechazadas:write" accede a la pantalla "EDITAR PTR: 2019-25060013"
  Y visualiza en la tabla inferior la partida existente "TECHNICAL SITE SURVEY RESIDENCIAL" con Total "129.57"
  Cuando busca en el catálogo superior la actividad "AMPLIACION MDF" y marca su casilla CHECK
  Entonces la actividad se incorpora inmediatamente a la tabla inferior de cotización
  Cuando ingresa en el campo CANTIDAD el valor "4"
  Entonces el sistema computa reactivamente:
    * COSTO MO  = 45.77 * 11 * 4 = 2013.88
    * COSTO MAT = 2828.57 * 4    = 11314.28
    * TOTAL     = 2013.88 + 11314.28 = 13328.16
  Y actualiza la sumatoria global consolidada en "TOTAL:S/. 13457.73"
  Cuando pulsa el botón primario "Guardar"
  Entonces el sistema despliega el modal interactivo "SOLICITUD EXCESO"
  Cuando adjunta el archivo técnico "sustento_replanteo_pin.pdf" en "fupEvidenciaExceso"
  E ingresa en "txtComentarioExceso" el texto "Ampliación de MDF por requerimiento de capacidad en sala técnica"
  Y pulsa el botón "Si, generar Solicitud!"
  Entonces el backend persiste la nueva composición de partidas de la PTR
  Y genera la Solicitud de Exceso correspondiente
  Y registra la auditoría inmutable en log_planobra
  Y emite el mensaje de confirmación "MSG-FIJ-735".

@HU-FIJ-247 @negative @validation
Escenario: Bloqueo de confirmación por omisión de evidencia o comentario en el modal
  Dado que el gestor modificó las partidas y tiene abierto el modal "SOLICITUD EXCESO"
  Cuando intenta presionar "Si, generar Solicitud!" sin adjuntar archivo o con el comentario vacío
  Entonces el sistema bloquea inmediatamente el envío
  Y despliega la alerta de validación "MSG-FIJ-734"
  Y no realiza ninguna invocación de mutación al backend ni genera la solicitud de exceso.

@HU-FIJ-247 @functional @deletion
Escenario: Eliminación de partida desde la tabla inferior y recálculo automático
  Dado que la tabla inferior contiene la partida "TECHNICAL SITE SURVEY RESIDENCIAL" con total "129.57"
  Cuando el gestor hace clic en el ícono de tacho de basura en círculo rojo de dicha fila
  Entonces la partida se remueve inmediatamente de la tabla inferior
  Y la casilla CHECK correspondiente en el catálogo superior se desmarca
  Y el TOTAL consolidado se actualiza descontando el importe de la partida eliminada.

@HU-FIJ-247 @alternative @cancel
Escenario: Cancelación desde el modal de solicitud de exceso
  Dado que el gestor se encuentra en el modal "SOLICITUD EXCESO"
  Cuando pulsa el botón secundario "Cancel"
  Entonces el modal se cierra inmediatamente
  Y la pantalla de edición se mantiene activa con las partidas editadas sin persistir transacciones en base de datos.

@HU-FIJ-247 @negative @security
Escenario: Bloqueo de acceso y edición a perfiles no autorizados
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a la ruta de edición de PTR
  Cuando el sistema evalúa sus credenciales y scopes de seguridad
  Entonces bloquea el acceso con código HTTP 403 Forbidden
  Y despliega la notificación de advertencia "MSG-FIJ-731".
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Editar PTR.png`](assets/Editar%20PTR.png) | Captura de pantalla de la pantalla "EDITAR PTR: 2019-25060013" en producción. | Valida la estructura de doble tabla vinculada: Catálogo superior con buscador, paginador `5 Filas` y columnas (`ACTIVIDAD`, `BAREMO`, `COSTO KIT`, `CHECK`), Desglose inferior con partida existente `TECHNICAL SITE SURVEY RESIDENCIAL` (`PARTIDA`, `PRECIO`, `BAREMO`, `CANTIDAD`, `COSTO MO`, `PRECIO KIT`, `COSTO MAT`, `TOTAL`, botón tacho rojo en `ACCIÓN`), botón azul `Guardar` y etiqueta `TOTAL:S/. 129.57`. |
| [`assets/Sustento y comentario.png`](assets/Sustento%20y%20comentario.png) | Captura del modal interactivo "SOLICITUD EXCESO" superpuesto tras agregar la partida `AMPLIACION MDF`. | Valida la adición reactiva de partida con `CANTIDAD = 4`, recálculo a `TOTAL:S/. 13457.73`, despliegue del modal bloqueante "SOLICITUD EXCESO", cargador de evidencia `SUBIR EVIDENCIA EXCESO`, caja de texto multilínea `Ingresar Comentario...` y botones operativos `Si, generar Solicitud!` y `Cancel`. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores e Historias Previas:**
  * [bandeja_po_rechazadas_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md): Flujo macro de mantenimiento y auditoría de PTRs rechazadas en Planta Interna (`FL-FIJ-RT-BANDEJARECHAZADOS`).
  * `HU-FIJ-246`: Consulta y filtrado multicriterio de órdenes desestimadas en la Bandeja de PTR Rechazadas.
* **Flujos Sucesores e Historias Hijas:**
  * `HU-FIJ-248`: Disparo automático de Solicitud de Exceso y compuerta lógica de salvaguarda anti-orfandad en obras cerradas (`Terminado`, `En Certificación`, `Certificado`).
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo maestro de actores, roles RBAC y scopes JWT OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Requerimiento formalizado con base en evidencias de producción (`Editar PTR.png` y `Sustento y comentario.png`), matriz de controles UI estructurada con nomenclatura oficial Java/.NET, catálogo de 34 actividades y fórmulas de cálculo de Mano de Obra y Materiales conciliadas con tarifas contractuales.
* **DoD Funcional:** 5 escenarios BDD Gherkin especificados cubriendo happy path, recálculo en tiempo real, eliminación de partidas, validación bloqueante de sustento/comentario y seguridad RBAC SoD, wireframes conceptuales Markdown validados, diagramas Mermaid con sintaxis Poka-Yoke y suite documental completa generada en `05_historias/HU-FIJ-247/` con estado `Generated`.
