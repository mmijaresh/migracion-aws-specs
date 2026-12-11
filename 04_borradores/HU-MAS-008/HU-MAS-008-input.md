---
id: HU-MAS-008
title: Cotización de Obra y Registro de PO de Mano de Obra en Estación Móvil
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: cotizacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-001
  - RN-MAS-013
  - RN-MAS-018
  - RN-MAS-019
  - RN-MAS-020
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas
## Requerimiento: Cotización de Obra y Registro de PO de Mano de Obra en Estación Móvil (HU-MAS-008)

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto / Bounded Context:** `mas_despliegue` (Plan Obra 2.1 / HubLean / +Despliegue)  
> **Fecha de Traspaso:** 2026-09-16  
> **Macroproceso Origen:** `HL-112: Cotización de la obra` (Matriz de Operaciones y Procesos)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el usuario especificó explícitamente en su audio y capturas de pantalla del flujo operativo.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información complementaria o supuestos que el analista funcional debe ratificar formalmente.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-008`  
  *(✅ Identificado en secuencia posterior a HU-MAS-007 y mapeado al macroproceso `HL-112: Cotización de la obra`).*
- **Título de la Historia:** Cotización de Obra y Registro de PO de Mano de Obra en Estación Móvil  
  *(✅ Entregado: "Proceso de Registro de Cotización / Registro de PO de Mano de Obra en Más Despliegue").*
- **Sistema Origen (Legacy):** Plan de Obras 2.1 / HubLean (+Despliegue) - Módulos: `Consulta +Despliegues`, `Detalle Itemplan`, `Registro PO / Itemplan`.  
  *(✅ Entregado en capturas As-Is y descripción en audio).*
- **Módulo Funcional:** `Gestión de Obras / Cotización de Obra (+Despliegue)`  
  *(✅ Módulo oficial del flujo de Más Despliegue).*
- **Rol de Usuario (Como):** Empresa Colaboradora / Contratista (`ROLE_EECC`) asignada a la obra en el contrato marco correspondiente.  
  *(✅ Entregado: "Inicia el usuario, en este caso que es de tipo contrata, logueado en el sistema").*
- **Acción / Necesidad (Quiero):** Consultar una obra asignada en estado `REGISTRADO`, acceder al detalle de su estación `MOVIL` para el área de Mano de Obra (`MO_MOVIL`), exportar el kit de partidas preconfigurado en Excel (`partidas.xlsx`), ingresar las cantidades requeridas a presupuestar, procesar y validar el archivo contra el catálogo contratado, y registrar la Orden de Compra / PO de Mano de Obra calculando su costo total por baremo.  
  *(✅ Entregado detalladamente en audio y capturas).*
- **Valor / Beneficio (Para):** Formalizar la cotización económica de la obra ante Integratel, garantizar la unicidad de PO activa para prevenir duplicidades presupuestarias, asegurar que solo se coticen partidas autorizadas bajo el contrato marco vigente, transicionar el Itemplan al estado `EN APROBACIÓN` para evaluación del Gestor Integratel, y en caso de obras hijas bajo modalidad OC Bolsa, promover automáticamente y por única vez el Itemplan Bolsa contenedor al estado `EN APROBACIÓN`.  
  *(✅ Entregado: Reglas de negocio de cotización, baremo, unicidad de PO y comportamiento jerárquico de Itemplan Bolsa).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el ciclo de vida de obras de Más Despliegue (`FLUJO-MAS-DESPLIEGUE`), una vez que la obra es creada por el Gestor Integratel (`HU-MAS-001`), queda en estado `REGISTRADO`. Para que la obra pase a ejecución y emisión de Orden de Compra en SAP, la Empresa Colaboradora (EECC) debe estructurar y registrar su propuesta económica mediante la cotización de partidas de Mano de Obra (MO).
- **Flujo Operativo Paso a Paso (✅ Entregado):**
  1. **Consulta de la Obra:** El usuario con rol Contrata (`ROLE_EECC`) ingresa al módulo `Consulta +Despliegues`. Puede aplicar filtros por `ITEMPLAN` (ej: `26-1920000036`), `PROYECTO`, `SUB PROYECTO` o `GESTOR`, y hace clic en `CONSULTAR`. En la grilla de resultados visualiza los datos generales de la obra en `ESTADO PLAN: Registrado`.
  2. **Acceso al Detalle de Estaciones:** Desde la columna `ACCIÓN`, la contrata hace clic sobre el icono/acción de **Detalle** (lupa/carpeta).
  3. **Selección de Estación y Área:** El sistema abre la vista `DETALLE ITEMPLAN: {codigo_itemplan}`. La pantalla muestra la barra horizontal de ciclo de estados (`No Aprobado`, `Aprobado`, `Pendiente de validacion`, `Liquidado`, `Certificado`, `Cancelado`, `No tiene detalle`). En Más Despliegue, por regla de arquitectura, las obras móviles admiten únicamente una estación (`MOVIL`). Dentro de la estación `MOVIL` se exhiben dos opciones: `MAT_MOVIL` (Materiales / Equipos) y `MO_MOVIL` (Mano de Obra / Partidas). La contrata hace clic en `MO_MOVIL`.
  4. **Navegación a Registro de PO:** El sistema redirige a la pantalla `REGISTRO PO / ITEMPLAN: {codigo_itemplan} - ESTACION : MOVIL`.
  5. **Exportación de Partidas Configuradas:** El usuario hace clic en el botón `1) Exportar Partidas`. El sistema genera y descarga automáticamente el archivo Excel `partidas.xlsx` (nombre técnico de descarga: `partidas_mo_registro_individual_po-{itemplan}.xls(x)`), que contiene el kit de partidas de Mano de Obra autorizadas para el Contrato Marco y Contrata vinculados a la obra.
  6. **Llenado de Cantidades en Excel:** La contrata abre el archivo descargado. En la hoja `ValeDatos`, visualiza las columnas pre-cargadas (`CODIGO`, `PARTIDA`, `CONTRATO/CONTRATA`, `COSTO`, `BAREMO`, `CANTIDAD INGRESADA`). La contrata completa únicamente la columna `CANTIDAD INGRESADA` para las partidas requeridas en la obra.
  7. **Carga y Procesamiento del Archivo:** En la pantalla web, el usuario selecciona el archivo mediante el control `Seleccionar archivo` (límite máx. 50 MB) y presiona `2) Procesar Partidas`.
  8. **Validación del Archivo y Cálculo Económico:**
     - El sistema valida que el Itemplan no cuente ya con una PO de Mano de Obra activa (`RN-MAS-018`).
     - Valida que las partidas ingresadas pertenezcan al kit del contrato marco asignado (`RN-MAS-019`).
     - Calcula el subtotal por partida: $\text{Total Fila} = \text{Costo} \times \text{Baremo} \times \text{Cantidad Ingresada}$.
     - Muestra en la tabla web las partidas procesadas válidas con sus columnas descriptivas y la situación conforme.
     - Calcula y muestra en el pie de tabla la sumatoria global: $\text{TOTAL: S/ } \sum \text{Total Fila}$.
  9. **Generación Formal de la PO:** El usuario revisa los subtotales y hace clic en `3) Crear PO`. El sistema:
     - Muestra un estado/notificación de procesamiento en curso.
     - Persiste la PO de cotización de Mano de Obra.
     - Transiciona el estado del Itemplan de `REGISTRADO` a **`EN APROBACIÓN`**.
     - **Regla Especial para Itemplan Bolsa (`RN-MAS-020`):** Si la obra es de tipo hijo (`Itemplan Hijo`) vinculada a un `Itemplan Bolsa`:
       - El sistema verifica el estado del Itemplan Bolsa.
       - Si el Itemplan Bolsa está en estado `REGISTRADO`, transiciona automáticamente a **`EN APROBACIÓN`**.
       - Esta transición del Itemplan Bolsa se ejecuta **una sola vez**: basta con que el primer hijo cotice para promover el Itemplan Bolsa; los siguientes hijos que coticen no volverán a alterar el estado del contenedor bolsa.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez creada la PO y pasado el Itemplan al estado `EN APROBACIÓN`, la obra queda a disposición del Gestor Integratel en `Consulta +Despliegue` para la validación económica de la cotización (`HL-113: Validación de cotización`).
- **Premisa de Estado Operativo:**  
  Solo se permite iniciar el registro de cotización si el Itemplan se encuentra en estado **`REGISTRADO`**. Si el Itemplan ya cuenta con una PO activa no cancelada, el sistema deniega el registro (`RN-MAS-018`). Si la PO preexistente está en estado `Cancelado`, sí se permite emitir una nueva PO.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pantalla 1: Bandeja `Consulta +Despliegues` (`01_bandeja_consulta_despliegues.png`)

| Campo / Control | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :---: | :--- | :--- |
| **ITEMPLAN** | Input de texto con filtro | No | Permite buscar por código correlativo (ej: `26-1920000036`). | ✅ Dato entregado |
| **PROYECTO** | Selector / Dropdown | No | Filtro de obras por Proyecto Padre. | ✅ Dato entregado |
| **SUB PROYECTO** | Selector / Dropdown dependiente | No | Filtro de obras por Subproyecto Móvil. | ✅ Dato entregado |
| **GESTOR** | Selector / Dropdown | No | Filtro de obras por Gestor Integratel asignado. | ✅ Dato entregado |
| **Botón CONSULTAR** | Botón Primario (Submit) | **Sí** | Ejecuta la consulta y refresca la grilla DataTable. | ✅ Dato entregado |
| **Columna ACCIÓN** | Conjunto de iconos interactivos | **Sí** (Sistema) | Contiene acciones por fila: Anular (si aplica), **Detalle** (icono lupa/carpeta), Historial y Reporte. | ✅ Dato entregado |
| **Columna ITEMPLAN** | Enlace / Texto destacado | No (Display) | Identificador alfanumérico único del Itemplan. | ✅ Dato entregado |
| **Columna ESTADO PLAN** | Badge / Texto de estado | No (Display) | Debe mostrarse en `Registrado` para proceder con la cotización. | ✅ Dato entregado |
| **Columnas Informativas** | Texto de solo lectura | No (Display) | `F.CREACION`, `AÑO`, `TIPO PRESUP`, `GESTOR`, `PROYECTO`, `SUBPROYECTO`, `PEP2`, `OC`, `DESCRIPCION OBRA`, `MON`, `IMPORTE INICIAL`, `IMPORTE FINAL`, `IMPORTE SAP`. | ✅ Dato entregado |

### 3.2 Pantalla 2: Vista `Detalle Itemplan` (`02_detalle_itemplan_estacion_movil.png`)

| Elemento en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera Itemplan** | Título H1 / Badge | No (Display) | Muestra el rótulo `DETALLE ITEMPLAN: {codigo_itemplan}`. | ✅ Dato entregado |
| **Barra de Estados** | Stepper / Barra cromática | No (Display) | Muestra los 7 estados del ciclo: `No Aprobado`, `Aprobado`, `Pendiente de validacion`, `Liquidado`, `Certificado`, `Cancelado`, `No tiene detalle`. | ✅ Dato entregado |
| **Tarjeta Estación MOVIL**| Card interactivo | **Sí** | Representa la única estación admisible para el subproyecto móvil en Más Despliegue. | ✅ Dato entregado |
| **Subopción MAT_MOVIL** | Enlace / Botón secundario | No | Redirige al subflujo de Materiales / Equipos (Reserva y VR). | ✅ Dato entregado |
| **Subopción MO_MOVIL** | Enlace / Botón primario | **Sí** | Al hacer clic, redirige a la pantalla `REGISTRO PO / ITEMPLAN` para Mano de Obra. | ✅ Dato entregado |

### 3.3 Pantalla 3: Formulario `Registro PO / Itemplan - Estación MOVIL` (`03_pantalla_registro_po_partidas.png`)

| Elemento en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional | Estado / Origen |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera Operativa** | Título / Banner | No (Display) | Muestra `REGISTRO PO / ITEMPLAN: {codigo_itemplan} - ESTACION : MOVIL`. | ✅ Dato entregado |
| **Instrucción Operativa** | Microtexto informativo destacado | No (Display) | Texto: *"Descargue el archivo de partidas asociadas a la estación partidas.xlsx. Llene la columna 'CANTIDAD' del archivo partidas.xlsx y cárguelo para su proceso"*. | ✅ Dato entregado |
| **Botón 1) Exportar Partidas** | Botón de Acción / Descarga | **Sí** | Descarga el archivo Excel con el kit de partidas parametrizadas para el contrato marco y contrata. | ✅ Dato entregado |
| **Seleccionar archivo** | Input File Uploader | **Sí** | Permite adjuntar el archivo Excel completado. Límite máximo: **50 MB**. Extensiones permitidas: `.xlsx`, `.xls`. | ✅ Dato entregado |
| **Botón 2) Procesar Partidas** | Botón de Acción / Procesamiento | **Sí** | Valida el archivo cargado, evalúa reglas de contrato, calcula subtotales por baremo y puebla la grilla inferior. | ✅ Dato entregado |
| **Botón 3) Crear PO** | Botón Primario (Submit) | **Sí** | Desencadena la creación formal de la PO, persiste los datos validados y avanza el estado del Itemplan a `EN APROBACIÓN`. | ✅ Dato entregado |
| **Grilla de Partidas Procesadas** | DataTable interactivo | No (Display) | Columnas: `CODIGO`, `DESCRIPCION`, `TIPO`, `COSTO`, `BAREMO`, `CANTIDAD INGRESADA`, `TOTAL`, `SITUACION`. | ✅ Dato entregado |
| **Footer TOTAL** | Indicador numérico monetario | No (Display) | Muestra la sumatoria total calculada: `TOTAL: S/ {monto_acumulado}` (inicialmente `0.00`). | ✅ Dato entregado |

### 3.4 Estructura del Archivo Excel de Partidas (`partidas.xlsx` / Hoja `ValeDatos` - `04_plantilla_excel_partidas_mo.png`)

| Columna Excel | Tipo de Dato | Editable por Contrata | Comportamiento y Validación |
| :--- | :--- | :---: | :--- |
| **`CODIGO`** | Alfanumérico (ej: `TRANSM13`, `ADQ3`, `OPCEM-1`) | No (Solo lectura) | Código canónico de la partida en el catálogo de Más Despliegue. |
| **`PARTIDA`** | Texto descriptivo | No (Solo lectura) | Glosa detallada de la actividad de obra o servicio. |
| **`CONTRATO / CONTRATA`** | Texto | No (Solo lectura) | Nombre de la Empresa Colaboradora y contrato marco asociado. |
| **`COSTO`** | Numérico decimal (ej: `921.62`, `15.26`) | No (Solo lectura) | Costo base unitario pactado en el contrato marco. |
| **`BAREMO`** | Numérico decimal (ej: `1`, `1.5`) | No (Solo lectura) | Factor multiplicador o ponderador baremado de la partida. |
| **`CANTIDAD INGRESADA`**| Numérico entero/decimal | **Sí (Editable)** | Cantidad requerida de la partida para la obra. Si no se utiliza la partida, se deja vacía o en cero. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Validación, aprobación o rechazo de la cotización por parte del Gestor Integratel (`HL-113`).
> - Creación y atención de solicitudes de emisión de Orden de Compra en SAP ERP por GETEC (`HL-114` y `HL-115`).
> - Gestión de cotización y despacho de Materiales y Equipos en `MAT_MOVIL` (Vale de Reserva - VR).
> - Liquidación técnica, económica y documental en campo (`HL-116`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Trazabilidad |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría Transaccional** | Registro mandatorio de usuario (`ROLE_EECC`), timestamp, IP y estado previo/nuevo al procesar y crear la PO. | ✅ Homologada en catálogo global |
| **`RN-GLO-002`** | **Control de Acceso RBAC** | Solo usuarios autenticados con rol Empresa Colaboradora (`ROLE_EECC`) asignados contractualmente a la obra pueden cotizar. | ✅ Homologada en catálogo global |
| **`RN-MAS-001`** | **Premisa de Estado REGISTRADO** | El Itemplan debe encontrarse estrictamente en estado `REGISTRADO` para habilitar el registro de cotización. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-013`** | **Reglas de Presupuesto en OC Bolsa Móvil** | Los ítems hijos consumen el presupuesto global centralizado del contenedor de bolsa. | ✅ Homologada en catálogo mas_despliegue |
| **`RN-MAS-018`** | **Unicidad de PO Activa de Mano de Obra por Itemplan** | Una obra solo puede tener **una PO de Mano de Obra activa**. Si ya existe una PO activa (no cancelada), se bloquea el registro. Si la PO previa está en estado `Cancelado`, sí se permite registrar una nueva PO. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |
| **`RN-MAS-019`** | **Validación de Partidas vs. Contrato Marco y Cálculo por Baremo** | Las partidas cargadas deben pertenecer al catálogo autorizado para el contrato marco y contrata. El cálculo por fila es $\text{Total Fila} = \text{Costo} \times \text{Baremo} \times \text{Cantidad Ingresada}$, y el total es $\sum \text{Total Fila}$. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |
| **`RN-MAS-020`** | **Transición Condicional de Itemplan Bolsa por Primer Hijo** | Si la obra es de tipo hijo vinculada a un `Itemplan Bolsa` en estado `REGISTRADO`, dicho Itemplan Bolsa transiciona a `EN APROBACIÓN` **por única vez** al cotizar el primer hijo. Los hijos subsiguientes no alteran el estado de la bolsa. | ✅ Catalogada en `01_glosario/reglas_negocio/mas_despliegue.md` |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-MAS-SUC-002`: *"Se ha generado exitosamente la PO {codigo_po} para el Itemplan {itemplan}. La obra pasa al estado EN APROBACIÓN."*
- **Mensajes de Confirmación (Modal):**
  - `MSG-MAS-CNF-002`: *"¿Está seguro de que desea generar la PO de Mano de Obra para el Itemplan {itemplan} por un monto total de S/ {monto_total}?"*
- **Mensajes Informativos:**
  - `MSG-MAS-023`: *"PO creada exitosamente. El Itemplan Bolsa asociado ha transicionado al estado EN APROBACIÓN."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-021`: *"El Itemplan ya cuenta con una PO de Mano de Obra activa. No se permite registrar más de una PO activa por obra."* (Bloqueo por `RN-MAS-018`)
  - `MSG-MAS-022`: *"El archivo no contiene partidas válidas asociadas al contrato marco y contrata del Itemplan, o las cantidades ingresadas no son válidas."* (Bloqueo por `RN-MAS-019`)
  - `MSG-MAS-019`: *"Error al exportar los datos al formato seleccionado. Por favor, reintente en unos momentos."* (Error en exportación de plantilla Excel)

