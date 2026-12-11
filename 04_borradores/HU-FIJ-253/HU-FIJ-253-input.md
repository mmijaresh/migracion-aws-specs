---
id: "HU-FIJ-253"
title: "Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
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
legacy_reference:
  route: "/bandejaValidacion"
  permission_db_id: 99
  endpoint: "controllers/cf_plantaInterna/C_bandeja_validacion.php::getDetallePartidasVal"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-253`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION`  
> **Estado:** Borrador Funcional Nuclear Homologado  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-253` (✅ Entregado)
* **Título de la Historia:** Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Validación PIN (`/bandejaValidacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_GESTOR` [145], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `CALIDAD_JEFE` [158], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Disponer en la columna ACCIÓN de la grilla de validación de dos botones de inspección especializados:
  1. **Botón de Ícono de Dólar ("$"):** Para abrir el modal "AUDITORÍA DE PARTIDAS PTR" (erradicando la confusa palabra legacy "EDITAR" en el To-Be), visualizar el resumen de la orden y pulsar "Ver Partidas" para auditar en modo estrictamente de solo lectura la tabla analítica "PTRs Asociadas" (con las columnas de cantidad inicial y cantidad final destacadas con fondo amarillo).
  2. **Botón de Ícono de Carpeta:** Para abrir el modal "Evidencias" y descargar directamente los archivos técnicos de respaldo (protocolos de reflectometría, pruebas de enlace y panel fotográfico) asociados a la estación PIN, (✅ Entregado)
* **Valor / Beneficio (Para):** Constatar la conformidad física y económica de las labores ejecutadas en sala técnica, fiscalizar las variaciones de metrado preliquidadas frente a lo cotizado inicialmente, y respaldar documentalmente la viabilidad de la liquidación antes de dictaminar la obra, eliminando rótulos equívocos que sugieran edición transaccional. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * Perfiles técnicos de supervisión y calidad TDP con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` (ID `110`), `DESPLIEGUE_REDES_JEFE` (ID `119`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_JEFE` (ID `158`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`).
  * 🚫 **Perfiles Bloqueados (SoD):** Contratas EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_REDES_CONTRATAS` [107]).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validacion_pin:read` (Permiso DB ID `99`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Los botones interactivos de auditoría ("$" y carpeta) están condicionados a la presencia del scope y directiva `*hasPermission="'fija:validacion_pin:read'"`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/planta-interna/validaciones/{itemplan}/partidas` y `GET /api/v1/fija/planta-interna/validaciones/{itemplan}/evidencias` asegurados con `@PreAuthorize("hasAuthority('fija:validacion_pin:read')")`. Ambas consultas son transaccionalmente de solo lectura (`@Transactional(readOnly = true)`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La validación de una obra preliquidada en Planta Interna (`bandeja_validacion_pin.md`) compromete recursos presupuestales para las solicitudes de Edición y Certificación de OC ante SAP. Conforme a `RN-FIJ-019`, el gestor debe fiscalizar analíticamente los metrados finales preliquidados y corroborar la existencia de pruebas reflectométricas y fotografías de la instalación física antes de resolver el dictamen.
* **Paso previo en la operación:** El gestor localiza la obra preliquidada en la grilla principal (`HU-FIJ-252`).
* **Paso posterior en la operación:** Una vez auditadas las partidas y descargadas las evidencias, el gestor procede a emitir el dictamen resolutivo de validación: Aprobación o Rechazo (`HU-FIJ-254`).
* **Premisas de Estado:** La obra debe encontrarse en estado `Pre Liquidado`.
* 🚫 **Fuera de Alcance:**
  * La mutación, alteración o inserción de partidas en base de datos. La operación es 100% de solo lectura y auditoría.
  * La emisión del dictamen resolutivo de aprobación ("Check") o rechazo ("Tacho"), atendida exclusivamente en `HU-FIJ-254`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`btn`, `mdl`, `lbl`, `tbl`, `bdg`, `lnk`, `spn`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las capturas del sistema en producción (`assets/Modal Cotización (1).png`, `assets/Modal Cotización (2).png` y `assets/Evidencia.png`).

---

### 3.1 Botón de Ícono "$" — Auditoría y Consulta de Partidas de PTR (Sin Término "EDITAR" en To-Be)

> **Directiva Poka-Yoke Crítica de Experiencia de Usuario (To-Be):**  
> * **Erradicación de la Palabra "EDITAR":** En el sistema legado (As-Is visible en `Modal Cotización (1).png` y `Modal Cotización (2).png`), la ventana emergente muestra en su cabecera el título `"EDITAR PTR"` y un botón rojo rotulado `"editar"`.  
> * **Comportamiento To-Be Homologado:** En la arquitectura To-Be **DEBE DESAPARECER TOTALMENTE la palabra "EDITAR"**, renombrándose el título de la cabecera a **`AUDITORÍA DE PARTIDAS PTR`** (o `CONSULTA DE PTR`) y la etiqueta del botón de acción a **`Ver Partidas`** o **`Consultar`**.  
> * **Justificación de Negocio:** La funcionalidad es **estrictamente de consulta pasiva y auditoría técnica/financiera**. No genera ningún movimiento, mutación ni cambio en las tablas de base de datos. Mantener la palabra "EDITAR" genera una confusión operativa inadmisible en el gestor de Integratel, induciéndolo a creer falsamente que puede alterar valores en esta etapa cuando la obra ya se encuentra preliquidada.

#### 3.1.1 Disposición Visual y Wireframes Conceptuales (Markdown ASCII)

##### Paso 1: Modal Resumen de Selección de PTR (Al pulsar "$" en la grilla principal)

```text
+---------------------------------------------------------------------------------------------------+
| [x]                                                                   AUDITORÍA DE PARTIDAS PTR   |
|                                                                       (As-Is legado: 'EDITAR PTR')|
+---------------------------------------------------------------------------------------------------+
| +-------------------------+---------------------------------+-----------------------------------+ |
| | PTR                     | TOTAL                           | ACCIÓN                            | |
| +-------------------------+---------------------------------+-----------------------------------+ |
| | 2026-2131300004         | 2,112.30                        | [ Ver Partidas ]                  | |
| |                         |                                 | (As-Is legado botón rojo: 'editar') |
| +-------------------------+---------------------------------+-----------------------------------+ |
+---------------------------------------------------------------------------------------------------+
```

##### Paso 2: Desglose Analítico "PTRs Asociadas" (Al pulsar "Ver Partidas")

```text
+---------------------------------------------------------------------------------------------------------------------------------------+
| [x]                                                                                                       AUDITORÍA DE PARTIDAS PTR   |
|                                                                                                           (As-Is legado: 'EDITAR PTR')|
| PTRs Asociadas                                                                                                                        |
| +--------------------------------------+--------+--------+-----------------+---------------+----------+----------+-----------+--------+ |
| | ACTIVIDAD                            | PRECIO | BAREMO | CANTIDAD INICIAL| CANTIDAD FINAL| COSTO MO |PRECIO KIT| COSTO MAT | TOTAL  | |
| |                                      |        |        | [FONDO AMARILLO]| [FONDO AMAR.] |          |          |           |        | |
| +--------------------------------------+--------+--------+-----------------+---------------+----------+----------+-----------+--------+ |
| | TECHNICAL SITE SURVEY (TSS) ACCESO...|  46.94 |      5 |        1        |       1       |   234.70 |        0 |      0.00 | 234.70 | |
| | Migración de cableado coaxial x SITE |  46.94 |     10 |        4        |       4       | 1,877.60 |        0 |      0.00 |1,877.60| |
| +--------------------------------------+--------+--------+-----------------+---------------+----------+----------+-----------+--------+ |
| [ < ]  ======================== Barra de Desplazamiento Horizontal (Scroll) ================================================== [ > ] |
|                                                                                                                   [ Aceptar / Volver ]|
+---------------------------------------------------------------------------------------------------------------------------------------+
```

#### 3.1.2 Matriz de Campos y Catálogo de Componentes UI (Botón "$")

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnAuditarPartidas` | Botón de Ícono ("$") | Botón de Acción en Grilla | Sí | Ubicado en la columna ACCIÓN de la grilla de validación. Dispara `onClick`. | Abre el diálogo modal `mdlConsultaPtr` pasando como parámetro el Itemplan y código de PTR seleccionados. |
| `mdlConsultaPtr` | Cabecera: `AUDITORÍA DE PARTIDAS PTR` | Diálogo Modal Emergente | Sí | Contenedor principal de la auditoría de partidas. En As-Is rotulado `EDITAR PTR`. | Modal reactivo bloqueante `MatDialog`. En To-Be erradica el término "EDITAR" para garantizar transparencia operativa. |
| `btnCerrarModalPartidas` | Ícono "x" | Botón de Cierre | Sí | Ubicado en la esquina superior izquierda del modal. Dispara `onClick`. | Cierra la ventana emergente y retorna el foco a la grilla principal sin ejecutar modificaciones. |
| `lblCodigoPtr` | `PTR` | Etiqueta de Texto | Sí | Columna 1 del modal resumen: código unívoco de la orden (ej. `2026-2131300004`). | Solo lectura en texto plano. Identificador de la Petición de Trabajo preliquidada. |
| `lblTotalLiquidado` | `TOTAL` | Decimal Moneda (PEN) | Sí | Columna 2 del modal resumen: importe acumulado liquidado de la orden (ej. `2,112.30`). | Solo lectura formateado con separador de miles y 2 decimales. |
| `btnVerPartidas` | Etiqueta To-Be: `Ver Partidas` (As-Is: `editar`) | Botón de Acción | Sí | Botón de acción en la columna ACCIÓN del modal resumen. Dispara `onClick`. | **Transformación To-Be:** Reemplaza la etiqueta "editar" por "Ver Partidas". Despliega la tabla analítica `tblPartidasAsociadas` en modo estrictamente de solo lectura. |
| `tblPartidasAsociadas` | Subtítulo: `PTRs Asociadas` | Grilla DataTable | Sí | Despliegue analítico de las partidas que conforman la orden preliquidada (9 columnas). | Grilla con scroll horizontal y celdas numéricas de solo lectura formateadas bajo pipes monetarios. |
| `lblActividad` | `ACTIVIDAD` | Etiqueta de Texto | Sí | Columna 1 de la tabla analítica: descripción técnica de la partida (ej. `TECHNICAL SITE SURVEY (TSS)...`). | Solo lectura. Descripción normalizada del catálogo de partidas de Red Fija. |
| `lblPrecio` | `PRECIO` | Decimal Moneda (PEN) | Sí | Columna 2 de la tabla analítica: tarifa base unitaria de la actividad (ej. `46.94`). | Solo lectura con 2 decimales. |
| `lblBaremo` | `BAREMO` | Numérico Decimal | Sí | Columna 3 de la tabla analítica: factor multiplicador del baremo técnico (ej. `5`, `10`). | Solo lectura con precisión entera/decimal. |
| `bdgCantidadInicial` | `CANTIDAD INICIAL` | Insignia Resaltada | Sí | Columna 4 de la tabla analítica: volumen de trabajo aprobado originalmente en la cotización (ej. `1`, `4`). | **Resaltado Visual Obligatorio:** Fondo amarillo sólido (`#FFCC00`) para cotejo visual inmediato de metrados cotizados. |
| `bdgCantidadFinal` | `CANTIDAD FINAL` | Insignia Resaltada | Sí | Columna 5 de la tabla analítica: volumen de trabajo efectivamente ejecutado y reportado por la contrata (ej. `1`, `4`). | **Resaltado Visual Obligatorio:** Fondo amarillo sólido (`#FFCC00`). Permite detectar incrementos o decrementos de obra en campo. |
| `lblCostoMo` | `COSTO MO` | Decimal Moneda (PEN) | Sí | Columna 6 de la tabla analítica: importe valorizado de mano de obra (ej. `234.70`, `1,877.60`). | Computado según fórmula: $\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD FINAL}$. Solo lectura. |
| `lblPrecioKit` | `PRECIO KIT` | Decimal Moneda (PEN) | Sí | Columna 7 de la tabla analítica: tarifa base del kit de materiales asignado a la partida (ej. `0.00`). | Solo lectura con 2 decimales. |
| `lblCostoMat` | `COSTO MAT` | Decimal Moneda (PEN) | Sí | Columna 8 de la tabla analítica: importe valorizado de materiales (ej. `0.00`). | Computado según fórmula: $\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD FINAL}$. Solo lectura. |
| `lblTotalPartida` | `TOTAL` | Decimal Moneda (PEN) | Sí | Columna 9 de la tabla analítica: importe consolidado por partida (ej. `234.70`, `1,877.60`). | Computado según fórmula: $\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$. Solo lectura. |
| `btnAceptarPartidas` | Botón `Aceptar` | Botón de Acción | Sí | Botón de confirmación y cierre al pie de la tabla de partidas. Dispara `onClick`. | Cierra la vista detallada de partidas y regresa a la grilla de validación sin efectuar mutaciones en BD. |

