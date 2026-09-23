---
id: HU-MAS-011
title: Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-010
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-025
  - RN-MAS-026
status: DoR_Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas
## Requerimiento: Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias (HU-MAS-011)

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto / Bounded Context:** `mas_despliegue` (Plan Obra 2.1 / HubLean / +Despliegue)  
> **Fecha de Traspaso:** 2026-09-23  
> **Macroproceso Origen:** `HL-116: Liquidación de la obra` (Matriz de Operaciones y Procesos)  
> **Controladores Legacy de Referencia:** `actualizarPo` y `ingresarEvidenciaLiquiTransp`  
> **Fuente Oficial:** Manual Operativo del Proceso +Despliegue (Páginas 31 a 38)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información extraída directamente de la secuencia operativa oficial del PDF y el análisis técnico de los controladores legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros de validación de almacenamiento de objetos que la arquitectura técnica debe confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-011`  
  *(✅ Identificado en secuencia posterior a HU-MAS-010 y mapeado al macroproceso `HL-116: Liquidación de la obra`).*
- **Título de la Historia:** Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias  
  *(✅ Entregado: "Liquidación de la obra por parte de la EECC en Más Despliegue").*
- **Sistema Origen (Legacy):** Plan de Obras 2.1 / HubLean (+Despliegue) - Controladores: `actualizarPo` y `ingresarEvidenciaLiquiTransp`, Módulo: `Consulta +Despliegues`.  
  *(✅ Entregado en manual operativo y análisis técnico legacy).*
- **Módulo Funcional:** `Gestión de Obras / Liquidación de Obra (+Despliegue)`  
  *(✅ Módulo oficial del flujo de Más Despliegue).*
- **Rol de Usuario (Como):** Empresa Colaboradora / Contratista (`ROLE_EECC`) asignada a la obra.  
  *(✅ Entregado: "Rol: Contratista / EECC").*
- **Acción / Necesidad (Quiero):** Consultar mis obras asignadas en estado `En Obra`, acceder a la ventana de liquidación de obra para declarar las partidas y cantidades reales ejecutadas en la Orden de Compra (PO) de Mano de Obra, y cargar el archivo digital consolidado de evidencias técnicas y fotográficas.  
  *(✅ Entregado detalladamente en manual PDF y especificaciones legacy).*
- **Valor / Beneficio (Para):** Declarar el costo final real de los trabajos ejecutados en campo, habilitar la comparación financiera para la adenda de Edición de OC si hay discrepancias de montos (`RN-MAS-006`), registrar el 100% de avance físico de la obra y transicionar el Itemplan al estado **`PRE-LIQUIDADO`** para que el Gestor Integratel proceda con la validación técnica y documental.  
  *(✅ Entregado: Justificación de workflow y control documental).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Una vez atendida la Orden de Compra por GETEC (`HU-MAS-010`) o aprobada directamente por Fast-Track (`HU-MAS-009`), la obra queda en estado `EN OBRA`. La Empresa Colaboradora ejecuta las faenas en campo y, al culminar los trabajos físicos, debe proceder con la liquidación técnico-económica. Dicho proceso consta de dos fases obligatorias y concurrentes: la conciliación de partidas de Mano de Obra ejecutadas y la carga de evidencias probatorias.
- **Flujo Operativo Paso a Paso (✅ Entregado):**
  1. **Acceso a la Liquidación:** La contrata (`ROLE_EECC`) ingresa a `Consulta +Despliegues` y ubica la obra en `ESTADO PLAN: En Obra` con su número de Orden de Compra visible. En la columna `ACCIÓN`, hace clic en el icono de **Liquidación de Obra** (carpeta con flecha hacia la izquierda).
  2. **Modal de Entrada de Liquidación:** Se despliega el modal `LIQUIDACION DE OBRA`, mostrando la tarjeta de la estación (`MOVIL` o la estación técnica configurada, ej: `ENERGIA`), el estado de evidencias *"FALTA EVIDENCIA"*, el avance inicial *0%*, y dos botones de acción: `Eviden.` y `PO`.
  3. **Fase A: Edición y Liquidación de PO de Mano de Obra (`actualizarPo`):**
     - El usuario hace clic en el botón `PO`. Se abre la ventana emergente `EDITAR PO` con la grilla de la orden de compra (`PTR`, `TOTAL INICIAL`, `TOTAL FINAL`, columna `ACCIÓN` con el botón `editar`).
     - Al hacer clic en `editar`, se abre la consola completa de ajuste de partidas dividida en dos paneles:
       * **Panel Superior (`Agregar Actividades`):** Buscador de catálogo de partidas del contrato y subproyecto, mostrando tabla con `CODIGO`, `ACTIVIDAD`, `BAREMO`, `COSTO` y botón `Agregar`. Permite incorporar nuevas actividades adicionales ejecutadas en campo.
       * **Panel Inferior (`PTRs Asociadas`):** Tabla con las partidas previamente cotizadas mostrando `ACTIVIDAD`, `PRECIO`, `BAREMO`, `CANTIDAD INICIAL`, `CANTIDAD FINAL` (campo numérico editable), `TOTAL INICIAL` y `TOTAL FINAL`.
     - La contrata ajusta las cantidades en `CANTIDAD FINAL` o añade nuevas partidas. El sistema recalcula en tiempo real el total de cada fila:
       $$\text{Total Fila} = \text{Precio} \times \text{Baremo} \times \text{Cantidad Final}$$
       y el total acumulado de la PO:
       $$\text{Costo Final MO} = \sum \text{Total Fila}$$
     - **Validaciones de PO (`RN-MAS-025`):** Verifica que `CANTIDAD FINAL` no sea nulo ni vacío, y que el costo total recalculado de la PO sea estrictamente mayor a cero ($\text{Costo Final MO} > 0.00$).
     - El usuario pulsa `Liquidar PO`. Se despliega el modal de confirmación `MSG-MAS-CNF-005` (*"¿Está seguro de proceder?"*). Al pulsar `Si, continuar!`, el sistema persiste el ajuste de partidas, registra la bitácora de auditoría en `log_edit_po` y marca la obra para futura adenda de edición si el monto final difiere del inicial (`RN-MAS-006`).
  4. **Fase B: Carga de Evidencias Técnicas y Fotográficas (`ingresarEvidenciaLiquiTransp`):**
     - De vuelta en el modal `LIQUIDACION DE OBRA`, la contrata hace clic en el botón `Eviden.`.
     - Se abre la ventana emergente `CARGAR EVIDENCIA (INFORME FOTOGRAFICO, GUIAS, FORMATO EXCEL CERT.)`.
     - El contratista adjunta el archivo comprimido (recomendación oficial: carpeta comprimida en formato `.zip` con el número de Itemplan conteniendo fotos, guías y protocolos) o documentos en formatos permitidos (`.pdf, .doc, .docx, .xlsx, .xls, .ppt, .pptx, .zip`), con un límite máximo de **10 MB**.
     - El usuario presiona el botón `Guardar`. El sistema despliega el modal de confirmación `MSG-MAS-CNF-006` (*"¿Está seguro registrar las evidencias?"*).
     - Al confirmar mediante `Si, guardar los datos!`:
       * Valida el formato y peso del archivo (`RN-MAS-026`).
       * Estandariza la nomenclatura en el almacenamiento de objetos: `{itemplan}-{idEstacion}.{extension}`.
       * Registra el avance físico de la estación y de la obra al **100%**.
       * Si la obra es de tipo `OPEX`, valida que todas las POs de equipo asociadas se encuentren previamente aprobadas (`RN-MAS-026`).
       * **Desacoplamiento Asíncrono hacia Site Inventory:** Si la obra posee código de desmontaje o solicitud de baja de sitio, emite eventos de notificación asíncrona hacia Site Inventory indicando el estado de liquidación.
       * Emite mensaje de confirmación exitosa `MSG-MAS-SUC-005`.
  5. **Cierre y Transición de Estado de la Obra (`RN-MAS-004`):**
     - Al haberse cumplido simultáneamente la liquidación de la PO de Mano de Obra y la carga de evidencias, el Itemplan transiciona automáticamente del estado `EN OBRA` al estado **`PRE-LIQUIDADO`**.
     - En la bandeja `Consulta +Despliegues`, el registro se refresca visualmente mostrando `ESTADO PLAN: Pre Liquidado`.
- **Paso posterior en la operación (✅ Entregado):**  
  La obra queda a disposición del Gestor Integratel en la `Bandeja Validación` (`HL-117`) para la revisión física y documental de las evidencias y partidas declaradas.
- **Premisa de Estado Operativo:**  
  Solo se puede liquidar si la obra se encuentra estrictamente en estado **`EN OBRA`**. Si está en otro estado o no cuenta con Orden de Compra asignada, las acciones de liquidación permanecen inhibidas.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Acceso desde Bandeja `Consulta +Despliegues` (`01_acceso_liquidacion_obra_bandeja.png` y `07_transicion_estado_pre_liquidado.png`)

| Campo / Control | Tipo de Control | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :--- | :--- |
| **Columna ACCIÓN** | Icono interactivo (Carpeta con flecha) | Al pulsar sobre la fila de una obra en estado `En Obra`, abre el modal `LIQUIDACION DE OBRA`. | ✅ Dato entregado |
| **ESTADO PLAN** | Badge / Texto de estado | Inicialmente en `En Obra` con número de OC visible. Tras liquidar y adjuntar evidencias, pasa a `Pre Liquidado`. | ✅ Dato entregado |
| **Columnas de Montos** | Textos informativos | Muestra `IMPORTE INICIAL`, `IMPORTE FINAL` e `IMPORTE SAP`. | ✅ Dato entregado |

### 3.2 Modal `LIQUIDACION DE OBRA` (`02_modal_liquidacion_seleccion_po.png`)

| Elemento en Pantalla | Tipo de Control | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :--- | :--- |
| **Tarjeta de Estación** | Card informativo | Muestra el nombre de la estación (ej: `MOVIL`, `ENERGIA`). | ✅ Dato entregado |
| **Indicador de Evidencia** | Microtexto de estado | Muestra `FALTA EVIDENCIA` mientras no se haya cargado el respaldo documental. | ✅ Dato entregado |
| **Badge de Avance** | Badge porcentual | Inicialmente `0%`. Cambia automáticamente a `100%` al confirmar la carga de evidencias. | ✅ Dato entregado |
| **Botón PO** | Botón de Acción | Abre la ventana emergente `EDITAR PO` para conciliar partidas de Mano de Obra. | ✅ Dato entregado |
| **Botón Eviden.** | Botón de Acción | Abre el modal de carga de archivos de evidencia técnica y fotográfica. | ✅ Dato entregado |

### 3.3 Consola de Ajuste de Partidas: `EDITAR PO` (`03_edicion_partidas_po_mo.png`)

| Sección / Control | Tipo de Control | Comportamiento y Validación |
| :--- | :--- | :--- |
| **`Agregar Actividades` (Buscador)** | Input de búsqueda | Filtra actividades del catálogo contratado por código o descripción. |
| **Tabla de Catálogo Superior** | DataTable | Columnas: `CODIGO`, `ACTIVIDAD`, `BAREMO`, `COSTO`, y botón `Agregar`. |
| **Tabla `PTRs Asociadas`** | DataTable interactivo | Muestra las partidas de la PO con columnas: `ACTIVIDAD`, `PRECIO`, `BAREMO`, `CANTIDAD INICIAL`, `CANTIDAD FINAL`, `TOTAL INICIAL`, `TOTAL FINAL`. |
| **`CANTIDAD FINAL`** | Input numérico editable | Permite ingresar la cantidad ejecutada real. No admite valores vacíos ni negativos. |
| **Botón `Liquidar PO`** | Botón Primario (Submit) | Valida que $\text{Costo Final MO} > 0.00$ y abre el modal de confirmación `MSG-MAS-CNF-005`. |

### 3.4 Modal `CARGAR EVIDENCIA` (`05_modal_carga_evidencias.png`)

| Control / Elemento | Tipo de Control | Comportamiento y Validación |
| :--- | :--- | :--- |
| **Instrucción de Carga** | Microtexto informativo | *"CARGAR EVIDENCIA (INFORME FOTOGRAFICO, GUIAS, FORMATO EXCEL CERT.). De preferencia comprimir en formato ZIP."* |
| **`Elegir archivo`** | File Uploader | Selector de archivo local. Formatos: `.pdf, .doc, .docx, .xlsx, .xls, .ppt, .pptx, .zip`. Tamaño máx: **10 MB**. |
| **Botón `Guardar`** | Botón Primario (Submit) | Valida archivo y abre modal de confirmación `MSG-MAS-CNF-006`. |
| **Botón `Cerrar`** | Botón Secundario | Cancela y cierra el modal sin alterar evidencias. |

> 🚫 **Fuera de Alcance y Deuda Técnica Eliminada:**
> - Revisión y dictamen de liquidación por el Gestor Integratel (`HL-117`).
> - Eliminación de llamadas síncronas cURL dentro de la transacción de base de datos hacia Site Inventory.
> - Eliminación de bypass hardcodeado de usuarios legacy (`265 - Convenio GETEC`).
> - Circuito de firmas digitales del Acta de Certificación (`HL-119`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Trazabilidad |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría Transaccional** | Registro mandatorio de usuario (`ROLE_EECC`), timestamp, IP y bitácora en `log_edit_po` y avance de obra. | ✅ Homologada en catálogo global |
| **`RN-GLO-002`** | **Control de Acceso RBAC** | Solo usuarios de la Empresa Colaboradora (`ROLE_EECC`) asignada contractualmente a la obra pueden liquidar. | ✅ Homologada en catálogo global |
| **`RN-MAS-004`** | **Requisitos Integrales de Liquidación de Obra** | Exige cumplimiento conjunto: 1. Liquidación de PO de mano de obra y 2. Carga obligatoria de evidencias para pasar a `PRE-LIQUIDADO`. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-006`** | **Disparo Condicional de Solicitud de Edición de OC** | Si el monto total final liquidado difiere del monto inicial de la OC, se marca la obra para disparar adenda de edición. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-025`** | **Control de Liquidación de PO MO: Upsert y Costo Positivo** | Permite modificar `CANTIDAD FINAL` y agregar nuevas partidas. Exige que el costo final total sea estrictamente mayor a cero. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |
| **`RN-MAS-026`** | **Requisitos de Archivo, Nomenclatura y Avance al 100% en Evidencias** | Archivo máx. 10 MB, formato `.zip` o extensiones permitidas, avance al 100%, validación de POs de equipo en OPEX y pase a `PRE-LIQUIDADO`. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-MAS-SUC-005`: *"Liquidación de obra registrada exitosamente. El Itemplan {itemplan} pasa al estado PRE-LIQUIDADO con avance al 100%."*
- **Mensajes de Confirmación:**
  - `MSG-MAS-CNF-005`: *"¿Está seguro de proceder con la actualización y liquidación de la PO de Mano de Obra? Asegúrese de que la información ingresada sea la correcta."*
  - `MSG-MAS-CNF-006`: *"¿Está seguro de registrar las evidencias técnicas y fotográficas? Esta acción fijará el avance de la obra al 100%."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-004`: *"Debe liquidar las POs de mano de obra y adjuntar las evidencias documentales requeridas para liquidar."*
  - `MSG-MAS-032`: *"El costo final de la PO de Mano de Obra debe ser estrictamente mayor a cero."*
  - `MSG-MAS-033`: *"Debe aprobar la totalidad de las POs de equipo asociadas a la obra OPEX para proceder con la liquidación."*
  - `MSG-MAS-034`: *"El archivo de evidencia excede el tamaño máximo permitido (10 MB) o no corresponde a una extensión autorizada (.pdf, .doc, .xlsx, .ppt, .zip)."*

---

## 6. Evidencias Visuales (Capturas As-Is del Manual Oficial)

### Referencia Visual 01: Acceso a Liquidación de Obra desde Consulta +Despliegues
* **Archivo local:** [`assets/01_acceso_liquidacion_obra_bandeja.png`](assets/01_acceso_liquidacion_obra_bandeja.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 32 del manual mostrando la fila del Itemplan `24-4916100001` en estado `En Obra`, con su número de Orden de Compra (`9898981223`) y el cursor señalando el icono de acción de Liquidación de Obra en la columna `ACCIÓN`.

### Referencia Visual 02: Modal de Entrada de Liquidación de Obra
* **Archivo local:** [`assets/02_modal_liquidacion_seleccion_po.png`](assets/02_modal_liquidacion_seleccion_po.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 33 del manual exhibiendo el modal `LIQUIDACION DE OBRA` con la tarjeta de la estación, el rótulo `FALTA EVIDENCIA`, el avance `0%`, y los botones `Eviden.` y `PO`, así como la sub-ventana `EDITAR PO`.

### Referencia Visual 03: Consola de Ajuste y Conciliación de Partidas
* **Archivo local:** [`assets/03_edicion_partidas_po_mo.png`](assets/03_edicion_partidas_po_mo.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 34 del manual mostrando el panel superior `Agregar Actividades` para sumar partidas del catálogo y el panel inferior `PTRs Asociadas` con el campo `CANTIDAD FINAL` editable y el botón `Liquidar PO`.

### Referencia Visual 04: Confirmación y Éxito de Liquidación de PO
* **Archivo local:** [`assets/04_confirmacion_guardado_po_mo.png`](assets/04_confirmacion_guardado_po_mo.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 35 del manual exhibiendo los modales de confirmación de guardado de partidas y el mensaje de confirmación de actualización exitosa.

### Referencia Visual 05: Modal de Carga de Archivos de Evidencias
* **Archivo local:** [`assets/05_modal_carga_evidencias.png`](assets/05_modal_carga_evidencias.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 36 del manual mostrando la ventana emergente `CARGAR EVIDENCIA` con el uploader de archivos y el botón `Guardar`.

### Referencia Visual 06: Confirmación de Registro de Evidencias
* **Archivo local:** [`assets/06_confirmacion_registro_evidencias.png`](assets/06_confirmacion_registro_evidencias.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 37 del manual con los diálogos de confirmación y éxito tras la persistencia del archivo de evidencias.

### Referencia Visual 07: Transición de la Obra al Estado Pre-Liquidado
* **Archivo local:** [`assets/07_transicion_estado_pre_liquidado.png`](assets/07_transicion_estado_pre_liquidado.png)
* **Descripción Funcional (✅ Entregada):**  
  Página 38 del manual mostrando la tabla de `Consulta +Despliegues` refrescada con el Itemplan en `ESTADO PLAN: Pre Liquidado`.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @liquidacion_obras
Característica: Liquidación de Obra, Ajuste de Partidas PO de Mano de Obra y Carga de Evidencias

  @happy_path @ajuste_partidas_po
  Escenario: Ajuste de cantidades finales y adición de partidas en la PO de Mano de Obra
    Dado que el usuario de la Empresa Colaboradora accede al modal de edición de PO para una obra en estado "EN OBRA"
    Cuando modifica la "CANTIDAD FINAL" de una partida existente o añade una nueva actividad desde el catálogo
    Y el costo total recalculado de la PO es estrictamente mayor a cero
    Y presiona "Liquidar PO" confirmando el modal "MSG-MAS-CNF-005"
    Entonces el sistema persiste el ajuste de partidas en la orden de compra
    Y registra la bitácora de modificación en la tabla de auditoría

  @happy_path @carga_evidencias_cierre
  Escenario: Carga exitosa de evidencias fotográficas y transición automática a PRE-LIQUIDADO
    Dado que la PO de Mano de Obra de la obra ya fue liquidada con montos válidos
    Cuando la contrata adjunta un archivo consolidado en formato ZIP de hasta 10 MB en el modal de evidencias
    Y confirma el envío mediante el diálogo "MSG-MAS-CNF-006"
    Entonces el sistema estandariza el archivo en almacenamiento de objetos
    Y actualiza el porcentaje de avance físico de la obra al 100%
    Y transiciona automáticamente el estado del Itemplan a "PRE-LIQUIDADO" emitiendo "MSG-MAS-SUC-005"

  @regla_bloqueante @costo_invalido
  Escenario: Bloqueo de liquidación de PO por costo final igual o menor a cero
    Dado que el usuario ingresa cantidades que resultan en un costo total acumulado menor o igual a cero
    Cuando intenta presionar el botón "Liquidar PO"
    Entonces el sistema bloquea la operación y emite el mensaje de error "MSG-MAS-032"

  @regla_bloqueante @equipos_opex_pendientes
  Escenario: Bloqueo de liquidación en obra OPEX con órdenes de compra de equipos no aprobadas
    Dado que la obra opera bajo modalidad presupuestaria "OPEX" y cuenta con POs de equipos en estado no aprobado
    Cuando la contrata intenta confirmar la carga de evidencias para liquidar la obra
    Entonces el sistema bloquea la transición a pre-liquidado y emite el mensaje de error "MSG-MAS-033"

  @regla_bloqueante @archivo_invalido
  Escenario: Rechazo de evidencia por formato no permitido o peso mayor a 10 MB
    Dado que el usuario intenta adjuntar un archivo que excede los 10 MB o posee una extensión no admitida
    Cuando presiona el botón "Guardar"
    Entonces el sistema rechaza el archivo y emite el mensaje de error "MSG-MAS-034"
```

---

## 8. Referencias Documentales y Trazabilidad

- **Macroproceso en Matriz Operacional:** `HL-116: Liquidación de la obra` en [`02_contexto/matriz_procesos_operaciones.csv`](../../02_contexto/matriz_procesos_operaciones.csv)
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_mas_despliegue.csv`](../../02_contexto/matrices/matriz_mas_despliegue.csv) (Fila asignada: `HU-MAS-011`)
- **Flujo Oficial de Referencia:** [`02_contexto/flujos/mas_despliegue/obras_despliegue.md`](../../02_contexto/flujos/mas_despliegue/obras_despliegue.md) (`FLUJO-MAS-DESPLIEGUE` - Sección 9.6)
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/mas_despliegue.md`](../../01_glosario/reglas_negocio/mas_despliegue.md)
- **Glosario y Mensajes del Dominio:** [`01_glosario/dominios/mas_despliegue.md`](../../01_glosario/dominios/mas_despliegue.md)
- **Controladores Legacy Analizados:** `actualizarPo` (upsert y conciliación de PO MO) y `ingresarEvidenciaLiquiTransp` (almacenamiento de evidencias y avance)
