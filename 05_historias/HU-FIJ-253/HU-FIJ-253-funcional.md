---
id: "HU-FIJ-253"
title: "Especificación Funcional: Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-252"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-11-11"
---

# HU-FIJ-253 -- Especificación Funcional: Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Aseguramiento de Calidad (QA).  
> **Módulo:** HubLean -> Planta Interna -> Bandeja de Validación PIN (`/bandejaValidacion`)  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION` ([bandeja_validacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md))  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Planta Interna)  
> **Estado de Entrega:** `Generated`  
> **Última Actualización:** 2026-11-09  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil técnico de supervisión y calidad autorizado con Permiso DB ID 99,
* **Quiero:** Disponer en la columna ACCIÓN de la grilla de validación de dos botones interactivos de inspección:
  1. **Botón de Ícono de Dólar ("$"):** Para desplegar el modal "AUDITORÍA DE PARTIDAS PTR" (erradicando totalmente en el diseño To-Be la confusa palabra legacy "EDITAR"), revisar el resumen de la orden y pulsar "Ver Partidas" para auditar en modo estrictamente de solo lectura la tabla analítica "PTRs Asociadas" (con las columnas de cantidad inicial y cantidad final destacadas con fondo amarillo sólido).
  2. **Botón de Ícono de Carpeta:** Para desplegar el modal "Evidencias" y descargar directamente en mi equipo local los archivos técnicos de respaldo (informes de reflectometría óptica, pruebas de enlace y panel fotográfico de instalación) asociados a la estación técnica PIN,
* **Para:** Constatar la conformidad física y económica de las labores ejecutadas en sala técnica, fiscalizar las variaciones de metrado preliquidadas frente a lo cotizado inicialmente, y respaldar documentalmente la viabilidad de la liquidación antes de dictaminar la obra, eliminando rótulos equívocos que sugieran edición transaccional.

---

## 2. Contexto Operativo y Alcance de Negocio

La validación de una obra preliquidada en Planta Interna (`FL-FIJ-RT-BANDEJAVALIDACION`) constituye el Hito 9.7 del ciclo de vida de despliegue de Red Fija. Este hito es determinante puesto que su dictamen favorable compromete recursos presupuestales corporativos y activa de forma automática las solicitudes de Edición y Certificación de Órdenes de Compra (OC) ante SAP ERP.

Conforme a la regla de negocio `RN-FIJ-019`, el gestor técnico de Integratel está obligado a fiscalizar analíticamente las variaciones cuantitativas de obra y comprobar la existencia de los protocolos de prueba antes de dictaminar la aprobación o rechazo del expediente.

### 2.1 Posicionamiento en el Flujo Operativo de Planta Interna

```text
[Hito 9.6: Preliquidación EECC]
             |
             v
[HU-FIJ-252: Consulta de Obras Pre-Liquidadas en Grilla (/bandejaValidacion)]
             |
             v
[HU-FIJ-253: Auditoría Técnica de Partidas ($) y Descarga de Evidencias (Carpeta)] <--- ALCANCE ACTUAL
             |
             +-----------------------------------+
             |                                   |
             v                                   v
