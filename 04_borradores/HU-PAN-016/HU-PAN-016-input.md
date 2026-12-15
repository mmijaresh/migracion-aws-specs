---
id: HU-PAN-016
title: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX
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
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión Administrativa - Orden de Compra CAPEX)  
> **Fecha de Traspaso:** 2026-11-16  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-016`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en la Ficha de Descomposición de la Épica Madre `HL-PAN-004`: Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra OPEX y CAPEX de Obra Madre).*
- **Título de la Historia:** Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX  
  *(✅ Título validado en el Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el levantamiento funcional y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** Gestión Administrativa / Orden de Compra / Solicitud OC Item Madre CAPEX  
  *(✅ Módulo indicado en el menú lateral de navegación administrativa).*
- **Rol de Usuario (Como):**  
  - Como **Gestor Administrativo / Analista de Finanzas e Inversión CAPEX**: Para consultar y auditar bajo control de permiso específico las solicitudes de órdenes de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`) vinculadas a Obras Madre de inversión de capital (`CAPEX`), verificando sus elementos de estructura de proyecto (`PEP1` y `PEP2`), la trazabilidad con SAP (`SolPed`, `Orden Compra`, `Código de Certificación`, `Contrato Marco`, `Código de Material`) y la fórmula de equivalencia (`P`, `Q` y `P*Q`).  
  - Como **Auditor Interno / Control de Inversiones SAP**: Para conciliar los importes estimados, editados, certificados o anulados contra los elementos PEP de inversión en SAP y exportar el reporte completo de 26 columnas con garantía de inmutabilidad.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC del dominio).*
- **Acción / Necesidad (Quiero):** Acceder mediante autorización específica de gestión de órdenes de compra CAPEX a una bandeja tabular de 26 columnas que liste exclusivamente las solicitudes de órdenes de compra de Obras Madre bajo presupuesto **CAPEX**, exponiendo los elementos de inversión `PEP1` y `PEP2`, buscador rápido, filtro modal por código de Obra Madre, selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y botones de acción por fila para abrir el detalle de posiciones SAP y, en transacciones de certificación, consultar las obras hijas y descargar el PDF del acta; operando al 100% en modo de solo lectura.  
  *(✅ Elicitado a partir de la consola administrativa CAPEX actual y los lineamientos de migración).*
- **Valor / Beneficio (Para):** Proveer control y trazabilidad financiera sobre la ejecución de presupuestos de capital (`CAPEX`) e imputaciones `PEP` de las Obras Madre históricas en AWS, protegiendo el acceso mediante permisos específicos y garantizando cero alteraciones de registros cerrados.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  A diferencia de las obras de mantenimiento y gasto operativo (`OPEX`), los subproyectos de inversión de capital (`CAPEX`, como el despliegue de `CABLEADO DE EDIFICIOS (CV)`) se imputan contablemente en SAP contra Elementos del Plan de Estructura de Proyecto (`PEP1` y `PEP2`). En PangeaCo, el ciclo de órdenes de compra de una Obra Madre CAPEX registra transacciones de `CREACION OC`, ajustes mediante `EDICION OC`, liberaciones de pago vía `CERTIFICACION OC` (una vez firmada el acta) y bajas mediante `ANULACION POS. OC` cuando una obra es cancelada. El acceso a esta bandeja se encuentra restringido por un permiso específico de gestión de órdenes de compra CAPEX. En la migración hacia GESOSIS en AWS, se preserva esta segregación de seguridad y de estructura de columnas (26 columnas que incluyen `PEP1` y `PEP2` en lugar de las 4 columnas OPEX), eliminando todos los controles legacy de atención y edición manual.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario autenticado que cuenta con el permiso de acceso al módulo de órdenes de compra CAPEX ingresa desde el menú lateral izquierdo a la opción `Orden de Compra > Solicitud OC Item Madre CAPEX`.
- **Paso posterior en la operación (✅ Entregado):**  
  Con el listado CAPEX cargado en pantalla (o filtrado por un código puntual de Obra Madre mediante el modal `Filtrar`), el usuario audita las 26 columnas de inversión y SAP, exporta el reporte consolidado (`Excel`, `CSV`, `PDF`, `Copiar`, `Imprimir`), o pulsa los botones de acción de la fila para inspeccionar el modal de Detalle de Posiciones SAP (`HU-PAN-017`), revisar las Obras Hijas (`HU-PAN-002`) o descargar el PDF del Acta Oficial (`HU-PAN-006`).