---

### 3.2 Botón de Ícono de Carpeta — Inspección y Descarga de Evidencias Técnicas

> **Propósito Operativo:** Permitir al gestor de Integratel auditar y descargar directamente en su equipo local los documentos de respaldo (informes de reflectometría óptica, pruebas de enlace, perfiles de instalación y registro fotográfico) que la empresa colaboradora cargó durante la preliquidación técnica de la estación PIN.

#### 3.2.1 Disposición Visual y Wireframe Conceptual (Markdown ASCII)

```text
+---------------------------------------------------------------------------------------------------+
|                                            Evidencias                                         [x] |
+---------------------------------------------------------------------------------------------------+
| +-------+-----------------------+---------------------------------------------------------------+ |
| | NRO   | ESTACION              | EVIDENCIA                                                     | |
| +-------+-----------------------+---------------------------------------------------------------+ |
| | 1     | PIN                   | [Descargar Evidencia 1] (Informe de Reflectometría y Enlaces) | |
| |       |                       | [Descargar Evidencia 1] (Panel Fotográfico de Instalación)    | |
| +-------+-----------------------+---------------------------------------------------------------+ |
+---------------------------------------------------------------------------------------------------+
```

#### 3.2.2 Matriz de Campos y Catálogo de Componentes UI (Botón Carpeta)

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnVerEvidencias` | Botón de Ícono (Carpeta) | Botón de Acción en Grilla | Sí | Ubicado en la columna ACCIÓN de la grilla de validación. Dispara `onClick`. | Abre el diálogo modal emergente `mdlEvidencias` enviando el identificador unívoco de obra. |
| `mdlEvidencias` | Cabecera: `Evidencias` | Diálogo Modal Emergente | Sí | Contenedor principal para la visualización y descarga de expedientes técnicos. | Diálogo modal centrado con fondo bloqueante y tabla de archivos asociados a la estación técnica. |
| `btnCerrarModalEvidencias` | Ícono "x" | Botón de Cierre | Sí | Ubicado en la esquina superior derecha de la cabecera. Dispara `onClick`. | Cierra `mdlEvidencias` y retorna el control a la grilla de validación. |
| `tblEvidenciasEntregables` | Grilla de Evidencias | Grilla DataTable | Sí | Tabla estructurada en 3 columnas de solo lectura (`NRO`, `ESTACION`, `EVIDENCIA`). | Despliega la relación de archivos adjuntados por la contrata durante el hito de preliquidación. |
| `lblNroEvidencia` | `NRO` | Numérico Entero | Sí | Columna 1: número correlativo del entregable técnico (ej. `1`). | Solo lectura. Identificador ordinal dentro del expediente de la obra. |
| `lblEstacionEvidencia` | `ESTACION` | Etiqueta de Texto | Sí | Columna 2: estación técnica de ejecución física (ej. `PIN` - Planta Interna). | Solo lectura. Confirma el ámbito técnico de los entregables auditados. |
| `lnkDescargarEvidencia` | Enlaces: `Descargar Evidencia N` | Enlace Hipertextual Interactivo | Sí | Columna 3: enlaces de descarga directa de archivos. Dispara `onClick`. | Solicita al backend la URL prefirmada y segura (AWS S3) para la descarga local del archivo técnico (PDF, ZIP, JPG). |
| `spnCargaEvidencias` | Spinner de Progreso | Spinner UI | No | Indicador visual de espera durante la compilación o descarga del archivo. | Se activa mientras el microservicio genera el enlace de descarga segura. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Roles | Auditoría reservada exclusivamente a perfiles técnicos TDP autorizados con Permiso DB ID 99. Acceso bloqueado a contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda apertura de modales y descarga de archivos de sustento queda registrada en los logs de auditoría pasiva. | Trazabilidad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Las órdenes y evidencias consultadas deben pertenecer a obras en estado `Pre Liquidado`. | Integridad de Datos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | La auditoría comprende peticiones de trabajo y entregables ejecutados en salas técnicas y centrales de Red Fija. | Dominio Operativo |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Las partidas y entregables pertenecen unívocamente al ámbito técnico de Planta Interna (`idTipoPlanta = 2`). | Integridad de Segmento |
| `RN-FIJ-017` | Carácter Estrictamente Informativo y Erradicación del Rótulo "EDITAR" | **Poka-Yoke de Interfaz:** En el diseño To-Be, se elimina formalmente la palabra "EDITAR" del título del modal y de las etiquetas de acción. La opción es **estrictamente de consulta y fiscalización pasiva**, garantizando neutralidad transaccional (cero modificaciones en BD) para evitar confusión en los auditores. | Poka-Yoke de Interfaz |
| `RN-FIJ-019` | Auditoría Obligatoria de Metrados y Sustentos | La revisión de las variaciones de metrado (`CANTIDAD INICIAL` vs `CANTIDAD FINAL`) y la verificación documental de evidencias son requisitos previos y obligatorios antes de dictaminar la obra. | Calidad y Gobernanza |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Acceso:**
  * `MSG-FIJ-754`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Falta de permiso DB 99).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad de token JWT).
* **Mensajes de Consulta y Descarga:**
  * `MSG-FIJ-725`: `"El archivo de evidencia técnica no se encuentra disponible para descarga."` (Archivo no localizado en el repositorio documental).
  * `MSG-FIJ-755`: `"Partidas de la orden recuperadas satisfactoriamente para auditoría."` (Carga conforme de datos).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **Botón de Ícono "$" y Diálogo `mdlConsultaPtr` (Auditoría de Partidas):**
  * *Función Operativa:* Permitir la fiscalización financiera granular de la orden preliquidada sin permitir alteraciones.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono "$" en la grilla principal.
  * *Validación y Reglas Asociadas:*
    1. Despliega la cabecera con el título To-Be `AUDITORÍA DE PARTIDAS PTR` (eliminando la palabra legacy "EDITAR").
    2. Muestra el código de la PTR y el total preliquidado.
    3. Al pulsar el botón `btnVerPartidas` (renombrado desde el legacy "editar"), abre la tabla `tblPartidasAsociadas` en modo estrictamente de solo lectura.
    4. Las columnas `CANTIDAD INICIAL` y `CANTIDAD FINAL` se resaltan con fondo amarillo (`#FFCC00`) para evidenciar ajustes de metrado ejecutados en campo.
  * *Feedback Visual al Usuario:* Diálogo limpio, modal bloqueante, tipografía monospace para códigos y números alineados a la derecha.

