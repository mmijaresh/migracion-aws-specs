---
id: "HU-FIJ-247"
title: "Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJARECHAZADOS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-246"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandejaRechazados"
  permission_db_id: 103
  endpoint: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php::editarPtr"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-247`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Estado:** Borrador Funcional Nuclear Homologado  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-247` (✅ Entregado)
* **Título de la Historia:** Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Mantenimiento y Edición de PTR Rechazada (`/bandejaRechazados` -> Pantalla `EDITAR PTR: [CÓDIGO_PTR]`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos autorizados con Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder desde la Bandeja de PTR Rechazadas a la pantalla operativa "EDITAR PTR: [CÓDIGO_PTR]", visualizar el catálogo superior de actividades y la tabla inferior con las partidas preexistentes de la orden, seleccionar nuevas actividades mediante casillas CHECK, eliminar partidas improcedentes mediante el ícono de tacho, modificar las cantidades en tiempo real recalculando automáticamente los montos de Mano de Obra (MO), Materiales (MAT) y Total acumulado según precios y baremos contractuales, y al pulsar "Guardar", desplegar el modal "SOLICITUD EXCESO" para adjuntar obligatoriamente el archivo probatorio de sustento y registrar el comentario técnico justificativo antes de confirmar la actualización, (✅ Entregado)
* **Valor / Beneficio (Para):** Reajustar técnicamente la composición y volumetría presupuestal de la orden desestimada garantizando la exactitud tarifaria, el estricto respaldo documental de la modificación y la formalización automática de la Solicitud de Exceso para su oportuna tramitación financiera. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:po_rechazadas:write`): Gestor titular de mantenimiento correctivo de redes.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue de Red Fija.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo y de auditoría técnica.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): Acceso estrictamente denegado (`RN-GLO-001`). Las contratas no participan en la reconfiguración excepcional de órdenes rechazadas.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po_rechazadas:write` (asociado a Permiso DB ID `103`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Los campos editables de cantidad, casillas CHECK, botones de eliminación y el modal de solicitud de exceso solo se habilitan para usuarios con el scope `fija:po_rechazadas:write`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/ptr/{ptr}/partidas` protegido mediante `@PreAuthorize("hasAuthority('fija:po_rechazadas:write')")`. Valida la presencia de multipart con archivo de sustento y texto de justificación no vacío (`RN-FIJ-016`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Dentro del ciclo de vida de Planta Interna (`planta_interna.md`), cuando una Petición de Trabajo (PTR / PO) es rechazada durante su dictamen técnico o financiero, el gestor TDP utiliza esta pantalla para reestructurar las partidas cotizadas fuera del flujo regular de alta.
* **Paso previo en la operación:** El gestor localiza la PTR rechazada en la grilla de `/bandejaRechazados` (`HU-FIJ-246`) y pulsa el botón con ícono de lápiz (`btnEditarPtr`).
* **Paso posterior en la operación:** Tras confirmar la Solicitud de Exceso en el modal, el backend persiste las modificaciones y encola la solicitud en la Bandeja de Excesos (`HU-FIJ-248`).
* **Premisas de Estado:** La orden debe encontrarse en estado rechazado (`estado = '01'`) y pertenecer a un Itemplan activo en etapas previas al cierre de obra.
* 🚫 **Fuera de Alcance:**  
  * La compuerta lógica de bloqueo anti-orfandad para obras en estados avanzados (`Terminado`, `En Certificación`, `Certificado`) y el procesamiento transaccional del exceso en el subsistema de certificación (gobernado en `HU-FIJ-248`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`txt`, `cbo`, `tbl`, `lbl`, `chk`, `btn`, `mdl`, `fup`, `spn`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las pruebas funcionales de producción (`assets/Editar PTR.png` y `assets/Sustento y comentario.png`).

### 3.1 Disposición Visual de la Pantalla "EDITAR PTR" (Wireframe Conceptual Markdown)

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

### 3.2 Disposición Visual del Modal Emergente "SOLICITUD EXCESO" (Wireframe Conceptual Markdown)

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

---

### 3.3 Matriz Exhaustiva de Campos y Catálogo de Componentes UI

#### Zona A: Tabla Superior - Catálogo de Actividades Disponibles

| Identificador UI | Cabecera / Control | Tipo de Control | Comportamiento y Regla de Interacción |
|---|---|---|---|
| `txtBuscarActividad` | `Buscar registros...` | Cuadro de Texto | Búsqueda reactiva en tiempo real sobre la descripción de actividades del catálogo. |
| `cboPaginacionCatalogo` | `5 Filas` | Desplegable (`cbo`) | Paginador fijo configurable (por defecto `5 Filas`). Opciones: 5, 10, 20. |
| `btnImprimirCatalogo` | Ícono Impresora | Botón de Acción | Imprime el catálogo filtrado. |
| `btnFullscreenCatalogo` | Ícono Pantalla Completa | Botón de Acción | Maximiza el área del catálogo. |
| `btnExportarCatalogo` | Ícono Descarga | Botón de Acción | Exporta la relación a Excel / CSV. |
| `tblCatalogoActividades` | Catálogo de Actividades | Grilla DataTable | Tabla superior con las 34 actividades autorizadas de Planta Interna. |
| `lblColActividadDesc` | `ACTIVIDAD` | Texto Descriptivo | Nombre detallado de la tarea técnica (ej. `ADECUACIONES INDOOR`, `AMPLIACION MDF`). |
| `lblColBaremoCatalogo` | `BAREMO` | Numérico Entero/Dec. | Coeficiente de baremo asignado a la actividad según complejidad técnica (ej. `7`, `11`, `5`). |
| `lblColCostoKit` | `COSTO KIT` | Moneda Decimal | Costo base del kit de materiales asignado en tarifario (ej. `300.00`, `0`, `2828.57`). |
| `chkSeleccionActividad` | `CHECK` | Casilla de Verificación | Al marcarse, traslada la actividad a la tabla inferior inicializando `CANTIDAD = 1`. Al desmarcarse, retira la partida y recalcula. |

#### Zona B: Tabla Inferior - Desglose de Cotización de la PTR

| Identificador UI | Cabecera Oficial | Tipo de Control | Editable | Función Operativa y Regla de Cálculo |
|---|---|---|:---:|---|
| `tblCotizacionPtr` | Desglose Cotización | Grilla DataTable | No | Tabla inferior que lista las partidas incorporadas para la PTR en curso. |
| `lblColPartidaNombre` | `PARTIDA` | Texto | No | Nombre de la actividad seleccionada (ej. `TECHNICAL SITE SURVEY RESIDENCIAL`, `AMPLIACION MDF`). |
| `lblColPrecioBase` | `PRECIO` | Moneda Decimal | No | Tarifa unitaria base pactada en el contrato (ej. `45.77`). |
| `lblColBaremoPartida` | `BAREMO` | Numérico Decimal | No | Coeficiente de baremo transferido desde la actividad (ej. `3`, `11`). |
| `txtCantidadPartida` | `CANTIDAD` | Input Numérico (`txt`) | **Sí** | Metrado o unidades requeridas (ej. `1`, `4`). Al escribir, dispara recálculo reactivo de MO, MAT y TOTAL. |
| `lblColCostoMoPartida` | `COSTO MO` | Moneda Decimal | No | Monto calculado de Mano de Obra: $\text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$. (Ej. $45.77 \times 11 \times 4 = 2,013.88$). |
| `lblColPrecioKitPartida`| `PRECIO KIT` | Moneda Decimal | No | Precio base del kit de materiales asociado (ej. `0`, `2828.57`). |
| `lblColCostoMatPartida` | `COSTO MAT` | Moneda Decimal | No | Monto calculado de Materiales: $\text{PRECIO KIT} \times \text{CANTIDAD}$. (Ej. $2828.57 \times 4 = 11,314.28$). |
| `lblColTotalPartida` | `TOTAL` | Moneda Decimal | No | Importe total de la partida: $\text{COSTO MO} + \text{COSTO MAT}$. (Ej. $2,013.88 + 11,314.28 = 13,328.16$). |
| `btnEliminarPartida` | `ACCIÓN` (Tacho Rojo) | Botón de Ícono (`btn`) | **Sí** | Ícono de tacho de basura en círculo naranja/rojo `(🗑)`. Remueve la fila, desmarca el CHECK en catálogo y recalcula el consolidado. |

#### Zona C: Fila de Cierre al Pie

| Identificador UI | Control / Etiqueta | Tipo de Control | Comportamiento y Efecto Operativo |
|---|---|---|---|
| `btnGuardarPtr` | Botón `Guardar` | Botón Primario Azul | Al hacer clic, valida que la tabla tenga al menos una partida y abre el modal emergente `mdlSolicitudExceso`. |
| `lblTotalConsolidado` | `TOTAL:S/. [Importe]` | Etiqueta Numérica | Sumatoria automática de la columna `TOTAL` de todas las partidas añadidas (ej. `TOTAL:S/. 13457.73`). |

#### Zona D: Modal Emergente "SOLICITUD EXCESO" (`mdlSolicitudExceso`)

| Identificador UI | Elemento / Control | Tipo de Control | ¿Oblig.? | Función Operativa y Comportamiento |
|---|---|---|:---:|---|
| `mdlSolicitudExceso` | Contenedor Modal | Diálogo Modal | Sí | Ventana emergente centrada con backdrop bloqueante y cabecera con ícono `(!)`. |
| `lblTituloModalExceso` | `SOLICITUD EXCESO` | Etiqueta de Título | Sí | Título centrado del diálogo modal. |
| `fupEvidenciaExceso` | `SUBIR EVIDENCIA EXCESO` | Cargador de Archivos | **Sí** | **Campo estrictamente obligatorio (`RN-FIJ-016`).** Permite seleccionar el archivo de sustento técnico (PDF, XLSX, ZIP, imagen, etc.). |
| `txtComentarioExceso` | Placeholder: `Ingresar Comentario...` | Área de Texto | **Sí** | **Campo estrictamente obligatorio (`RN-FIJ-016`).** Justificación textual detallada del motivo de modificación de la PTR. Mínimo 10 caracteres. |
| `btnGenerarSolicitudExceso` | `Si, generar Solicitud!` | Botón Primario Azul | Sí | Confirma los cambios, persiste las partidas modificadas, genera la Solicitud de Exceso en base de datos (`HU-FIJ-248`) y registra la auditoría en `log_planobra`. |
| `btnCancelarSolicitud` | `Cancel` | Botón Secundario Blanco | No | Cierra el modal sin guardar modificaciones ni disparar excesos, regresando a la pantalla de edición. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Edición exclusiva para personal técnico autorizado de Redes TDP (Permiso DB 103). Prohibición tajante a contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El archivo de sustento y el comentario justificativo se registran de forma inmutable en `log_planobra`. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La PTR debe pertenecer a un Itemplan activo de Red Fija en Planta Interna. | Integridad de Datos |
| `RN-FIJ-015` | Segmentación PIN | Las partidas intervenidas pertenecen exclusivamente al catálogo de Planta Interna (`idTipoPlanta = 2`). | Dominio Técnico |
| `RN-FIJ-016` | Obligatoriedad de Sustento en Modificaciones | Ninguna reconfiguración de partidas puede guardarse sin adjuntar archivo de sustento y redactar un comentario justificativo. | Validación Bloqueante |
| `RN-FIJ-019` | Formulación Matemática de Costos | Los cómputos reactivos deben respetar estrictamente las fórmulas homologadas de MO, MAT y TOTAL consolidado. | Consistencia Matemática |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-734`: `"Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo."` (Intento de confirmar modal sin archivo o con comentario vacío).
  * `MSG-FIJ-704`: `"Debe completar todos los campos obligatorios del formulario"` (Cantidades en cero o inválidas en la tabla inferior).
  * `MSG-FIJ-731`: `"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."` (Intento de acceso por perfil no autorizado).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token de autenticación).
* **Mensajes Informativos y de Éxito:**
  * `MSG-FIJ-735`: `"Solicitud de exceso generada exitosamente con código [CÓDIGO_SOLICITUD]."` (Confirmación tras guardado con exceso).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Interacción Dinámica entre Tablas (Catálogo Superior vs Desglose Inferior):**
  * *Función Operativa:* Permitir la selección reactiva de actividades técnicas y su incorporación inmediata a la propuesta de cotización de la PTR.
  * *Evento / Acción Disparadora:* Evento `change` en la casilla `chkSeleccionActividad` del catálogo superior o clic en `btnEliminarPartida` de la tabla inferior.
  * *Reglas Asociadas:* Al marcar un CHECK, la actividad se agrega a la tabla inferior con `CANTIDAD = 1`, calculando automáticamente sus costos base. Al desmarcar o pulsar el tacho de basura, la fila se remueve y su total se descuenta del consolidado.

* **Fórmulas Matemáticas de Cómputo en Tiempo Real (Idénticas a `HU-FIJ-245`):**
  Al ingresar o modificar cualquier valor en el control `txtCantidadPartida`, el sistema ejecuta instantáneamente:
  $$\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$$
  $$\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$$
  $$\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$$
  $$\text{TOTAL:S/.} = \sum \text{TOTAL}$$

* **Modal "SOLICITUD EXCESO" y Salvaguarda de Persistencia:**
  * *Función Operativa:* Recabar formalmente los requisitos obligatorios de sustento documental y justificación textual antes de imputar un incremento de costo.
  * *Evento / Acción Disparadora:* Clic en `btnGuardarPtr` en la pantalla principal -> Despliega `mdlSolicitudExceso`.
  * *Validación y Reglas Asociadas:* El botón `btnGenerarSolicitudExceso` exige obligatoriamente un archivo válido en `fupEvidenciaExceso` y un texto en `txtComentarioExceso` (`RN-FIJ-016`). Si se omiten, emite la alerta `MSG-FIJ-734`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Pantalla completa reactiva con cabecera de título, dos componentes `mat-table` enlazados mediante Angular Signals y diálogo modal `MatDialog` para la Solicitud de Exceso.
* **Manejo de Estado Reactivo:** Un servicio de estado `EdicionPtrStateService` mantiene la señal de partidas activas (`partidasSignal`). Cada mutación de cantidad o inclusión computa automáticamente el `totalGeneralSignal`.
* **Flujo de Interacción:**
  1. El gestor TDP ingresa a la pantalla de edición desde la bandeja (`HU-FIJ-246`).
  2. La tabla inferior carga las partidas existentes de la PTR (ej. `TECHNICAL SITE SURVEY RESIDENCIAL`).
  3. El usuario busca actividades en el catálogo superior (ej. `AMPLIACION MDF`) y marca su casilla CHECK.
  4. La actividad se inserta en la tabla inferior; el gestor ingresa la cantidad `4`.
  5. El sistema computa: MO = `2013.88`, MAT = `11314.28`, Total Partida = `13328.16` y Total General = `13457.73`.
  6. El gestor pulsa "Guardar"; se abre el modal "SOLICITUD EXCESO".
  7. Adjunta la evidencia técnica en `fupEvidenciaExceso` e ingresa el comentario en `txtComentarioExceso`.
  8. Presiona "Si, generar Solicitud!"; el backend persiste la orden modificada, genera la Solicitud de Exceso (`HU-FIJ-248`), registra la bitácora y redirige a `/bandejaRechazados`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-247 @smoke @happy_path
Escenario: Edición conforme de partidas, recálculo automático y confirmación de Solicitud de Exceso
  Dado que el gestor TDP accede a la pantalla "EDITAR PTR: 2019-25060013"
  Y visualiza en la tabla inferior la partida existente "TECHNICAL SITE SURVEY RESIDENCIAL" con Total "129.57"
  Cuando busca en el catálogo superior la actividad "AMPLIACION MDF" y marca su casilla CHECK
  Entonces la actividad se agrega a la tabla inferior
  Cuando ingresa en el campo CANTIDAD el valor "4"
  Entonces el sistema computa COSTO MO en "2013.88" (45.77 * 11 * 4)
  Y computa COSTO MAT en "11314.28" (2828.57 * 4)
  Y actualiza el TOTAL de la partida en "13328.16"
  Y actualiza el TOTAL consolidado en "TOTAL:S/. 13457.73"
  Cuando pulsa el botón "Guardar"
  Entonces el sistema despliega el modal "SOLICITUD EXCESO"
  Cuando adjunta el archivo técnico "sustento_replanteo_pin.pdf" en "fupEvidenciaExceso"
  E ingresa en "txtComentarioExceso" el texto "Ampliación de MDF por requerimiento de capacidad en sala técnica"
  Y pulsa "Si, generar Solicitud!"
  Entonces el backend persiste la nueva composición de la PTR
  Y genera la Solicitud de Exceso correspondiente
  Y registra la auditoría inmutable en log_planobra.

@HU-FIJ-247 @negative @validation
Escenario: Bloqueo de confirmación por omisión de evidencia o comentario en el modal
  Dado que el gestor modificó las partidas y tiene abierto el modal "SOLICITUD EXCESO"
  Cuando intenta presionar "Si, generar Solicitud!" sin adjuntar archivo o con el comentario vacío
  Entonces el sistema bloquea el envío y emite la alerta "MSG-FIJ-734"
  Y no realiza ninguna llamada de mutación al backend ni genera la solicitud de exceso.

@HU-FIJ-247 @functional @deletion
Escenario: Eliminación de partida desde la tabla inferior y recálculo automático
  Dado que la tabla inferior contiene la partida "TECHNICAL SITE SURVEY RESIDENCIAL"
  Cuando el gestor hace clic en el ícono de tacho de basura en círculo rojo de dicha fila
  Entonces la partida se remueve inmediatamente de la tabla inferior
  Y la casilla CHECK correspondiente en el catálogo superior se desmarca
  Y el TOTAL consolidado se actualiza restando el importe de la partida eliminada.

@HU-FIJ-247 @alternative @cancel
Escenario: Cancelación desde el modal de exceso
  Dado que el gestor se encuentra en el modal "SOLICITUD EXCESO"
  Cuando pulsa el botón "Cancel"
  Entonces el modal se cierra inmediatamente
  Y la pantalla de edición se mantiene activa con las partidas editadas sin persistir cambios en base de datos.
```

---

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Editar PTR.png`](assets/Editar%20PTR.png) | Captura de pantalla de la pantalla "EDITAR PTR: 2019-25060013" en producción. | Valida la estructura de dos tablas vinculadas: Catálogo superior (`ACTIVIDAD`, `BAREMO`, `COSTO KIT`, `CHECK`), Desglose inferior (`PARTIDA`, `PRECIO`, `BAREMO`, `CANTIDAD`, `COSTO MO`, `PRECIO KIT`, `COSTO MAT`, `TOTAL`, `ACCIÓN`), botón `Guardar` y etiqueta `TOTAL:S/. 129.57`. |
| [`assets/Sustento y comentario.png`](assets/Sustento%20y%20comentario.png) | Captura del modal interactivo "SOLICITUD EXCESO" superpuesto tras agregar partida `AMPLIACION MDF`. | Valida la adición reactiva de partida con `CANTIDAD = 4`, recálculo a `TOTAL:S/. 13457.73`, despliegue del modal "SOLICITUD EXCESO", cargador de evidencia `SUBIR EVIDENCIA EXCESO`, caja de texto `Ingresar Comentario...` y botones `Si, generar Solicitud!` y `Cancel`. |