- **Premisa de Estado Operativo:**  
  El acceso a la vista y al servicio de datos exige contar con el permiso específico de consulta de órdenes de compra CAPEX (`RN-PAN-010`). La bandeja proyecta únicamente solicitudes cuyos subproyectos corresponden a presupuesto **CAPEX**, y para las transacciones de `CERTIFICACION OC` exige que el circuito de firmas digitales del acta se encuentre completado (`RN-PAN-008`). Toda operación es 100% de solo lectura e idempotente (`RN-PAN-005`).

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md`](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Control de Autorización de Acceso CAPEX** | Validación de seguridad de ruta y servicio | **Sí** | Verifica que el perfil/rol del usuario posea el permiso específico de acceso a la bandeja de órdenes de compra CAPEX (`RN-PAN-010`). Si no posee el permiso, bloquea el acceso y redirige o informa acceso denegado. | ✅ Dato entregado. |
| **Cabecera: "SOLICITUD OC ITEM MADRE CAPEX"** | Título principal en mayúsculas y miga de pan | **Sí** | Identifica visualmente la consola administrativa dedicada al presupuesto de inversión CAPEX. | ✅ Dato entregado. |
| **Aviso de Orientación de Filtrado** | Banner informativo superior | No | Muestra la indicación: *"Podrá filtrar la tabla haciendo clic al botón en la parte inferior derecha, 'filtrar'"*. | ✅ Dato entregado. |
| **Buscador Rápido en Tabla** | Campo de texto libre (`Buscar registros...`) | No | Filtra en tiempo real las filas cargadas en la grilla CAPEX por cualquier coincidencia (código de obra madre, solicitud, PEP1, PEP2, SolPed, Orden de Compra, validador). | ✅ Dato entregado. |
| **Selector "Visibilidad de Columna"** | Botón desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente cualquiera de las 26 columnas de la grilla CAPEX. | ✅ Dato entregado. |
| **Botones de Exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`)** | Barra de herramientas de exportación | No | Genera y descarga o copia el reporte tabular con las 26 columnas de inversión CAPEX y trazabilidad SAP. | ✅ Dato entregado. |
| **Botón Flotante "Filtrar" y Modal "FILTRAR"** | Botón flotante inferior derecho y diálogo modal | No | Abre la ventana modal con el campo de texto `Itemplan` (`Ingresar Itemplan`) y los botones `Aceptar` y `Cerrar` para filtrar las solicitudes CAPEX de una Obra Madre específica. | ✅ Dato entregado. |
| **Columna 01: "Acción"** | Contenedor de botones de acción por fila (+ expansor responsivo) | **Sí** | En todas las filas muestra el botón `Ver Detalle` (ícono de sobre, `HU-PAN-017`). En las filas cuya transacción es `CERTIFICACION OC`, muestra adicionalmente el botón `Descargar acta` (ícono de descarga, activo cuando registra acta, `HU-PAN-006`) y el botón `Ver itemplans hijos` (ícono de almacén, `HU-PAN-002`). | ✅ Dato entregado. (Solo lectura). |
| **Columna 02: "Item plan Madre"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código identificador único de la Obra Madre CAPEX (ej. `M-EXT-24-10-002`, `M-EXT-24-11-001`). | ✅ Dato entregado. |
| **Columna 03: "Solicitud"** | Columna tabular / Texto alfanumérico | **Sí** | Muestra el código único de la solicitud de orden de compra (ej. `OP-2024-10-00002`, `OP-2025-03-00001`, `OP-2025-03-00002`, `OP-2025-01-00001`). | ✅ Dato entregado. |
| **Columna 04: "Transaccion"** | Columna tabular / Etiqueta textual | **Sí** | Muestra el tipo de transacción de la solicitud: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC` o `ANULACION POS. OC`. | ✅ Dato entregado. |
| **Columna 05: "Proyecto"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la descripción del proyecto asociado (ej. `PLAN 2024`). | ✅ Dato entregado. |
| **Columna 06: "Estado"** | Columna tabular / Etiqueta de estado | **Sí** | Muestra el estado administrativo de la solicitud (ej. `ATENDIDO`, `PENDIENTE`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`). | ✅ Dato entregado. |
| **Columna 07: "Subproyecto"** | Columna tabular / Texto descriptivo | **Sí** | Muestra el nombre del subproyecto de inversión CAPEX (ej. `CABLEADO DE EDIFICIOS (CV)`). | ✅ Dato entregado. |
| **Columna 08: "EECC"** | Columna tabular / Texto descriptivo | **Sí** | Muestra la Empresa Colaboradora responsable (ej. `PANGEA`). | ✅ Dato entregado. |
| **Columna 09: "Costo Total"** | Columna tabular / Importe numérico formateado | **Sí** | Muestra la sumatoria de los costos de mano de obra de las posiciones de la solicitud con separador de miles y dos decimales (ej. `991,367.32`, `954,534.10`, `450,424.54`). | ✅ Dato entregado. |
| **Columna 10: "Costo Sap"** | Columna tabular / Importe numérico decimal | **Sí** | Muestra el costo registrado en SAP al validar la solicitud (ej. `991.00`, `954534.10`, `0.00`). | ✅ Dato entregado. |
| **Columna 11: "Plan"** | Columna tabular / Texto corto | **Sí** | Muestra el literal de plan asociado (ej. `PLAN`). | ✅ Dato entregado. |
| **Columna 12: "Fecha creacion"** | Columna tabular / Fecha y hora (`DD-MM-AAAA HH:mm:ss`) | **Sí** | Muestra la fecha y hora exacta de registro de la solicitud. | ✅ Dato entregado. |
| **Columna 13: "Usua Valida"** | Columna tabular / Texto descriptivo | No | Muestra el nombre completo del usuario que validó/atendió la solicitud en SAP (ej. `Jorge Soto`, `Percy Josias Ramos`, `JORGE VASQUEZ`). | ✅ Dato entregado. |
| **Columna 14: "Fecha Valida"** | Columna tabular / Fecha y hora | No | Muestra la fecha y hora en que fue validada/atendida la solicitud. | ✅ Dato entregado. |
| **Columna 15: "PEP1"** *(Exclusiva CAPEX)* | Columna tabular / Código de inversión SAP | **Sí** | Muestra el Elemento PEP de nivel 1 asignado a la solicitud CAPEX (ej. `P-0055-24-1460-00001`). | ✅ Dato entregado. |
| **Columna 16: "PEP2"** *(Exclusiva CAPEX)* | Columna tabular / Código de inversión SAP | No | Muestra el Elemento PEP de nivel 2 si estuviera registrado para la solicitud CAPEX (o vacío si no aplica). | ✅ Dato entregado. |
| **Columna 17: "SolPed"** | Columna tabular / Código SAP | No | Muestra el número de Solicitud de Pedido / Cesta SAP limpio de caracteres ocultos (ej. `9216351`, `9241480`). | ✅ Dato entregado. |
| **Columna 18: "Orden Compra"** | Columna tabular / Código SAP | No | Muestra el número de Orden de Compra SAP limpio de caracteres ocultos (ej. `9405619703`, `9405637453`). | ✅ Dato entregado. |
| **Columna 19: "Cod. Certificacion"** | Columna tabular / Código SAP | No | Muestra el código de certificación SAP en solicitudes de tipo `CERTIFICACION OC` atendidas (ej. `5045501636`). | ✅ Dato entregado. |
| **Columna 20: "Fecha Cancelado"** | Columna tabular / Fecha y hora | No | Muestra la fecha de cancelación si la solicitud fue cancelada. | ✅ Dato entregado. |
| **Columna 21: "Situacion"** | Columna tabular / Texto descriptivo | No | Muestra la situación o estatus complementario de la solicitud. | ✅ Dato entregado. |
| **Columna 22: "Contrato Marco"** | Columna tabular / Código contractual | **Sí** | Muestra el número de Contrato Marco asociado a la Obra Madre (ej. `3300275213`). | ✅ Dato entregado. |
| **Columna 23: "Código de material"** | Columna tabular / Código SAP | **Sí** | Muestra el código de material SAP asociado al contrato (ej. `5000025716`). | ✅ Dato entregado. |
| **Columna 24: "P"** | Columna tabular / Importe numérico decimal | **Sí** | Muestra el preciario unitario contractual de la Obra Madre CAPEX (ej. `240.74`). | ✅ Dato entregado. |
| **Columna 25: "Q"** | Columna tabular / Cantidad decimal calculada | **Sí** | Muestra la cantidad equivalente calculada como `ROUND(Costo Total / P, 2)` (`RN-PAN-009`, ej. `4118.00`, `3965.00`, `1871.00`). | ✅ Dato entregado. |
| **Columna 26: "P*Q"** | Columna tabular / Importe numérico formateado | **Sí** | Muestra el monto total equivalente (`Costo Total` = `P * Q` de las posiciones de la solicitud, ej. `991,367.32`, `954,534.10`, `450,424.54`). | ✅ Dato entregado. |
| **Paginación e Indicador de Registros** | Controles de paginación inferior | **Sí** | Muestra el contador (`Mostrando 1 de X de un total de Y registros`) y los botones de navegación de páginas. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Botones y modales operativos para atender solicitudes de Creación OC, validar Edición OC (`Costo SAP`), certificar OC (`Código Certificación`), revertir a pendiente o cargar archivos Excel masivos.
> - Consulta de solicitudes de presupuesto OPEX y sus columnas contables (`Ceco`, `Cuenta`, `Área funcional`, `Linea opex`), las cuales pertenecen a la historia hermana `HU-PAN-015`.
> - Detalle interno del modal de posiciones SAP (`#mdlDetalleSolicitud`), especificado en la historia `HU-PAN-017`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | **Jerarquía Itemplan Madre/Hija** | Toda solicitud CAPEX expone el código de su Obra Madre rectora y, en transacciones de certificación, habilita el acceso a sus Obras Hijas vinculadas. | ✅ Validado. |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | El ciclo completo de transacciones SAP (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`, `ANULACION POS. OC`) se consolida sobre la Obra Madre. | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica (Zero Side-Effects on Read)** | La consulta y exportación de la bandeja CAPEX son 100% de solo lectura e idempotentes, sin permitir mutaciones en base de datos. | ✅ Validado. |
| **`RN-PAN-008`** | **Visibilidad de Solicitudes de Certificación OC Condicionada a Firma Completa** | Las solicitudes de tipo `CERTIFICACION OC` requieren haber completado el circuito de firmas digitales del acta para mostrarse en la bandeja CAPEX. | ✅ Validado. |
| **`RN-PAN-009`** | **Cálculo Financiero de Equivalencia `P`, `Q` y `P*Q` en Solicitudes OC** | Calcula el `Costo Total` (`P*Q`) sumando los costos de mano de obra de sus posiciones, expone el preciario `P` de la Obra Madre y determina `Q = ROUND(Costo Total / P, 2)` con protección contra división por cero. | ✅ Validado. |
| **`RN-PAN-010`** | **Segregación Presupuestaria y Contable OPEX vs. CAPEX** | Exige permiso específico de acceso CAPEX, filtra exclusivamente subproyectos de presupuesto **CAPEX** y expone las columnas de elementos de inversión `PEP1` y `PEP2`. | ✅ Validado. |
| **`RN-PAN-021`** | **Desglose de Posiciones SAP y Acciones Contextuales de Certificación** | Provee el botón `Ver Detalle` en todas las filas (`HU-PAN-017`) y habilita en las filas de `CERTIFICACION OC` los botones `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`). | ✅ Validado. |
| **`RN-GLO-001`** | **Transición Observable de Estados** | Presenta los estados históricos de la solicitud OC en modo informativo de solo lectura. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  *(No aplica mensaje de confirmación de guardado por ser una pantalla 100% de consulta histórica).*
- **Mensaje de Confirmación (Modal):**  
  *(No aplica modal de confirmación transaccional en alcance Read-Only).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-023`: *"No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."* (Cuando se filtra por un código de Obra Madre que no registra solicitudes CAPEX).
  - `MSG-ERR-001`: *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."* (Cuando un usuario sin el permiso de gestión de órdenes de compra CAPEX intenta acceder a la vista o servicio).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."*
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Bandeja Administrativa de Solicitud OC Item Madre CAPEX en Sistema Legacy
* **Archivo local:** [`assets/administrativo_orden_compra_solicitud_capex_pangeaco.png`](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Captura de pantalla real de la consola `SOLICITUD OC ITEM MADRE CAPEX`. En el menú lateral se observa seleccionada la opción `ORDEN DE COMPRA > SOLICITUD OC ITEM MADRE CAPEX`. En la tabla se visualizan los 5 registros históricos CAPEX correspondientes a las Obras Madre `M-EXT-24-10-002` (`CREACION OC`, `EDICION OC` y `CERTIFICACION OC`) y `M-EXT-24-11-001` (`CREACION OC` y `ANULACION POS. OC`) del subproyecto `CABLEADO DE EDIFICIOS (CV)`, destacando las columnas `PEP1` (`P-0055-24-1460-00001`), `PEP2`, `SolPed` (`9216351`, `9241480`), `Orden Compra` (`9405619703`, `9405637453`), `Costo Total`, `Costo Sap`, `Usua Valida` y `Fecha Valida`, así como los 3 iconos de acción en la fila de `CERTIFICACION OC` (`OP-2025-03-00002`).
* **Comportamiento esperado en el nuevo sistema:** Implementar la bandeja CAPEX en Angular 17+ y Java 21 (Framework GENESIS / Spring Boot 3) protegida por el permiso/scope CAPEX, exponiendo las 26 columnas de inversión, el filtro por Obra Madre y las acciones de auditoría en modo 100% de solo lectura.

### Referencia Visual 02: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Pendiente adjuntar mockup To-Be en Figma alineado al Design System de GESOSIS.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (si aplica):** `/dashboard/capex/getSolicitudOcItemMadre`  
- **Jira / Ticket Origen:** `HL-PAN-004 / HU-PAN-016`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md`](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`).  
- **Matriz de Dominio:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 16, `HU-PAN-016`).  
- **Glosario de Dominio:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md).  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md).