---

## 6. Evidencias Visuales (Capturas As-Is)

### Referencia Visual 01: Bandeja `Consulta +Despliegues`
* **Archivo local:** [`assets/01_bandeja_consulta_despliegues.png`](assets/01_bandeja_consulta_despliegues.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra los filtros superiores (`ITEMPLAN`, `PROYECTO`, `SUB PROYECTO`, `GESTOR`) y la grilla de resultados con las columnas de estado (`ESTADO PLAN: Registrado`), fechas, montos y la columna `ACCIÓN` con el icono de acceso a la vista detallada de la obra.

### Referencia Visual 02: Vista `Detalle Itemplan - Estación MOVIL`
* **Archivo local:** [`assets/02_detalle_itemplan_estacion_movil.png`](assets/02_detalle_itemplan_estacion_movil.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Exhibe el encabezado del Itemplan, la barra cromática de estados del ciclo de vida y la tarjeta única de estación `MOVIL` que contiene las opciones `MAT_MOVIL` y `MO_MOVIL`. La flecha en la evidencia apunta al acceso de `MO_MOVIL`.

### Referencia Visual 03: Pantalla `Registro PO / Itemplan - Estación MOVIL`
* **Archivo local:** [`assets/03_pantalla_registro_po_partidas.png`](assets/03_pantalla_registro_po_partidas.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Muestra la cabecera operativa de la estación móvil, el microtexto explicativo en color rojo sobre la descarga y carga del archivo `partidas.xlsx`, los botones de acción (`1) Exportar Partidas`, selector de archivo máx. 50 MB, `2) Procesar Partidas`, `3) Crear PO`), y la grilla DataTable de partidas procesadas con su totalizador inferior (`TOTAL: 0.00`).

### Referencia Visual 04: Estructura del Archivo Excel de Partidas
* **Archivo local:** [`assets/04_plantilla_excel_partidas_mo.png`](assets/04_plantilla_excel_partidas_mo.png)
* **Tipo de Referencia:** `[Plantilla de Carga - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Captura de la hoja `ValeDatos` del archivo Excel `partidas_mo_registro_individual_po-26-8020300002-25.xls`, mostrando las columnas pre-cargadas (`CODIGO`, `PARTIDA`, `CONTRATO/CONTRATA`, `COSTO`, `BAREMO`) y la columna en blanco `CANTIDAD INGRESADA` lista para la imputación por la contrata.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @cotizacion_obras
Característica: Cotización de Obra y Registro de PO de Mano de Obra en Estación Móvil

  @happy_path
  Escenario: Carga y cálculo exitoso de cotización por baremo para Itemplan individual
    Dado que el usuario con rol "ROLE_EECC" accede a la pantalla "REGISTRO PO / ITEMPLAN" de la estación "MOVIL"
    Y el Itemplan se encuentra en estado "REGISTRADO" sin PO activa registrada
    Cuando descarga la plantilla "partidas.xlsx", ingresa cantidades válidas y presiona "Procesar Partidas"
    Entonces el sistema valida que las partidas pertenezcan al contrato marco y contrata asignada
    Y calcula el subtotal de cada partida multiplicando costo por baremo por cantidad ingresada
    Y al presionar "Crear PO" persiste la orden de compra y transiciona el Itemplan al estado "EN APROBACIÓN"

  @happy_path @itemplan_bolsa
  Escenario: Transición automática de Itemplan Bolsa al cotizar el primer Itemplan Hijo
    Dado que el Itemplan a cotizar es de tipo hijo y se encuentra vinculado a un "Itemplan Bolsa"
    Y el "Itemplan Bolsa" contenedor se encuentra actualmente en estado "REGISTRADO"
    Cuando la contrata registra y crea exitosamente la PO de cotización del primer hijo
    Entonces el sistema actualiza automáticamente el estado del "Itemplan Bolsa" a "EN APROBACIÓN"
    Y emite la notificación "MSG-MAS-023" confirmando la promoción de la bolsa

  @idempotencia @itemplan_bolsa
  Escenario: Disparo único de cambio de estado en Itemplan Bolsa para hijos posteriores
    Dado que un "Itemplan Bolsa" ya fue promovido al estado "EN APROBACIÓN" por la cotización de su primer hijo
    Cuando se registra la cotización de un segundo o posterior Itemplan hijo asociado
    Entonces el sistema crea la PO del hijo sin alterar nuevamente el estado del "Itemplan Bolsa"

  @regla_bloqueante @unicidad_po
  Escenario: Bloqueo por intento de registrar más de una PO activa en la misma obra
    Dado que el Itemplan ya cuenta con una PO de Mano de Obra activa en estado no cancelado
    Cuando la contrata intenta procesar o crear una nueva PO para la estación "MOVIL"
    Entonces el sistema bloquea la transacción y emite el mensaje de error "MSG-MAS-021"

  @excepcion @po_cancelada
  Escenario: Habilitación de nueva cotización cuando la PO preexistente está cancelada
    Dado que el Itemplan cuenta con una PO previa de Mano de Obra en estado "Cancelado"
    Cuando la contrata procesa un archivo válido y presiona "Crear PO"
    Entonces el sistema no contabiliza la PO cancelada y permite registrar la nueva PO de cotización
```

---

## 8. Referencias Documentales y Trazabilidad

- **Macroproceso en Matriz Operacional:** `HL-112: Cotización de la obra` en [`02_contexto/matriz_procesos_operaciones.csv`](../../02_contexto/matriz_procesos_operaciones.csv)
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_mas_despliegue.csv`](../../02_contexto/matrices/matriz_mas_despliegue.csv) (Fila asignada: `HU-MAS-008`)
- **Flujo Oficial de Referencia:** [`02_contexto/flujos/mas_despliegue/obras_despliegue.md`](../../02_contexto/flujos/mas_despliegue/obras_despliegue.md) (`FLUJO-MAS-DESPLIEGUE`)
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/mas_despliegue.md`](../../01_glosario/reglas_negocio/mas_despliegue.md)
- **Glosario y Mensajes del Dominio:** [`01_glosario/dominios/mas_despliegue.md`](../../01_glosario/dominios/mas_despliegue.md)