[HU-FIJ-254 (A): Aprobación (Check)]   [HU-FIJ-254 (B): Rechazo (Tacho)]
```

### 2.2 Delimitación del Alcance (Dentro vs Fuera de Alcance)

* **Dentro del Alcance:**
  * Apertura reactiva del modal `mdlConsultaPtr` al accionar el botón de ícono "$" en la columna ACCIÓN de la grilla de validación.
  * Visualización del resumen de la orden (código de PTR y monto total liquidado) con botón de acción `btnVerPartidas` rotulado "Ver Partidas" (eliminando la palabra legacy "editar").
  * Despliegue de la tabla analítica `tblPartidasAsociadas` con sus 9 columnas de auditoría técnica y económica.
  * Resaltado visual en fondo amarillo sólido de las columnas `CANTIDAD INICIAL` y `CANTIDAD FINAL` para contrastar variaciones de metrado de manera inmediata.
  * Comportamiento estrictamente de solo lectura en todos los campos, sin mutación alguna de datos.
  * Apertura reactiva del modal `mdlEvidencias` al accionar el botón de ícono de carpeta.
  * Despliegue de la tabla de 3 columnas (`NRO`, `ESTACION`, `EVIDENCIA`) con enlaces interactivos para la descarga segura de archivos técnicos y registro fotográfico.
  * Restricción estricta de acceso y segregación de funciones (SoD): uso exclusivo para perfiles TDP autorizados con Permiso DB ID 99; bloqueo absoluto para contratas EECC.
* **Fuera del Alcance:**
  * Modificación, recotización o edición de partidas, precios o metrados en base de datos.
  * Dictamen resolutivo de validación (Aprobación mediante Check o Rechazo mediante Tacho de Basura), responsabilidad exclusiva de `HU-FIJ-254`.
  * Filtro y búsqueda superior de la grilla principal de validación, responsabilidad de `HU-FIJ-252`.

### 2.3 Perfiles de Usuario y Segregación de Funciones (SoD)

* **Perfiles Técnicos Autorizados de Integratel / TDP (Permiso DB ID 99):**
  * `DESPLIEGUE_REDES_GESTOR` (ID 110)
  * `DESPLIEGUE_REDES_JEFE` (ID 119)
  * `TERRITORIO_INGENIERIA_GESTOR` (ID 145)
  * `CALIDAD_BUCLE_GESTOR` (ID 154)
  * `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID 156)
  * `CALIDAD_SBEFLM_GESTOR` (ID 155)
  * `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID 157)
  * `CALIDAD_JEFE` (ID 158)
  * `DESPLIEGUE_SOPORTE` (ID 106)
  * `TI_SOPORTE` (ID 149)
* **Perfiles Bloqueados (SoD):** Empresas Colaboradoras / Contratas EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_REDES_CONTRATAS` [107]). Quien liquida en campo no puede auditar ni aprobar su propia liquidación.

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz de usuario implementa el estándar corporativo de nomenclatura de controles (`btn`, `mdl`, `lbl`, `tbl`, `bdg`, `lnk`, `spn`). Los controles se organizan en dos subsecciones operativas claramente delimitadas, correspondientes a cada uno de los dos botones de inspección de la grilla.

---

### 3.1 Subsección A: Botón de Ícono "$" -- Modal "AUDITORÍA DE PARTIDAS PTR"

> **Directiva Poka-Yoke Crítica To-Be (Erradicación Total del Término "EDITAR"):**  
> En el sistema legacy (observable en las capturas de pantalla de producción `Modal Cotización (1).png` y `Modal Cotización (2).png`), la ventana emergente expone en su cabecera el rótulo "EDITAR PTR" y un botón de color rojo rotulado "editar".  
> En la arquitectura To-Be **desaparece por completo la palabra "EDITAR"**. La cabecera se titula obligatoriamente **`AUDITORÍA DE PARTIDAS PTR`** y el botón de acción se titula **`Ver Partidas`**.  
> Esta modificación responde a una exigencia funcional inquebrantable: la operación es **100% de consulta y auditoría pasiva**. No existe posibilidad de editar ni alterar valores en esta etapa del proceso. Mantener el término "EDITAR" induce al gestor a errores de interpretación operativa.

