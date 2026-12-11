---
id: HU-PAN-017
title: Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación
epic: HL-PAN-004 Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-015
  - HU-PAN-016
  - HU-PAN-002
  - HU-PAN-006
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-009
  - RN-PAN-012
  - RN-PAN-021
status: Validado_Funcional
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión Administrativa - Detalle de Solicitud OC)  
> **Fecha de Traspaso:** 2026-11-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-017`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en la Ficha de Descomposición de la Épica Madre `HL-PAN-004`: Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra OPEX y CAPEX de Obra Madre).*
- **Título de la Historia:** Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación  
  *(✅ Título validado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el levantamiento funcional y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión Administrativa / Orden de Compra / Solicitud OC Item Madre (OPEX y CAPEX)  
  *(✅ Componente transversal a las dos bandejas administrativas de Solicitudes OC).*
- **Rol de Usuario (Como):**  
  - Como **Gestor Administrativo / Analista de Finanzas OPEX o CAPEX**: Para inspeccionar el desglose de posiciones SAP que componen una Solicitud de Orden de Compra (`Itemplan`, `Subproyecto`, `Nombre Proyecto`, `Costo MO`, `SolPed`, `OC` y `Posición`), y en aquellas solicitudes correspondientes a `CERTIFICACION OC`, acceder directamente desde la misma fila a la consulta de Obras Hijas vinculadas y a la descarga del PDF del Acta Oficial de Obra Madre.  
  - Como **Auditor Financiero / Auditor SAP**: Para verificar la correspondencia exacta entre la posición de la orden de compra en SAP, el costo unitario de mano de obra asignado a la posición y los sustentos de certificación (obras hijas liquidadas/certificadas y acta firmada) sin riesgo de modificar los registros históricos.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Disponer en cada fila de las bandejas de Solicitudes OC OPEX (`HU-PAN-015`) y CAPEX (`HU-PAN-016`) del botón de acción `Ver Detalle` que despliegue la ventana modal `DETALLE SOLICITUD` con la tabla de 7 columnas de posiciones SAP, contar con herramientas de búsqueda, paginación y exportación dentro del modal, e integrar en las filas de `CERTIFICACION OC` la invocación reutilizable del modal de `Itemplans Hijas` (`HU-PAN-002`) y la descarga segura del `Acta Oficial` (`HU-PAN-006`); operando al 100% en modalidad de solo lectura.  
  *(✅ Elicitado a partir de la funcionalidad actual y los lineamientos de diseño modular DRY).*
- **Valor / Beneficio (Para):** Completar el circuito de auditoría financiera desde la bandeja contable hasta el nivel atómico de posición SAP y sus sustentos documentales de certificación, evitando duplicar desarrollos mediante la reutilización de componentes transversales y garantizando la inmutabilidad de la información histórica.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la gestión administrativa de Órdenes de Compra de PangeaCo, cada solicitud (`OP-YYYY-MM-XXXXX`) agrupa una o más posiciones presupuestarias vinculadas a Obras Madre, donde cada posición registra su propio monto de mano de obra (`Costo MO`) y su número de posición dentro de la Orden de Compra SAP (`Posición`, ej. `1`). Tanto en la bandeja OPEX como en la bandeja CAPEX, el analista financiero necesita abrir el modal `DETALLE SOLICITUD` para verificar qué Obras Madre y posiciones integran el `Costo Total` de la solicitud. Adicionalmente, cuando la fila auditada corresponde a una transacción de `CERTIFICACION OC`, el auditor requiere verificar inmediatamente las Obras Hijas que sustentan dicho monto y descargar el PDF del Acta Oficial firmada, sin tener que abandonar la bandeja administrativa de órdenes de compra.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra consultando la Bandeja de Solicitudes OC de Obra Madre OPEX (`HU-PAN-015`) o CAPEX (`HU-PAN-016`) y localiza la fila de la solicitud que desea auditar en detalle.
- **Paso posterior en la operación (✅ Entregado):**  
  1. Si presiona el botón `Ver Detalle` (ícono de sobre con documento), el sistema despliega la ventana modal `DETALLE SOLICITUD` con las 7 columnas de posiciones SAP; el usuario puede buscar, exportar la tabla del modal o presionar `Cerrar` para volver a la bandeja.  
  2. Si la fila es de tipo `CERTIFICACION OC` y presiona el botón `Ver itemplans hijos` (ícono de almacén), el sistema despliega el modal reutilizado de Obras Hijas (`HU-PAN-002`) con sus montos, total consolidado y acceso a evidencias de campo (`HU-PAN-010`).  
  3. Si la fila es de tipo `CERTIFICACION OC` y presiona el botón `Descargar acta` (ícono de descarga), el sistema descarga de forma segura el documento PDF del Acta Oficial de la Obra Madre desde el almacenamiento cloud (`HU-PAN-006`).
- **Premisa de Estado Operativo:**  
  El botón `Ver Detalle` se encuentra disponible para el 100% de las solicitudes listadas (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`). Los botones `Ver itemplans hijos` y `Descargar acta` se habilitan exclusivamente cuando el tipo de transacción de la fila es `CERTIFICACION OC` (`RN-PAN-021`), estando además el botón de descarga de acta condicionado a que la Obra Madre cuente con ruta de archivo de acta registrada (`RN-PAN-012`). Todas las consultas y descargas son 100% idempotentes y de solo lectura (`RN-PAN-005`).

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md`](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Botón de Fila: "Ver Detalle"** | Botón de acción con ícono de sobre y documento | **Sí** | Visible en todas las filas de las bandejas OPEX (`HU-PAN-015`) y CAPEX (`HU-PAN-016`). Al hacer clic, consulta las posiciones asociadas al código de solicitud de la fila y abre la ventana modal `DETALLE SOLICITUD`. | ✅ Dato entregado. |
| **Ventana Modal: "DETALLE SOLICITUD"** | Diálogo modal emergente a pantalla amplia | **Sí** | Presenta encabezado con título centrado `DETALLE SOLICITUD`, botón superior derecho de cierre (`X`), cuerpo contenedor con la grilla de posiciones SAP y pie de modal con botón secundario `Cerrar`. | ✅ Dato entregado. |
| **Barra de Herramientas del Modal Detalle** | Buscador rápido, selector de columnas y botones de exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) | No | Inicializada sobre la tabla del modal para permitir filtrar o exportar las posiciones SAP de la solicitud consultada. | ✅ Dato entregado. |
| **Columna Modal 01: "ITEMPLAN"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código único de la Obra Madre vinculada a la posición de la solicitud (ej. `M-EXT-24-06-001`, `M-EXT-24-10-002`). | ✅ Dato entregado. |
| **Columna Modal 02: "SUBPROYECTO"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la descripción del subproyecto al que pertenece la Obra Madre (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). | ✅ Dato entregado. |
| **Columna Modal 03: "NOMBRE PROYECTO"** | Columna tabular / Texto descriptivo | **Sí** | Muestra el nombre o denominación funcional del plan/obra madre (ej. `LIMPIEZA JUNIO`, `cableado edificios 2024`). | ✅ Dato entregado. |
| **Columna Modal 04: "COSTO MO"** | Columna tabular / Importe numérico formateado | **Sí** | Muestra el costo unitario de mano de obra de la posición con separador de miles y dos decimales (ej. `196,517.07`, `72,581.52`, `954,534.10`). La suma de esta columna coincide con el `Costo Total` (`P*Q`) de la fila en la bandeja principal (`RN-PAN-009`). | ✅ Dato entregado. |
| **Columna Modal 05: "SOLPED"** | Columna tabular / Código SAP | No | Muestra el número de Solicitud de Pedido / Cesta SAP asociado a la solicitud (ej. `8956798`, `9216351`). Si no registra cesta en esa transacción, se muestra vacío. | ✅ Dato entregado. |
| **Columna Modal 06: "OC"** | Columna tabular / Código SAP | No | Muestra el número de Orden de Compra SAP asociado a la solicitud (ej. `9405409490`, `9405619703`). | ✅ Dato entregado. |
| **Columna Modal 07: "POSICION"** | Columna tabular / Texto numérico/alfanumérico | **Sí** | Muestra el número de posición dentro de la Orden de Compra SAP (ej. `1`). | ✅ Dato entregado. |
| **Estado Vacío del Modal Detalle** | Contenedor informativo en tabla | No | Si por alguna inconsistencia histórica una solicitud no registrara posiciones asociadas, muestra el mensaje informativo `MSG-PAN-024`. | ✅ Dato entregado. |
| **Botón "Cerrar" (Modal Detalle)** | Botón secundario en pie de modal | **Sí** | Cierra la ventana modal `DETALLE SOLICITUD` y retorna el foco a la bandeja principal sin recargar la página. | ✅ Dato entregado. |
| **Botón Contextual de Fila: "Ver itemplans hijos"** | Botón de acción con ícono de almacén | Condicional | Se renderiza en la columna `Acción` de las bandejas OPEX y CAPEX **exclusivamente cuando la transacción de la fila es `CERTIFICACION OC`** (`RN-PAN-021`). Al hacer clic, invoca el modal transversal `ITEMPLANS HIJAS` (`HU-PAN-002`) mostrando el código de la Obra Madre en el subtítulo, el listado de obras hijas (`ITEMPLAN`, `FECHA REGISTRO`, `ESTADO`, `CANTIDAD`, `PRECIO`, `MONTO`, botón `Evidencia`) y la sumatoria total inferior. | ✅ Dato entregado. |
| **Botón Contextual de Fila: "Descargar acta"** | Botón de acción con ícono de descarga | Condicional | Se renderiza en la columna `Acción` de las bandejas OPEX y CAPEX **exclusivamente cuando la transacción de la fila es `CERTIFICACION OC` y la Obra Madre cuenta con documento de acta registrado** (`RN-PAN-012`, `RN-PAN-021`). Al hacer clic, ejecuta la descarga segura del archivo PDF del Acta Oficial desde el almacenamiento cloud (`HU-PAN-006`). | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Ventana modal editable "ATENDER SOLICITUD" con campos de entrada (`input`) para digitar o modificar `SOLPED`, `OC`, `POSICION` y `COSTO SAP` y botón "Guardar".
> - Botón alternativo obsoleto de generación dinámica de acta en PDF sin firmas físicas (en el sistema actual ya se encuentra desactivado en favor de la descarga del acta firmada custodiada en almacenamiento cloud).
> - Edición o eliminación de posiciones SAP o modificación de montos de obras hijas.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | En las transacciones de certificación de OC, el botón `Ver itemplans hijos` permite navegar desde la solicitud financiera de la Obra Madre hacia las Obras Hijas que sustentan la ejecución física. | ✅ Validado. |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | El modal `DETALLE SOLICITUD` evidencia el vínculo directo entre la Obra Madre, su subproyecto, el costo de mano de obra de la posición y los documentos de compra SAP (`SolPed`, `OC`, `Posición`). | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La apertura del modal de detalle de posiciones, la consulta de obras hijas y la descarga del acta oficial son operaciones 100% de solo lectura e idempotentes. | ✅ Validado. |
| **`RN-PAN-008`** | **Visibilidad de Solicitudes de Certificación OC Condicionada a Firma Completa** | Toda fila de `CERTIFICACION OC` visible en la bandeja ya cuenta con su circuito de firmas completo, habilitando la auditoría de sus posiciones, obras hijas y acta firmada. | ✅ Validado. |
| **`RN-PAN-009`** | **Cálculo Financiero de Equivalencia `P`, `Q` y `P*Q` en Solicitudes OC** | La suma de la columna `COSTO MO` de las posiciones mostradas en el modal `DETALLE SOLICITUD` constituye exactamente el `Costo Total` (`P*Q`) exhibido en la bandeja principal. | ✅ Validado. |
| **`RN-PAN-012`** | **Disponibilidad y Descarga Segura de Documento de Acta Oficial de Obra Madre** | El botón de descarga de acta en las filas de `CERTIFICACION OC` solo se habilita cuando existe el archivo de acta registrado en almacenamiento cloud y realiza la descarga mediante un canal seguro de solo lectura. | ✅ Validado. |
| **`RN-PAN-021`** | **Desglose de Posiciones SAP y Acciones Contextuales de Certificación en Solicitudes OC** | Gobierna las 7 columnas obligatorias del modal `DETALLE SOLICITUD` (`ITEMPLAN`, `SUBPROYECTO`, `NOMBRE PROYECTO`, `COSTO MO`, `SOLPED`, `OC`, `POSICION`) y la habilitación exclusiva de los botones `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`) en las filas de `CERTIFICACION OC`. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - `MSG-PAN-007`: *"Iniciando descarga segura del documento de acta oficial..."* (Al presionar el botón de descarga de acta en una fila de certificación).
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación transaccional en alcance de solo lectura).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-024`: *"La solicitud de orden de compra seleccionada no registra posiciones detalladas en el repositorio histórico."*
  - `MSG-PAN-002`: *"La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."*
  - `MSG-PAN-008`: *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."*
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Disparadores de Detalle de Posiciones SAP, Hijos y Acta en Bandeja OPEX
* **Archivo local:** [`assets/administrativo_orden_compra_solicitud_opex_pangeaco.png`](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  En la columna `Acción` de la grilla OPEX se observa cómo en las filas de `CREACION OC` y `EDICION OC` aparece únicamente el botón con ícono de sobre (`Ver Detalle`), mientras que en las filas de `CERTIFICACION OC` (`OP-2024-11-00010`, `OP-2024-11-00008`, `OP-2024-11-00004`) se despliegan los 3 botones de auditoría: `Ver Detalle` (sobre), `Descargar acta` (bandeja con flecha de descarga) y `Ver itemplans hijos` (almacén).
* **Comportamiento esperado en el nuevo sistema:** Conservar exactamente esta lógica contextual de acciones de solo lectura en Angular 17+, abriendo el modal `DETALLE SOLICITUD` con sus 7 columnas (`ITEMPLAN`, `SUBPROYECTO`, `NOMBRE PROYECTO`, `COSTO MO`, `SOLPED`, `OC`, `POSICION`) y reutilizando los componentes de Obras Hijas (`HU-PAN-002`) y descarga de Acta (`HU-PAN-006`).

### Referencia Visual 02: Disparadores de Detalle de Posiciones SAP, Hijos y Acta en Bandeja CAPEX
* **Archivo local:** [`assets/administrativo_orden_compra_solicitud_capex_pangeaco.png`](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  En la grilla CAPEX se verifica el mismo comportamiento transversal: las filas de `CREACION OC`, `EDICION OC` y `ANULACION POS. OC` muestran el botón `Ver Detalle`, y la fila de `CERTIFICACION OC` (`OP-2025-03-00002` de la obra `M-EXT-24-10-002`) habilita los 3 botones (`Ver Detalle`, `Descargar acta` y `Ver itemplans hijos`).
* **Comportamiento esperado en el nuevo sistema:** Reutilizar el mismo componente modal `DETALLE SOLICITUD` tanto desde la bandeja OPEX como desde la bandeja CAPEX.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/getDetalleSolicitudOcItemMadre` y `/dashboard/capex/getDetalleSolicitudOcItemMadre`  
- **Jira / Ticket Origen:** `HL-PAN-004 / HU-PAN-017`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md`](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 17, `HU-PAN-017`).  
- **Historias Pre-requisito Relacionadas:** [`04_borradores/HU-PAN-015/HU-PAN-015-input.md`](../HU-PAN-015/HU-PAN-015-input.md), [`04_borradores/HU-PAN-016/HU-PAN-016-input.md`](../HU-PAN-016/HU-PAN-016-input.md), [`04_borradores/HU-PAN-002/HU-PAN-002-input.md`](../HU-PAN-002/HU-PAN-002-input.md) y [`04_borradores/HU-PAN-006/HU-PAN-006-input.md`](../HU-PAN-006/HU-PAN-006-input.md).  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).