* **Botón de Ícono de Carpeta y Diálogo `mdlEvidencias` (Descarga de Evidencias):**
  * *Función Operativa:* Acceder al repositorio de informes reflectométricos, protocolos de enlace y registro fotográfico.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de carpeta en la grilla principal.
  * *Validación y Reglas Asociadas:* Despliega la tabla con las 3 columnas reglamentarias (`NRO`, `ESTACION`, `EVIDENCIA`). Al pulsar cualquier enlace `lnkDescargarEvidencia`, el sistema obtiene una URL firmada segura y descarga el archivo al equipo local del usuario.
  * *Feedback Visual al Usuario:* Enlaces interactivos en color magenta/rosa distintivo con apertura directa o descarga en segundo plano.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modales emergentes `MatDialog` con fondos translúcidos bloqueantes, barras de desplazamiento suaves y botones de cierre inequívocos.
* **Manejo de Estado Reactivo:** Carga asíncrona mediante señales reactivas (`partidasSignal`, `evidenciasSignal`) conectadas a servicios Angular 18+.
* **Flujo de Interacción:**
  1. El gestor TDP identifica una obra preliquidada en la bandeja de validación (`HU-FIJ-252`).
  2. Pulsa el ícono "$" para auditar los costos:
     * Constata el código de PTR y el importe total en el modal `AUDITORÍA DE PARTIDAS PTR`.
     * Presiona "Ver Partidas" para abrir el desglose de "PTRs Asociadas".
     * Compara visualmente las cantidades resaltadas en amarillo (`CANTIDAD INICIAL` vs `CANTIDAD FINAL`) y valida los importes de mano de obra y materiales.
     * Presiona "Aceptar" para cerrar el visor.
  3. Pulsa el ícono de carpeta para fiscalizar los sustentos:
     * Se abre el modal `Evidencias`.
     * Hace clic sobre los enlaces de descarga para revisar los protocolos reflectométricos y el panel fotográfico.
     * Cierra el modal pulsando la "x".
  4. Con ambas auditorías completadas conforme a `RN-FIJ-019`, el gestor queda habilitado para emitir su dictamen de aprobación o rechazo (`HU-FIJ-254`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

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

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Modal Cotización (1).png`](assets/Modal%20Cotizaci%C3%B3n%20(1).png) | Captura de pantalla real del modal inicial de consulta de PTR tras pulsar el botón de ícono "$" en la grilla de validación. | Valida la cabecera del modal (con título legacy `EDITAR PTR` que se transforma en `AUDITORÍA DE PARTIDAS PTR` en To-Be), botón de cierre "x", y tabla de 3 columnas: `PTR` (`2026-2131300004`), `TOTAL` (`2,112.30`) y botón de acción en `ACCIÓN` (rotulado legacy `editar` que se transforma en `Ver Partidas` en To-Be). |
| [`assets/Modal Cotización (2).png`](assets/Modal%20Cotizaci%C3%B3n%20(2).png) | Captura de pantalla real de la tabla analítica detallada "PTRs Asociadas" tras presionar la acción de ver partidas. | Valida las 9 columnas de auditoría: `ACTIVIDAD`, `PRECIO` (`46.94`), `BAREMO` (`5`, `10`), el **resaltado visual con fondo amarillo sólido** de `CANTIDAD INICIAL` (`1`, `4`) y `CANTIDAD FINAL` (`1`, `4`), `COSTO MO` (`234.70`, `1,877.60`), `PRECIO KIT` (`0`), `COSTO MAT` (`0.00`) y `TOTAL` (`234.70`, `1,877.60`), así como el scroll horizontal y la ausencia total de campos de edición. |
| [`assets/Evidencia.png`](assets/Evidencia.png) | Captura de pantalla real del modal de entregables técnicos tras pulsar el botón de ícono de carpeta. | Valida la cabecera con título centrado `Evidencias`, botón de cierre "x", y grilla de 3 columnas: `NRO` (`1`), `ESTACION` (`PIN`) y `EVIDENCIA` (enlaces interactivos de descarga directa `Descargar Evidencia 1`). |