| Identificador Control | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `btnAuditarPartidas` | Botón de Ícono ("$") | Botón de Acción en Grilla | Sí | Ubicado en la columna ACCIÓN de la grilla principal. Dispara `onClick`. | Abre el diálogo modal `mdlConsultaPtr` transmitiendo el código de Itemplan y código de PTR seleccionados. |
| `mdlConsultaPtr` | Cabecera: `AUDITORÍA DE PARTIDAS PTR` | Diálogo Modal Emergente | Sí | Contenedor principal de la auditoría de partidas. En sistema legacy figuraba como "EDITAR PTR". | Modal reactivo bloqueante. Erradica totalmente el término "EDITAR" en todas sus vistas. |
| `btnCerrarModalPartidas` | Ícono "x" | Botón de Cierre | Sí | Ubicado en la esquina superior derecha de la cabecera del modal. Dispara `onClick`. | Cierra la ventana emergente y regresa a la grilla principal sin modificar ningún dato. |
| `lblCodigoPtr` | `PTR` | Etiqueta de Texto | Sí | Columna 1 del modal resumen: código unívoco de la orden de trabajo (ej: `2026-2131300004`). | Texto plano de solo lectura en tipografía monospace. |
| `lblTotalLiquidado` | `TOTAL` | Etiqueta Decimal (PEN) | Sí | Columna 2 del modal resumen: importe total preliquidado de la orden (ej: `2,112.30`). | Formato numérico monetario con separador de miles y dos decimales. Solo lectura. |
| `btnVerPartidas` | Etiqueta To-Be: `Ver Partidas` | Botón de Acción | Sí | Botón de acción en la columna ACCIÓN del modal resumen. Dispara `onClick`. | **Transformación To-Be:** Reemplaza al botón rojo legacy "editar". Al accionarlo, despliega la tabla analítica `tblPartidasAsociadas` en modo estrictamente de solo lectura. |
| `tblPartidasAsociadas` | Subtítulo: `PTRs Asociadas` | Grilla DataTable | Sí | Despliegue analítico pormenorizado de las partidas de la orden (9 columnas). | Grilla interactiva con desplazamiento horizontal (scroll) y celdas numéricas de solo lectura. |
| `lblActividad` | `ACTIVIDAD` | Etiqueta de Texto | Sí | Columna 1 de la tabla analítica: descripción técnica de la partida homologada (ej: `TECHNICAL SITE SURVEY (TSS) ACCESO...`). | Solo lectura. Muestra la denominación completa del catálogo de partidas de Red Fija. |
| `lblPrecio` | `PRECIO` | Decimal Moneda (PEN) | Sí | Columna 2 de la tabla analítica: tarifa unitaria oficial de mano de obra (ej: `46.94`). | Solo lectura formateado con dos decimales. |
| `lblBaremo` | `BAREMO` | Numérico Decimal | Sí | Columna 3 de la tabla analítica: factor multiplicador de baremo técnico (ej: `5`, `10`). | Solo lectura con precisión entera o decimal según baremo oficial. |
| `bdgCantidadInicial` | `CANTIDAD INICIAL` | Insignia Resaltada | Sí | Columna 4 de la tabla analítica: metrado aprobado originalmente en la cotización (ej: `1`, `4`). | **Resaltado Visual Obligatorio:** Fondo amarillo sólido (`#FFCC00`) con texto en alto contraste para rápida identificación del metrado cotizado. |
| `bdgCantidadFinal` | `CANTIDAD FINAL` | Insignia Resaltada | Sí | Columna 5 de la tabla analítica: metrado efectivamente ejecutado y reportado por la contrata (ej: `1`, `4`). | **Resaltado Visual Obligatorio:** Fondo amarillo sólido (`#FFCC00`) con texto en alto contraste para cotejo inmediato contra la cantidad inicial. |
| `lblCostoMo` | `COSTO MO` | Decimal Moneda (PEN) | Sí | Columna 6 de la tabla analítica: importe valorizado de mano de obra (ej: `234.70`, `1,877.60`). | Computado según fórmula algorítmica: Costo MO = Precio * Baremo * Cantidad Final. Solo lectura. |
| `lblPrecioKit` | `PRECIO KIT` | Decimal Moneda (PEN) | Sí | Columna 7 de la tabla analítica: costo del kit de materiales asignado a la partida (ej: `0.00`). | Solo lectura con dos decimales. |
| `lblCostoMat` | `COSTO MAT` | Decimal Moneda (PEN) | Sí | Columna 8 de la tabla analítica: importe valorizado de materiales (ej: `0.00`). | Computado según fórmula algorítmica: Costo Mat = Precio Kit * Cantidad Final. Solo lectura. |
| `lblTotalPartida` | `TOTAL` | Decimal Moneda (PEN) | Sí | Columna 9 de la tabla analítica: importe consolidado de la partida (ej: `234.70`, `1,877.60`). | Computado según fórmula algorítmica: Total = Costo MO + Costo Mat. Solo lectura. |
| `btnAceptarPartidas` | Botón `Aceptar` | Botón de Acción | Sí | Ubicado al pie de la tabla `tblPartidasAsociadas`. Dispara `onClick`. | Cierra la vista analítica de partidas y retorna a la grilla de validación sin alterar ningún dato en base de datos. |

---

### 3.2 Subsección B: Botón de Ícono de Carpeta -- Modal "Evidencias"

> **Propósito Operativo:** Facilitar al gestor técnico de Integratel el acceso y descarga directa a los documentos de respaldo (informes de reflectometría óptica OTDR, protocolos de pruebas de enlace, perfiles de instalación y registro fotográfico de salas técnicas) incorporados por la empresa colaboradora durante la etapa de preliquidación técnica.

