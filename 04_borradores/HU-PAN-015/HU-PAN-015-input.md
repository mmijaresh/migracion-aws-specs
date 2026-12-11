---
id: HU-PAN-015
title: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX
epic: HL-PAN-004 Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
  - HU-PAN-005
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-009
  - RN-PAN-010
  - RN-PAN-021
  - RN-GLO-001
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión Administrativa - Orden de Compra)  
> **Fecha de Traspaso:** 2026-11-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-015`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en la Ficha de Descomposición de la Épica Madre `HL-PAN-004`: Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra OPEX y CAPEX de Obra Madre).*
- **Título de la Historia:** Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX  
  *(✅ Título validado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el levantamiento funcional y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión Administrativa / Orden de Compra / Solicitud OC Item Madre (OPEX)  
  *(✅ Módulo indicado en el menú lateral de navegación administrativa).*
- **Rol de Usuario (Como):**  
  - Como **Gestor Administrativo / Analista de Finanzas OPEX**: Para consultar y auditar el historial completo de solicitudes de órdenes de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`) vinculadas a Obras Madre de gasto operativo (`OPEX`), verificando sus dimensiones contables específicas (`CeCo`, `Cuenta`, `Área Funcional` y `Línea OPEX`), la trazabilidad con SAP (`SolPed`, `Orden Compra`, `Código de Certificación`, `Contrato Marco`, `Código de Material`) y el cálculo financiero de equivalencia (`P`, `Q` y `P*Q`).  
  - Como **Auditor Interno / Control Financiero**: Para fiscalizar la correspondencia entre el costo total calculado de las obras y el costo registrado en SAP en cada transacción de gasto operativo, exportando la sábana contable de 28 columnas en formatos descargables sin riesgo de alterar los datos históricos.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Visualizar una bandeja tabular especializada en solicitudes de órdenes de compra de Obras Madre bajo presupuesto **OPEX** estructurada en 28 columnas técnico-contables, contar con un buscador rápido en tabla, un modal de filtrado por código de Obra Madre, selector de visibilidad de columnas, herramientas de exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y disparadores de acción en cada fila para consultar el desglose de posiciones SAP y, en las transacciones de certificación, inspeccionar sus obras hijas y descargar el documento PDF del acta oficial; operando al 100% en modalidad de solo lectura e idempotente.  
  *(✅ Elicitado a partir de la consola administrativa actual y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Asegurar la transparencia, trazabilidad contable y disponibilidad permanente del histórico financiero OPEX de Obras Madre en la nueva plataforma cloud, eliminando el riesgo de modificaciones accidentales sobre órdenes de compra o certificaciones cerradas y agilizando las auditorías financieras con SAP.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la gestión administrativa y financiera de PangeaCo, cada Obra Madre de gasto operativo (`OPEX`) atraviesa un ciclo económico frente a SAP respaldado por Solicitudes de Orden de Compra: inicia con una solicitud de `CREACION OC` para obtener la Cesta (`SolPed`) y la Orden de Compra inicial; si durante la liquidación de las obras hijas el monto ejecutado difiere del estimado inicial, se registra una solicitud de `EDICION OC` para ajustar el importe; finalmente, una vez que el Acta de Obra Madre completa su circuito de firmas digitales, se procesa la solicitud de `CERTIFICACION OC` con su código de certificación SAP (o `ANULACION POS. OC` si la obra fue dejada sin efecto). En el sistema anterior, esta bandeja combinaba la consulta contable con acciones operativas de atención manual y carga de archivos Excel. En la nueva plataforma sobre AWS, la bandeja se disponibiliza como una consola de auditoría financiera 100% de solo lectura, proyectando las 28 columnas contables y de equivalencia (`P`, `Q`, `P*Q`) de los subproyectos OPEX y suprimiendo todo control de edición o validación.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario inicia sesión en la plataforma con sus credenciales institucionales y token de seguridad activo (`HU-USR-001`), y navega desde el menú lateral izquierdo a través de la ruta funcional `Orden de Compra > Solicitud OC Item Madre`.
- **Paso posterior en la operación (✅ Entregado):**  
  Al cargarse la bandeja (o tras filtrar por un código de Obra Madre en el modal `Filtrar`), el usuario puede revisar las 28 columnas de cada transacción, expandir las columnas adicionales en pantallas compactas, exportar la tabla completa a `Excel`, `CSV`, `PDF`, `Copiar` o `Imprimir`, o presionar los botones de acción de una fila para abrir el modal de Detalle de Posiciones SAP (`HU-PAN-017`), consultar las Obras Hijas vinculadas (`HU-PAN-002`) o descargar el PDF del Acta Oficial (`HU-PAN-006`).
- **Premisa de Estado Operativo:**  
  La bandeja lista exclusivamente las solicitudes de órdenes de compra asociadas a subproyectos de tipo presupuesto **OPEX** (`RN-PAN-010`). En cumplimiento de la regla de gobernanza administrativa (`RN-PAN-008`), las solicitudes cuya transacción sea `CERTIFICACION OC` se listan únicamente cuando han completado satisfactoriamente el circuito de firmas digitales del acta (`Firma Completada / Atendido Gerente`). Toda consulta, búsqueda y exportación es estrictamente idempotente y de solo lectura (`RN-PAN-005`).

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md`](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera: "SOLICITUD OC ITEM MADRE"** | Título principal y miga de pan (`Bienvenido / Solicitud OC`) | **Sí** | Identifica visualmente la consola administrativa de solicitudes de orden de compra para presupuesto OPEX. | ✅ Dato entregado. |
| **Aviso de Orientación de Filtrado** | Banner informativo superior | No | Muestra la indicación: *"Podrá filtrar la tabla haciendo clic al botón en la parte inferior derecha, 'filtrar'"*. | ✅ Dato entregado. |
| **Buscador Rápido en Tabla** | Campo de texto libre (`Buscar registros...`) | No | Filtra dinámicamente las filas cargadas en la grilla por coincidencia parcial en cualquiera de sus columnas (código de obra madre, código de solicitud, orden de compra, SolPed, CeCo, cuenta, validador). | ✅ Dato entregado. |
| **Selector "Visibilidad de Columna"** | Botón desplegable con casillas de verificación | No | Permite al usuario activar o desactivar la visualización de cualquiera de las 28 columnas de la tabla según su necesidad de auditoría. | ✅ Dato entregado. |
| **Botones de Exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`)** | Barra de herramientas de exportación | No | Permite descargar o copiar las filas resultantes de la consulta incluyendo la totalidad de las columnas contables OPEX y trazabilidad SAP. | ✅ Dato entregado. |
| **Botón Flotante "Filtrar"** | Botón circular de acceso rápido (esquina inferior derecha) | No | Abre la ventana modal `FILTRAR` para acotar la consulta por código de Obra Madre. | ✅ Dato entregado. |
| **Modal Filtrar: Campo "Itemplan"** | Campo de texto (`Ingresar Itemplan`) | No | Permite digitar el código de la Obra Madre (ej. `M-EXT-24-06-001`), limpiando automáticamente guiones bajos residuales si los hubiera. Si se deja vacío y se presiona `Aceptar`, recarga el listado completo OPEX. | ✅ Dato entregado. |
| **Modal Filtrar: Botones "Aceptar" y "Cerrar"** | Botones de acción primaria y secundaria | **Sí** | `Aceptar` ejecuta la consulta filtrada mostrando el indicador de carga (`Cargando`) y refresca la grilla; `Cerrar` descarta el modal manteniendo el listado actual. | ✅ Dato entregado. |
| **Columna 01: "Acción"** | Contenedor de botones de acción por fila (+ botón expansor responsivo) | **Sí** | En todas las filas muestra el botón `Ver Detalle` (ícono de sobre con documento, `HU-PAN-017`). Adicionalmente, cuando la transacción es `CERTIFICACION OC`, habilita el botón `Descargar acta` (ícono de descarga, visible si la obra madre cuenta con acta registrada, `HU-PAN-006`) y el botón `Ver itemplans hijos` (ícono de almacén, `HU-PAN-002`). | ✅ Dato entregado. (Solo lectura). |
| **Columna 02: "Item plan Madre"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código identificador único de la Obra Madre (ej. `M-EXT-24-06-001`, `M-EXT-24-09-001`). | ✅ Dato entregado. |
| **Columna 03: "Solicitud"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código único de la solicitud de orden de compra (ej. `OP-2024-06-00002`, `OP-2024-11-00009`, `OP-2024-11-00010`). | ✅ Dato entregado. |
| **Columna 04: "Transaccion"** | Columna tabular / Etiqueta textual | **Sí** | Indica el tipo de solicitud de orden de compra: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC` o `ANULACION POS. OC`. | ✅ Dato entregado. |
| **Columna 05: "Proyecto"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la descripción del proyecto asociado al subproyecto de la solicitud (ej. `PLAN 2024`). | ✅ Dato entregado. |
| **Columna 06: "Estado"** | Columna tabular / Etiqueta de estado | **Sí** | Muestra el estado administrativo de la solicitud (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`). | ✅ Dato entregado. |
| **Columna 07: "Subproyecto"** | Columna tabular / Texto descriptivo | **Sí** | Muestra el nombre del subproyecto de gasto operativo (ej. `LIMPIEZA`). | ✅ Dato entregado. |
| **Columna 08: "EECC"** | Columna tabular / Texto descriptivo | **Sí** | Muestra el nombre de la Empresa Colaboradora / proveedor asignado (ej. `PANGEA`). | ✅ Dato entregado. |
| **Columna 09: "Ceco"** *(Exclusiva OPEX)* | Columna tabular / Código contable | **Sí** | Muestra el código del Centro de Costo de imputación OPEX (ej. `55005151`). | ✅ Dato entregado. |
| **Columna 10: "Cuenta"** *(Exclusiva OPEX)* | Columna tabular / Código contable | **Sí** | Muestra el número de Cuenta Contable OPEX (ej. `6220104000`). | ✅ Dato entregado. |
| **Columna 11: "Área funcional"** *(Exclusiva OPEX)* | Columna tabular / Código contable | **Sí** | Muestra el código del Área Funcional OPEX (ej. `90030030`). | ✅ Dato entregado. |
| **Columna 12: "Linea opex"** *(Exclusiva OPEX)* | Columna tabular / Texto descriptivo | **Sí** | Muestra la descripción de la Línea OPEX asociada (ej. `Opex03587`). Si un registro histórico no tuviera línea asignada, muestra guion o vacío sin excluir la fila. | ✅ Dato entregado. |
| **Columna 13: "Costo Total"** | Columna tabular / Importe numérico formateado | **Sí** | Muestra la sumatoria de los costos de mano de obra de las posiciones asociadas a la solicitud con separador de miles y dos decimales (ej. `196,517.07`, `72,581.52`). | ✅ Dato entregado. |
| **Columna 14: "Costo Sap"** | Columna tabular / Importe numérico decimal | **Sí** | Muestra el importe validado y registrado en SAP para la solicitud (ej. `196517.07`, `149764.50`, `0.00`). | ✅ Dato entregado. |
| **Columna 15: "Plan"** | Columna tabular / Texto corto | **Sí** | Muestra el identificador de plan de la solicitud (ej. `PLAN`). | ✅ Dato entregado. |
| **Columna 16: "Fecha creacion"** | Columna tabular / Fecha y hora (`DD-MM-AAAA HH:mm:ss`) | **Sí** | Muestra la fecha y hora exacta en que se generó la solicitud (corrigiendo el formato de minutos para reflejar la hora real almacenada). | ✅ Dato entregado. |
| **Columna 17: "Usua Valida"** | Columna tabular / Texto descriptivo | No | Muestra el nombre completo del usuario administrativo que validó/atendió la solicitud (ej. `Percy Josias Ramos`, `JAVIER BERNEDO`). Vacío si aún no fue atendida. | ✅ Dato entregado. |
| **Columna 18: "Fecha Valida"** | Columna tabular / Fecha y hora | No | Muestra la estampa temporal en que la solicitud fue atendida y validada. | ✅ Dato entregado. |
| **Columna 19: "SolPed"** | Columna tabular / Código SAP | No | Muestra el número de Solicitud de Pedido / Cesta SAP (ej. `8956798`, `9142041`). | ✅ Dato entregado. |
| **Columna 20: "Orden Compra"** | Columna tabular / Código SAP | No | Muestra el número de Orden de Compra SAP emitida (ej. `9405409490`, `9405560832`). | ✅ Dato entregado. |
| **Columna 21: "Cod. Certificacion"** | Columna tabular / Código SAP | No | Muestra el código de certificación / hoja de entrada de servicios SAP en solicitudes de tipo `CERTIFICACION OC` atendidas (ej. `5044762651`, `5044774987`). | ✅ Dato entregado. |
| **Columna 22: "Fecha Cancelado"** | Columna tabular / Fecha y hora | No | Muestra la fecha de cancelación en caso de solicitudes anuladas. | ✅ Dato entregado. |
| **Columna 23: "Situacion"** | Columna tabular / Texto descriptivo | No | Muestra el estatus o situación complementaria de la solicitud si estuviera registrado. | ✅ Dato entregado. |
| **Columna 24: "Contrato Marco"** | Columna tabular / Código contractual | **Sí** | Muestra el número de Contrato Marco asociado a la Obra Madre (ej. `3300275213`). | ✅ Dato entregado. |
| **Columna 25: "Código de material"** | Columna tabular / Código SAP | **Sí** | Muestra el código de material SAP configurado en el contrato de la Obra Madre (ej. `5000025716`). | ✅ Dato entregado. |
| **Columna 26: "P"** | Columna tabular / Importe numérico decimal | **Sí** | Muestra el precio unitario contractual (`Preciario`) de la Obra Madre (ej. `43.41`). | ✅ Dato entregado. |
| **Columna 27: "Q"** | Columna tabular / Cantidad decimal calculada | **Sí** | Muestra la cantidad equivalente calculada dividiendo el `Costo Total` entre el precio unitario `P` redondeada a 2 decimales (`RN-PAN-009`, ej. `4527.00`, `1672.00`). Si `P` fuera `0` o nulo, muestra `0.00`. | ✅ Dato entregado. |
| **Columna 28: "P*Q"** | Columna tabular / Importe numérico formateado | **Sí** | Muestra el monto total equivalente (`Costo Total` = `P * Q` consolidado de las posiciones de la solicitud, ej. `196,517.07`, `72,581.52`). | ✅ Dato entregado. |
| **Paginación e Indicador de Registros** | Controles de paginación inferior | **Sí** | Muestra el contador (`Mostrando X de Y de un total de Z registros`), selector de tamaño de página y botones de navegación entre páginas. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Botón de acción "Validar Solicitud" (ícono de check) y ventana modal "ATENDER SOLICITUD" para registrar `SolPed`, `OC`, `Posición` y `Costo SAP` en solicitudes de creación de OC.
> - Acción y ventana modal para validar solicitudes de edición de OC e ingresar el nuevo `Costo SAP`.
> - Acción y ventana modal para atender solicitudes de certificación de OC e ingresar el `Código Certificación` pasando las obras y órdenes de pedido a estado certificado.
> - Acción de reversión manual de solicitudes de certificación a estado pendiente ("Pasar a Pdt").
> - Botón en el menú flotante y ventana modal "CERTIFICACIÓN A PDT." para carga masiva de archivos Excel de órdenes de compra.
> - Consulta de solicitudes de presupuesto CAPEX (`PEP1` y `PEP2`), la cual se especifica de forma dedicada en la historia hermana `HU-PAN-016`.
> - Especificación interna del modal "DETALLE SOLICITUD" (7 columnas de posiciones SAP), la cual se detalla en la historia `HU-PAN-017`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Toda solicitud listada expone el código de su Obra Madre rectora (`Item plan Madre`) y, en transacciones de certificación, permite consultar el desglose de sus Obras Hijas vinculadas. | ✅ Validado. |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | Las solicitudes de orden de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`) y sus importes (`Costo Total`, `Costo Sap`, `SolPed`, `Orden Compra`, `Cod. Certificacion`) se consolidan sobre la Obra Madre. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La carga de la bandeja OPEX, el filtrado por Obra Madre y la exportación son 100% de solo lectura e idempotentes, prohibiéndose cualquier mutación de estados o importes. | ✅ Validado. |
| **`RN-PAN-008`** | **Visibilidad de Solicitudes de Certificación OC Condicionada a Firma Completa** | Las solicitudes cuya transacción sea `CERTIFICACION OC` solo se incluyen en la bandeja cuando han completado el circuito de firmas digitales del acta (`Firma Completada / Atendido Gerente`). Las solicitudes de creación, edición y anulación se listan sin restricción de firma. | ✅ Validado. |
| **`RN-PAN-009`** | **Cálculo Financiero de Equivalencia `P`, `Q` y `P*Q` en Solicitudes OC** | El `Costo Total` (`P*Q`) equivale a la suma del costo unitario de mano de obra de las posiciones vinculadas a la solicitud; `P` es el preciario unitario de la Obra Madre, y `Q` se calcula como `ROUND(Costo Total / P, 2)` (retornando `0.00` si `P` es cero o nulo). | ✅ Validado. |
| **`RN-PAN-010`** | **Segregación Presupuestaria y Contable OPEX vs. CAPEX** | Esta bandeja filtra exclusivamente las solicitudes cuyos subproyectos pertenecen al tipo de presupuesto **OPEX**, exponiendo de forma obligatoria las 4 columnas contables operativas: `Ceco`, `Cuenta`, `Área funcional` y `Linea opex`. | ✅ Validado. |
| **`RN-PAN-021`** | **Desglose de Posiciones SAP y Acciones Contextuales de Certificación** | Cada fila provee el botón `Ver Detalle` (`HU-PAN-017`), y exclusivamente las filas de tipo `CERTIFICACION OC` habilitan los botones contextuales para `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`). | ✅ Validado. |
| **`RN-GLO-001`** | **Transición Observable de Estados** | Los estados de la solicitud (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`) se exponen como información histórica auditable sin permitir transiciones manuales. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de confirmación transaccional por tratarse de una bandeja 100% de consulta histórica de solo lectura).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación de guardado en alcance Read-Only).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-023`: *"No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."* (Estado vacío cuando el código de Obra Madre ingresado en el filtro no registra solicitudes OPEX).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
  - `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."*
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Administrativa de Solicitud OC Item Madre (OPEX) en Sistema Legacy
* **Archivo local:** [`assets/administrativo_orden_compra_solicitud_opex_pangeaco.png`](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla real del módulo administrativo `SOLICITUD OC ITEM MADRE` (presupuesto OPEX). Se observa el menú lateral con la opción activa `ORDEN DE COMPRA > SOLICITUD OC ITEM MADRE`, la barra de herramientas con el buscador `Buscar registros...`, el selector `Visibilidad de Columna` y los botones `PDF`, `Excel`, `CSV`, `Copiar` e `Imprimir`. En la grilla se aprecian los 15 registros históricos OPEX (obras `M-EXT-24-06-001`, `M-EXT-24-09-001`, `M-EXT-24-10-001`, `M-EXT-24-11-002`) mostrando la secuencia de transacciones `CREACION OC`, `EDICION OC` y `CERTIFICACION OC`, las columnas contables `Ceco` (`55005151`), `Cuenta` (`6220104000`), `Área funcional` (`90030030`), `Linea opex` (`Opex03587`), `Costo Total`, `Costo Sap`, `Plan`, `Fecha creacion` y `Usua Valida`, el botón expansor `+` para visualizar las columnas restantes (`Fecha Valida` hasta `P*Q`), los 3 botones de acción en las filas de `CERTIFICACION OC` (sobre, descarga de acta y almacén de hijos) y el botón flotante azul de filtro en la esquina inferior derecha.
* **Comportamiento esperado en el nuevo sistema:** Implementar la bandeja en Angular 17+ sobre el backend Java 21 (Framework GENESIS / Spring Boot 3) manteniendo las 28 columnas contables y SAP, el filtrado por Obra Madre, la exportación completa y los disparadores de auditoría en modo 100% de solo lectura.

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar mockup To-Be en Figma alineado al Design System de GESOSIS.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/getSolicitudOcItemMadre`  
- **Jira / Ticket Origen:** `HL-PAN-004 / HU-PAN-015`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md`](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 15, `HU-PAN-015`).  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).