| Identificador Control | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `btnVerEvidencias` | Botón de Ícono (Carpeta) | Botón de Acción en Grilla | Sí | Ubicado en la columna ACCIÓN de la grilla de validación. Dispara `onClick`. | Abre el diálogo modal `mdlEvidencias` enviando el código de Itemplan correspondiente. |
| `mdlEvidencias` | Cabecera: `Evidencias` | Diálogo Modal Emergente | Sí | Contenedor principal de consulta y descarga de expedientes técnicos. | Diálogo modal centrado con fondo atenuado bloqueante. Despliega la relación de entregables de Planta Interna. |
| `btnCerrarModalEvidencias` | Ícono "x" | Botón de Cierre | Sí | Ubicado en la esquina superior derecha del diálogo modal. Dispara `onClick`. | Cierra la ventana emergente `mdlEvidencias` y restituye el foco a la grilla de validación. |
| `tblEvidenciasEntregables` | Grilla de Evidencias | Grilla DataTable | Sí | Despliegue estructurado en 3 columnas de solo lectura (`NRO`, `ESTACION`, `EVIDENCIA`). | Lista interactiva de los archivos adjuntos cargados por la EECC para la estación PIN. |
| `lblNroEvidencia` | `NRO` | Numérico Entero | Sí | Columna 1 de la grilla: correlativo secuencial del entregable (ej: `1`, `2`). | Solo lectura. Identificador ordinal de la evidencia dentro del expediente. |
| `lblEstacionEvidencia` | `ESTACION` | Etiqueta de Texto | Sí | Columna 2 de la grilla: estación técnica asociada al trabajo físico (ej: `PIN`). | Solo lectura. Confirma el ámbito técnico de Planta Interna de los archivos. |
| `lnkDescargarEvidencia` | Enlaces: `Descargar Evidencia N` | Enlace Hipertextual | Sí | Columna 3 de la grilla: enlace interactivo de descarga. Dispara `onClick`. | Solicita al servicio de almacenamiento seguro la descarga directa del archivo técnico (PDF, ZIP, JPG) al dispositivo local del gestor. |
| `spnCargaEvidencias` | Spinner de Progreso | Indicador de Actividad | No | Se activa durante la resolución de la descarga. | Muestra retroalimentación visual de espera mientras se procesa la solicitud de descarga. |

---

## 4. Detalle y Wireframes Conceptuales de los Componentes UI To-Be

### 4.1 Wireframe: Modal Inicial de Resumen de PTR (Al pulsar el botón "$")

```text
+---------------------------------------------------------------------------------------------------+
| AUDITORÍA DE PARTIDAS PTR                                                                     [x] |
| (En diseño To-Be se elimina formalmente el título legacy "EDITAR PTR")                            |
+---------------------------------------------------------------------------------------------------+
|                                                                                                   |
|  +---------------------------+-------------------------------+----------------------------------+ |
|  | PTR                       | TOTAL                         | ACCIÓN                           | |
|  +---------------------------+-------------------------------+----------------------------------+ |
|  | 2026-2131300004           | 2,112.30                      | [ Ver Partidas ]                 | |
|  |                           |                               | (To-Be: reemplaza botón "editar")| |
|  +---------------------------+-------------------------------+----------------------------------+ |
|                                                                                                   |
+---------------------------------------------------------------------------------------------------+
```

### 4.2 Wireframe: Desglose Analítico "PTRs Asociadas" (Al pulsar "Ver Partidas")

```text
+---------------------------------------------------------------------------------------------------------------------------------------+
| AUDITORÍA DE PARTIDAS PTR                                                                                                         [x] |
|                                                                                                                                       |
| PTRs Asociadas                                                                                                                        |
| +--------------------------------------+--------+--------+-----------------+---------------+----------+----------+-----------+--------+ |
| | ACTIVIDAD                            | PRECIO | BAREMO | CANTIDAD INICIAL| CANTIDAD FINAL| COSTO MO |PRECIO KIT| COSTO MAT | TOTAL  | |
| |                                      |        |        | [FONDO AMARILLO]| [FONDO AMAR.] |          |          |           |        | |
| +--------------------------------------+--------+--------+-----------------+---------------+----------+----------+-----------+--------+ |
| | TECHNICAL SITE SURVEY (TSS) ACCESO...|  46.94 |      5 |        1        |       1       |   234.70 |        0 |      0.00 | 234.70 | |
| | Migración de cableado coaxial x SITE |  46.94 |     10 |        4        |       4       | 1,877.60 |        0 |      0.00 |1,877.60| |
| +--------------------------------------+--------+--------+-----------------+---------------+----------+----------+-----------+--------+ |
| [ < ]  ======================== Barra de Desplazamiento Horizontal (Scroll) ================================================== [ > ] |
|                                                                                                                                       |
|                                                                                                                   [ Aceptar / Volver ]|
+---------------------------------------------------------------------------------------------------------------------------------------+
```

### 4.3 Wireframe: Modal de Evidencias Técnicas (Al pulsar el botón de Carpeta)

```text
+---------------------------------------------------------------------------------------------------+
| Evidencias                                                                                    [x] |
+---------------------------------------------------------------------------------------------------+
|                                                                                                   |
|  +-------+-----------------------+--------------------------------------------------------------+ |
|  | NRO   | ESTACION              | EVIDENCIA                                                    | |
|  +-------+-----------------------+--------------------------------------------------------------+ |
|  | 1     | PIN                   | [Descargar Evidencia 1] (Informe de Reflectometría y Enlaces)| |
|  |       |                       | [Descargar Evidencia 1] (Panel Fotográfico de Instalación)   | |
|  +-------+-----------------------+--------------------------------------------------------------+ |
|                                                                                                   |
+---------------------------------------------------------------------------------------------------+
```

---

## 5. Reglas de Negocio Oficiales y Validación Algorítmica

### `RN-GLO-001`: Control de Acceso RBAC y Segregación de Funciones (SoD)
* **Condición de Negocio:** El acceso a la inspección de partidas y evidencias está restringido de forma exclusiva a los 10 perfiles técnicos autorizados de Telefónica / Integratel que cuenten con el Permiso DB ID `99` (`Bandeja Validación PIN`).
* **Segregación SoD:** Las empresas colaboradoras (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS` [127] y `DESPLIEGUE_REDES_CONTRATAS` [107]) tienen el acceso bloqueado de manera absoluta.
* **Excepción:** Si un usuario no autorizado intenta invocar las acciones, el sistema bloquea la operación y despliega el mensaje de seguridad `MSG-FIJ-754`.

### `RN-GLO-002`: Integridad y Trazabilidad Transaccional
* **Condición de Negocio:** Toda acción de apertura de los modales de auditoría y cada descarga efectiva de archivos de evidencia técnica debe registrarse en la bitácora de auditoría pasiva del sistema, asociando el identificador del gestor, estampa de tiempo, Itemplan y código de la orden inspeccionada.

### `RN-FIJ-001`: Validación de Itemplan y Estado Operativo
* **Condición de Negocio:** Las órdenes y evidencias objeto de consulta deben corresponder a obras cuyo estado operativo en el sistema sea estrictamente `Pre Liquidado`. Si el expediente no se encuentra en dicho estado, no se desplegará en la bandeja ni admitirá acciones de validación (`MSG-FIJ-751`).

### `RN-FIJ-011`: Flujo Directo de Planta Interna PIN
* **Condición de Negocio:** La auditoría aplica exclusivamente a órdenes y entregables ejecutados en salas técnicas, nodos y centrales telefónicas de Red Fija, los cuales no requieren licencias municipales para su culminación.

### `RN-FIJ-015`: Segmentación Estricta de Planta Interna
* **Condición de Negocio:** Las actividades, partidas y entregables pertenecen unívocamente al segmento técnico de Planta Interna (`idTipoPlanta = 2`), garantizando que no se mezclen baremos ni conceptos tarifarios de Planta Externa ni Obras Públicas.

### `RN-FIJ-017`: Carácter Informativo Pasivo y Erradicación del Rótulo "EDITAR" (Poka-Yoke de UI)
* **Condición de Negocio:** En el diseño To-Be se suprime de forma total y definitiva la palabra "EDITAR" tanto del encabezado del modal (`AUDITORÍA DE PARTIDAS PTR`) como de la etiqueta del botón de acción (`Ver Partidas`).
* **Justificación de Negocio:** La funcionalidad es **estrictamente de consulta y fiscalización pasiva**. No ejecuta mutaciones, inserciones ni actualizaciones en base de datos. Mantener la palabra "EDITAR" induce al gestor a creer equívocamente que puede modificar costos o metrados preliquidados en esta etapa.

### `RN-FIJ-019`: Auditoría Obligatoria de Metrados y Sustentos
* **Condición de Negocio:** La verificación de las variaciones de metrado (`CANTIDAD INICIAL` cotizada vs `CANTIDAD FINAL` preliquidada) mediante las columnas resaltadas en amarillo y la corroboración documental de las pruebas reflectométricas constituyen requisitos normativos previos e indispensables antes de que el gestor emita el dictamen de validación de obra (`HU-FIJ-254`).

---

## 6. Flujo Operativo Funcional

El siguiente diagrama detalla la interacción paso a paso del Gestor de Integratel al realizar la auditoría técnica de partidas y la descarga de evidencias documentales:

```mermaid
flowchart TD
    inicio(["🟢 Inicio: Gestor TDP en Bandeja de Validación (/bandejaValidacion)"]) --> grilla["📋 Visualiza Obra Pre-Liquidada en Grilla de Validación"]
    
    grilla --> seleccion{"¿Qué componente de inspección acciona el Gestor?"}

    seleccion -->|"1. Botón de Ícono '$' (Auditoría de Partidas)"| clic_dolar["💵 Clic en botón '$' de la columna ACCIÓN"]
    clic_dolar --> abrir_modal_ptr["🖥️ Despliega modal 'AUDITORÍA DE PARTIDAS PTR' (Sin palabra EDITAR)"]
    abrir_modal_ptr --> muestra_resumen["📊 Muestra tabla resumen: PTR, TOTAL y botón 'Ver Partidas'"]
    muestra_resumen --> clic_ver_partidas["🖱️ Gestor pulsa botón 'Ver Partidas'"]
    clic_ver_partidas --> carga_tabla_partidas["📈 Despliega tabla analítica 'PTRs Asociadas' (9 columnas)"]
    carga_tabla_partidas --> cotejo_metrados["🔍 Inspección visual: CANTIDAD INICIAL vs CANTIDAD FINAL (Resaltadas en Amarillo)"]
    cotejo_metrados --> verifica_costos["💰 Verificación de Costo MO, Precio Kit, Costo Mat y Total"]
    verifica_costos --> clic_aceptar_ptr["🚪 Clic en botón 'Aceptar'"]
    clic_aceptar_ptr --> fin_ptr["↩️ Retorno a la grilla principal de validación"]

    seleccion -->|"2. Botón de Ícono Carpeta (Evidencias)"| clic_carpeta["📁 Clic en botón de Carpeta de la columna ACCIÓN"]
    clic_carpeta --> abrir_modal_evid["🖥️ Despliega modal 'Evidencias'"]
    abrir_modal_evid --> lista_archivos["📄 Muestra grilla de 3 columnas: NRO, ESTACION (PIN) y enlaces de descarga"]
    lista_archivos --> clic_descarga["📥 Gestor pulsa enlace 'Descargar Evidencia N'"]
    clic_descarga --> valida_archivo{"¿Archivo disponible en almacenamiento seguro?"}
    valida_archivo -->|"SÍ"| descarga_exitosa["💾 Descarga automática de informe OTDR / panel fotográfico en equipo local"]
    valida_archivo -->|"NO"| alerta_error["⚠️ Despliega notificación toast: 'MSG-FIJ-725: Archivo no disponible'"]
    descarga_exitosa --> cerrar_modal_evid["🚪 Clic en botón 'x' para cerrar modal"]
    alerta_error --> cerrar_modal_evid
    cerrar_modal_evid --> fin_evid["↩️ Retorno a la grilla principal de validación"]

    fin_ptr --> habilitado_dictamen{"¿Auditoría técnica y documental completada conforme a RN-FIJ-019?"}
    fin_evid --> habilitado_dictamen
    habilitado_dictamen -->|"SÍ"| listo_dictamen["🏁 Gestor habilitado para dictaminar obra: Aprobar (Check) o Rechazar (Tacho) (HU-FIJ-254)"]
    habilitado_dictamen -->|"NO"| fin_proceso(["🔴 Fin de la sesión de inspección"])
    listo_dictamen --> fin_proceso
```

---

## 7. Escenarios Operativos y Experiencia de Usuario To-Be (Angular 18+)

### 7.1 Manejo de Estado Reactivo y Modales No Mutantes
* La interfaz implementa modales bloqueantes mediante el componente de diálogo reactivo de Angular Material, garantizando que el fondo de la pantalla permanezca atenuado e inactivo mientras se audita la información.
* Ambos modales (`mdlConsultaPtr` y `mdlEvidencias`) operan exclusivamente en modo de lectura. Los formularios no instancian controles editables ni emiten eventos que puedan mutar el estado de los datos en el servidor.
* La tabla `tblPartidasAsociadas` dispone de una barra de desplazamiento horizontal fluida que permite visualizar las 9 columnas técnicas sin desbordamientos de pantalla en resoluciones de escritorio estándar (1366x768 píxeles o superior).

### 7.2 Flujo Operativo Paso a Paso del Gestor TDP

1. **Ubicación del Expediente:** El gestor localiza la obra preliquidada en la Bandeja de Validación PIN (`HU-FIJ-252`).
2. **Fiscalización de Metrados y Partidas:**
   * Hace clic en el botón de ícono de dólar ("$") de la fila seleccionada.
   * Se abre el modal `AUDITORÍA DE PARTIDAS PTR` mostrando el identificador de PTR y el importe total liquidado.
   * El gestor presiona el botón "Ver Partidas".
   * La interfaz despliega la tabla analítica "PTRs Asociadas" con sus 9 columnas de detalle.
   * El gestor enfoca su atención en las celdas de fondo amarillo sólido (`CANTIDAD INICIAL` vs `CANTIDAD FINAL`), identificando de inmediato si la contrata preliquidó metrados idénticos a los cotizados o si existió variación física en sitio.
   * Concluye la revisión y presiona el botón "Aceptar" para cerrar el modal y regresar a la bandeja.
3. **Inspección de Sustentos Documentales:**
   * Hace clic en el botón de ícono de carpeta de la misma fila.
   * Se abre el modal `Evidencias` listando los entregables de la estación `PIN`.
   * El gestor pulsa los enlaces "Descargar Evidencia 1" para obtener y abrir en su equipo los informes de reflectometría óptica (trazas OTDR y pérdidas de inserción) y el registro fotográfico de la sala de transmisión.
   * Una vez constatada la calidad documental, cierra el modal pulsando la "x".
4. **Habilitación para Dictamen:** Con ambas verificaciones concluidas, el gestor cuenta con los elementos técnicos y financieros necesarios para dictaminar la obra (`HU-FIJ-254`).

---

## 8. Criterios de Aceptación (Gherkin BDD Exhaustivo)

```gherkin
@HU-FIJ-253 @smoke @partidas_audit
Escenario: Auditoría visual de partidas en modal sin término EDITAR (Solo Lectura)
  Dado que el gestor de Integratel con scope "fija:validacion_pin:read" visualiza una obra en estado "Pre Liquidado"
  Cuando hace clic en el ícono de dólar "$" de la columna ACCIÓN
  Entonces el sistema abre el diálogo modal "mdlConsultaPtr" con el título "AUDITORÍA DE PARTIDAS PTR"
  Y la interfaz no renderiza la palabra "EDITAR" ni en el título ni en ningún botón de acción
  Y visualiza el código de PTR "2026-2131300004" y el monto total liquidado "2,112.30"
  Y al presionar el botón de acción "Ver Partidas" despliega la tabla "PTRs Asociadas"
  Y las columnas "CANTIDAD INICIAL" y "CANTIDAD FINAL" se presentan destacadas con fondo amarillo sólido
  Y todos los campos de precios, baremos y cantidades permanecen en modo estrictamente de solo lectura sin posibilidad de mutación
  Y al hacer clic en "btnAceptarPartidas" el diálogo se cierra retornando a la grilla de validación.

@HU-FIJ-253 @happy_path @evidencias_download
Escenario: Consulta y descarga conforme de archivos de evidencia técnica
  Dado que el gestor pulsa el ícono de carpeta en la columna ACCIÓN de la grilla
  Cuando se despliega el diálogo modal "mdlEvidencias" con título "Evidencias"
  Entonces visualiza la tabla estructurada en 3 columnas: "NRO", "ESTACION" y "EVIDENCIA"
  Y la columna ESTACION muestra el identificador "PIN"
  Y la columna EVIDENCIA expone enlaces interactivos "Descargar Evidencia 1"
  Y al hacer clic en un enlace de descarga, el sistema genera la URL segura y descarga el archivo técnico al equipo local.

@HU-FIJ-253 @negative @missing_evidence
Escenario: Alerta visual ante archivo de evidencia técnica no disponible en repositorio
  Dado que el gestor hace clic en un enlace de descarga de evidencia cuyo archivo físico no existe en el almacenamiento
  Cuando el servidor responde HTTP 404 Not Found
  Entonces el frontend captura el error y despliega la notificación toast "MSG-FIJ-725"
  Y el diálogo modal "mdlEvidencias" permanece abierto permitiendo al usuario intentar la descarga de otros entregables.
```

---

## 9. Evidencias Visuales y Trazabilidad de Assets

Las evidencias visuales que sustentan el comportamiento y diseño funcional de la historia se encuentran almacenadas localmente en la subcarpeta `assets/` de la presente historia:

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados y Correlación To-Be |
| :--- | :--- | :--- |
| [`assets/Modal Cotización (1).png`](assets/Modal%20Cotizaci%C3%B3n%20(1).png) | Captura de pantalla real del sistema en producción mostrando la ventana emergente que se abre al presionar el botón "$" en la grilla de validación. | Valida la cabecera del modal (con título legacy `EDITAR PTR` que se transforma en `AUDITORÍA DE PARTIDAS PTR` en To-Be), botón de cierre "x", y tabla resumen de 3 columnas: `PTR` (`2026-2131300004`), `TOTAL` (`2,112.30`) y botón de acción en `ACCIÓN` (rotulado legacy `editar` que se transforma en `Ver Partidas` en To-Be). |
| [`assets/Modal Cotización (2).png`](assets/Modal%20Cotizaci%C3%B3n%20(2).png) | Captura de pantalla real del sistema en producción mostrando la tabla detallada "PTRs Asociadas" tras presionar la acción de ver partidas. | Valida las 9 columnas de auditoría: `ACTIVIDAD`, `PRECIO` (`46.94`), `BAREMO` (`5`, `10`), el **resaltado visual con fondo amarillo sólido** de `CANTIDAD INICIAL` (`1`, `4`) y `CANTIDAD FINAL` (`1`, `4`), `COSTO MO` (`234.70`, `1,877.60`), `PRECIO KIT` (`0`), `COSTO MAT` (`0.00`) y `TOTAL` (`234.70`, `1,877.60`), así como el scroll horizontal y la ausencia total de campos de edición. |
| [`assets/Evidencia.png`](assets/Evidencia.png) | Captura de pantalla real del sistema en producción mostrando la ventana emergente de entregables tras presionar el botón de carpeta. | Valida la cabecera con título centrado `Evidencias`, botón de cierre "x", y grilla de 3 columnas: `NRO` (`1`), `ESTACION` (`PIN`) y `EVIDENCIA` (enlaces interactivos de descarga directa `Descargar Evidencia 1`). |

---

## 10. Dependencias, Trazabilidad y Quality Gates Funcionales

### 10.1 Matriz de Trazabilidad y Dependencias de Historias

| Tipo de Dependencia | Código de Historia / Flujo | Descripción del Vínculo Funcional |
| :--- | :--- | :--- |
| **Prerrequisito Inmediato** | `HU-FIJ-252` | Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en la Bandeja de Validación PIN. Provee la grilla base y la columna ACCIÓN con los botones de acción. |
| **Flujo Origen SSOT** | `FL-FIJ-RT-BANDEJAVALIDACION` | Flujo Oficial de Bandeja de Validación de Planta Interna PIN ([bandeja_validacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md)). |
| **Historia Sucesora** | `HU-FIJ-254` | Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC (Aprobación vs Rechazo). Requiere la previa auditoría satisfactoria de metrados y sustentos (`RN-FIJ-019`). |
| **Dependencia Transversal** | Dominio `usuarios` | Catálogo de perfiles y roles RBAC para la validación del Permiso DB ID `99` y evaluación de claims de seguridad. |

### 10.2 Quality Gate Funcional (Criterios de Aceptación para Integratel)

* [x] **Cero tags HTML en Markdown:** El documento utiliza exclusivamente sintaxis Markdown pura sin etiquetas HTML ni estilos CSS embebidos.
* [x] **Frontera Funcional Respetada:** No se mencionan entidades de base de datos relacional (tablas, columnas, JPA, DDL).
* [x] **Poka-Yoke de Erradicación del Término "EDITAR":** La especificación To-Be prohíbe de forma explícita el uso del vocablo "EDITAR" en cabeceras y botones de la opción "$", reemplazándolo por términos de estricta consulta y auditoría pasiva.
* [x] **Resaltado Visual Obligatorio:** Se define de forma mandatoria el resaltado en fondo amarillo de las columnas `CANTIDAD INICIAL` y `CANTIDAD FINAL`.
* [x] **Trazabilidad de Evidencias:** Los tres archivos de captura real de producción se encuentran debidamente referenciados y copiados en la subcarpeta `assets/`.
