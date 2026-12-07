---
id: HU-PAN-016
title: "Especificación Funcional: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX"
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
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-016 -- Especificación Funcional: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión Administrativa — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-004` Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-016`
* **Título:** Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto CAPEX
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión Administrativa / Orden de Compra / Solicitud OC Item Madre CAPEX
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisitos Obligatorios:** `HU-PAN-001` (Bandeja Principal de Obras Madre), `HU-PAN-005` (Historial de Solicitudes OC) y `HU-USR-001` (Autenticación)
* **Flujo Oficial Asociado:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio a partir del borrador auditado `HU-PAN-016-input.md` y el flujo oficial `FLUJO-PAN-004`, formalizando la bandeja administrativa CAPEX de 26 columnas con autorización específica CAPEX (`RN-PAN-010`), elementos `PEP1` y `PEP2`, filtro de firma completada (`RN-PAN-008`), cálculo `P`, `Q` y `P*Q` (`RN-PAN-009`), saneamiento de `SolPed`/`Orden Compra`, acciones contextuales (`RN-PAN-021`) y solo lectura estricta (`RN-PAN-005`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor Administrativo / Analista de Finanzas e Inversión CAPEX:** Para consultar y auditar bajo control de permiso específico las solicitudes de órdenes de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`) vinculadas a Obras Madre de inversión de capital (`CAPEX`), verificando sus elementos de estructura de proyecto (`PEP1` y `PEP2`), la trazabilidad con SAP (`SolPed`, `Orden Compra`, `Cod. Certificacion`, `Contrato Marco`, `Código de material`) y la fórmula de equivalencia (`P`, `Q` y `P*Q`).
  * **Auditor Interno / Control de Inversiones SAP:** Para conciliar los importes estimados, editados, certificados o anulados contra los elementos PEP de inversión en SAP y exportar el reporte completo de 26 columnas con garantía de inmutabilidad.
* **Quiero:** Acceder mediante autorización específica de gestión de órdenes de compra CAPEX a una bandeja tabular de 26 columnas que liste exclusivamente las solicitudes de órdenes de compra de Obras Madre bajo presupuesto **CAPEX**, exponiendo `PEP1` y `PEP2`, buscador rápido, filtro modal por código de Obra Madre, selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y acciones contextuales por fila para abrir el detalle de posiciones SAP (`HU-PAN-017`) y, en transacciones `CERTIFICACION OC`, consultar las Obras Hijas (`HU-PAN-002`) y descargar el acta oficial (`HU-PAN-006`); operando al 100% en modo de solo lectura.
* **Para:** Proveer control y trazabilidad financiera sobre la ejecución de presupuestos de capital (`CAPEX`) e imputaciones `PEP` de las Obras Madre históricas, protegiendo el acceso mediante permisos específicos y garantizando cero alteraciones sobre registros cerrados.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor Administrativo / Analista de Finanzas e Inversión CAPEX** | Consolidado CAPEX (exige permiso específico CAPEX `RN-PAN-010`) | Consultar las 26 columnas de inversión (`PEP1`, `PEP2`), filtrar por Obra Madre, buscar en tabla, gestionar visibilidad de columnas, exportar (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), abrir `Ver Detalle`, `Ver itemplans hijos` y `Descargar acta`. | Solo lectura estricta (`RN-PAN-005`); sin validación manual, edición de `Costo SAP`, certificación manual ni carga de Excel. |
| **Auditor Interno / Control de Inversiones SAP** | Consolidado CAPEX (con permiso específico CAPEX) | Conciliar `Costo Total`, `Costo Sap`, `PEP1`, `PEP2`, `SolPed`, `Orden Compra`, `Cod. Certificacion` y fórmula `P`, `Q`, `P*Q`; descargar reportes íntegros. | Solo lectura estricta; acceso denegado (`MSG-ERR-001`) si carece del permiso CAPEX. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
Los subproyectos de inversión de capital (`CAPEX`, como `CABLEADO DE EDIFICIOS (CV)`) se imputan en SAP contra Elementos del Plan de Estructura de Proyecto (`PEP1` y `PEP2`), a diferencia de los subproyectos de gasto operativo (`OPEX`, imputados a `CeCo`/`Cuenta`/`Área funcional`/`Línea OPEX`). El ciclo económico de una Obra Madre CAPEX comprende transacciones de `CREACION OC`, ajustes mediante `EDICION OC`, liberaciones de pago vía `CERTIFICACION OC` (habilitadas únicamente tras completar las firmas del acta) y bajas mediante `ANULACION POS. OC`.

El acceso a esta consola exige contar con un permiso específico de gestión de órdenes de compra CAPEX (`RN-PAN-010`). En la plataforma cloud se conserva esta segregación de seguridad y la estructura de 26 columnas, suprimiendo todo control legacy de atención, validación o carga masiva (`RN-PAN-005`).

### 2.2 Matriz de Controles de Seguridad, Consola y Filtrado

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Control de Autorización CAPEX** | Validación de acceso de ruta y servicio | Sí | Verifica que el usuario posea el permiso específico de acceso a la bandeja de órdenes de compra CAPEX (`RN-PAN-010`). Si carece del permiso, bloquea el acceso y muestra `MSG-ERR-001`. |
| **Cabecera `SOLICITUD OC ITEM MADRE CAPEX`** | Título principal y miga de pan | Sí | Identifica la consola administrativa dedicada al presupuesto de inversión CAPEX. |
| **Aviso de Orientación de Filtrado** | Banner informativo superior | No | Indica: *"Podrá filtrar la tabla haciendo clic al botón en la parte inferior derecha, 'filtrar'"*. |
| **Buscador Rápido en Tabla** | Campo de texto libre (`Buscar registros...`) | No | Filtra en tiempo real las filas cargadas por coincidencia en cualquiera de las columnas (obra madre, solicitud, `PEP1`, `PEP2`, `SolPed`, `Orden Compra`, validador). |
| **Selector `Visibilidad de Columna`** | Desplegable con casillas de verificación | No | Permite mostrar u ocultar individualmente cualquiera de las 26 columnas de la grilla CAPEX. |
| **Herramientas de Exportación** | Acciones `PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir` | No | Genera y descarga o copia el reporte tabular con las 26 columnas CAPEX y trazabilidad SAP visibles. |
| **Botón `Filtrar` y Modal `FILTRAR`** | Disparador y ventana modal (`Itemplan`, `Aceptar`, `Cerrar`) | No | Permite filtrar por código de Obra Madre CAPEX (ej. `M-EXT-24-10-002`), limpiando guiones bajos residuales; si se envía vacío, recarga el listado CAPEX completo mostrando indicador `Cargando`. |
| **Paginación e Indicador de Registros** | Controles de paginación inferior | Sí | Muestra el contador (`Mostrando 1 de X de un total de Y registros`), tamaño de página y navegación entre páginas. |

### 2.3 Matriz de las 26 Columnas de la Grilla CAPEX

| # | Nombre de Columna | Tipo de Dato / Control | ¿Obligatorio? | Comportamiento Funcional |
| :-: | :--- | :--- | :---: | :--- |
| **01** | **`Acción`** | Acciones contextuales + expansor responsivo | Sí | En todas las filas muestra `Ver Detalle` (`HU-PAN-017`). Exclusivamente en filas `CERTIFICACION OC` habilita `Descargar acta` (cuando registra acta según `RN-PAN-012`, `HU-PAN-006`) y `Ver itemplans hijos` (`HU-PAN-002`). |
| **02** | **`Item plan Madre`** | Texto alfanumérico | Sí | Código identificador único de la Obra Madre CAPEX (ej. `M-EXT-24-10-002`, `M-EXT-24-11-001`). |
| **03** | **`Solicitud`** | Texto alfanumérico | Sí | Código único de la solicitud OC (ej. `OP-2024-10-00002`, `OP-2025-03-00001`, `OP-2025-03-00002`, `OP-2025-01-00001`). |
| **04** | **`Transaccion`** | Etiqueta textual | Sí | Tipo de transacción: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC` o `ANULACION POS. OC`. |
| **05** | **`Proyecto`** | Texto descriptivo | Sí | Denominación del proyecto asociado (ej. `PLAN 2024`). |
| **06** | **`Estado`** | Etiqueta de estado | Sí | Estado administrativo histórico (`ATENDIDO`, `PENDIENTE`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`). |
| **07** | **`Subproyecto`** | Texto descriptivo | Sí | Nombre del subproyecto de inversión CAPEX (ej. `CABLEADO DE EDIFICIOS (CV)`). |
| **08** | **`EECC`** | Texto descriptivo | Sí | Empresa Colaboradora responsable (ej. `PANGEA`). |
| **09** | **`Costo Total`** | Importe numérico formateado | Sí | Sumatoria de costos de mano de obra de las posiciones con separador de miles y dos decimales (ej. `991,367.32`, `954,534.10`, `450,424.54`). |
| **10** | **`Costo Sap`** | Importe numérico decimal | Sí | Costo validado en SAP (ej. `991.00`, `954534.10`, `0.00`). |
| **11** | **`Plan`** | Texto corto | Sí | Literal de plan asociado (ej. `PLAN`). |
| **12** | **`Fecha creacion`** | Fecha y hora (`DD-MM-AAAA HH:mm:ss`) | Sí | Fecha y hora real de registro de la solicitud (corrigiendo el defecto legacy de minutos). |
| **13** | **`Usua Valida`** | Texto descriptivo | No | Nombre completo del usuario que validó/atendió la solicitud (ej. `Jorge Soto`, `Percy Josias Ramos`, `JORGE VASQUEZ`). |
| **14** | **`Fecha Valida`** | Fecha y hora | No | Fecha y hora de atención/validación. |
| **15** | **`PEP1`** *(CAPEX)* | Código de inversión SAP | Sí | Elemento PEP de nivel 1 asignado a la solicitud CAPEX (ej. `P-0055-24-1460-00001`). |
| **16** | **`PEP2`** *(CAPEX)* | Código de inversión SAP | No | Elemento PEP de nivel 2 cuando se encuentre registrado (o vacío si no aplica). |
| **17** | **`SolPed`** | Código SAP | No | Número de Solicitud de Pedido / Cesta SAP limpio de caracteres ocultos (ej. `9216351`, `9241480`). |
| **18** | **`Orden Compra`** | Código SAP | No | Número de Orden de Compra SAP limpio de caracteres ocultos (ej. `9405619703`, `9405637453`). |
| **19** | **`Cod. Certificacion`** | Código SAP | No | Código de certificación SAP en `CERTIFICACION OC` atendidas (ej. `5045501636`). |
| **20** | **`Fecha Cancelado`** | Fecha y hora | No | Fecha de cancelación si la solicitud fue anulada/cancelada. |
| **21** | **`Situacion`** | Texto descriptivo | No | Situación o estatus complementario registrado. |
| **22** | **`Contrato Marco`** | Código contractual | Sí | Número de Contrato Marco asociado a la Obra Madre (ej. `3300275213`). |
| **23** | **`Código de material`** | Código SAP | Sí | Código de material SAP asociado al contrato (ej. `5000025716`). |
| **24** | **`P`** | Importe decimal | Sí | Preciario unitario contractual de la Obra Madre CAPEX (ej. `240.74`). |
| **25** | **`Q`** | Cantidad decimal calculada | Sí | Cantidad equivalente `ROUND(Costo Total / P, 2)` (`RN-PAN-009`, ej. `4118.00`, `3965.00`, `1871.00`; `0.00` si `P` es cero o nulo). |
| **26** | **`P*Q`** | Importe formateado | Sí | Monto total equivalente (`Costo Total` = `P * Q`, ej. `991,367.32`, `954,534.10`, `450,424.54`). |

### 2.4 Alcance Excluido (Fuera de Alcance)
* Botones y modales operativos para atender Creación OC, validar Edición OC (`Costo SAP`), certificar OC (`Código Certificación`), revertir a pendiente o cargar archivos Excel masivos.
* Consulta de solicitudes OPEX y sus columnas contables (`Ceco`, `Cuenta`, `Área funcional`, `Linea opex`), especificada en `HU-PAN-015`.
* Detalle interno del modal de posiciones SAP (`DETALLE SOLICITUD`), especificado en `HU-PAN-017`.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Expone `Item plan Madre` en cada solicitud CAPEX y habilita el acceso a sus Obras Hijas en `CERTIFICACION OC`. |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Financiera / SAP | Consolida creación, edición, certificación y anulación de OC sobre la Obra Madre CAPEX. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | Consulta, filtrado y exportación 100% de solo lectura e idempotentes sin permitir mutaciones. |
| **`RN-PAN-008`** | Visibilidad de Certificación OC Condicionada a Firma Completa | Gobernanza / Bloqueante | Las transacciones `CERTIFICACION OC` requieren haber completado el circuito de firmas digitales del acta para mostrarse. |
| **`RN-PAN-009`** | Cálculo Financiero de Equivalencia `P`, `Q` y `P*Q` | Cálculo Financiero | `Costo Total` (`P*Q`) suma costos de mano de obra de sus posiciones; `Q = ROUND(Costo Total / P, 2)` con protección contra división por cero (`0.00`). |
| **`RN-PAN-010`** | Segregación Presupuestaria y Contable OPEX vs. CAPEX | Contable / Bloqueante Acceso | Exige permiso específico CAPEX, filtra exclusivamente subproyectos **CAPEX** y expone las columnas `PEP1` y `PEP2`. |
| **`RN-PAN-021`** | Desglose de Posiciones SAP y Acciones Contextuales | Auditoría Modular | Todas las filas proveen `Ver Detalle` (`HU-PAN-017`); solo `CERTIFICACION OC` habilita `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`). |
| **`RN-GLO-001`** | Transición Observable de Estados | Trazabilidad | Expone los estados administrativos históricos en modo estrictamente informativo. |
| **`RN-GLO-002`** | Autenticación y Rol Activo (RBAC) | Seguridad / Bloqueante | Valida sesión vigente y posesión del permiso específico CAPEX; caso contrario bloquea con `MSG-ERR-001`. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-023`** | Informativo (Estado Vacío) | *"No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."* | Cuando la consulta o el filtro por Obra Madre no arrojan solicitudes CAPEX. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."* | Cuando el usuario no posee el permiso específico CAPEX o su sesión ha expirado. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta supera el tiempo máximo de respuesta del servidor. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Validación de Permiso CAPEX y Filtrado"]
        start_node(["🟢 Inicio: Acceso a Solicitud OC Item Madre CAPEX"])
        auth_capex{"¿Posee permiso específico<br>de acceso CAPEX (RN-PAN-010)?"}
        deny_capex["Bloquear acceso y mostrar MSG-ERR-001"]
        load_capex["Cargar solicitudes CAPEX vigentes (RN-PAN-008 / RN-PAN-010)"]
        want_filter{"¿Desea filtrar por<br>Obra Madre CAPEX?"}
        modal_f["Abrir modal FILTRAR, ingresar Itemplan y pulsar Aceptar"]
        has_rows{"¿Existen solicitudes<br>CAPEX coincidentes?"}
        empty_msg["Mostrar estado vacío oficial MSG-PAN-023"]
        render_capex["Renderizar grilla de 26 columnas CAPEX (PEP1, PEP2, SolPed, OC, P, Q, P*Q)"]
    end

    subgraph S2 ["2. Auditoría Contextual y Exportación Read-Only (RN-PAN-005)"]
        pick_action{"¿Qué acción de auditoría<br>realiza el usuario?"}
        act_detalle["Abrir modal Detalle Solicitud de Posiciones SAP (HU-PAN-017)"]
        act_hijos["Abrir modal Ver itemplans hijos en CERTIFICACION OC (HU-PAN-002)"]
        act_acta["Descargar PDF del Acta Oficial en CERTIFICACION OC (HU-PAN-006)"]
        act_export["Exportar sábana CAPEX: Excel, CSV, PDF, Copiar o Imprimir"]
        end_node(["🔴 Fin: Auditoría Histórica CAPEX Completada"])
    end

    start_node --> auth_capex
    auth_capex -- "No" --> deny_capex --> end_node
    auth_capex -- "Sí" --> load_capex --> want_filter
    want_filter -- "Sí" --> modal_f --> has_rows
    want_filter -- "No" --> has_rows
    has_rows -- "No" --> empty_msg --> want_filter
    has_rows -- "Sí" --> render_capex --> pick_action

    pick_action -- "Ver Detalle" --> act_detalle --> end_node
    pick_action -- "Ver Hijos (Certificación)" --> act_hijos --> end_node
    pick_action -- "Descargar Acta (Certificación)" --> act_acta --> end_node
    pick_action -- "Exportar" --> act_export --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Filas en Bandeja CAPEX (`M-EXT-24-10-002` y `M-EXT-24-11-001`)

| Acción | Item plan Madre | Solicitud | Transaccion | Estado | Subproyecto | Costo Total | Costo Sap | PEP1 | PEP2 | SolPed | Orden Compra | P | Q | P*Q |
| :--- | :---: | :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Ver Detalle` | `M-EXT-24-10-002` | `OP-2024-10-00002` | `CREACION OC` | `ATENDIDO` | `CABLEADO DE EDIFICIOS (CV)` | `991,367.32` | `991.00` | `P-0055-24-1460-00001` | — | `9216351` | `9405619703` | `240.74` | `4118.00` | `991,367.32` |
| `Ver Detalle` | `M-EXT-24-10-002` | `OP-2025-03-00001` | `EDICION OC` | `ATENDIDO` | `CABLEADO DE EDIFICIOS (CV)` | `954,534.10` | `954534.10` | `P-0055-24-1460-00001` | — | `9216351` | `9405619703` | `240.74` | `3965.00` | `954,534.10` |
| `Ver Detalle` / `Descargar acta` / `Ver itemplans hijos` | `M-EXT-24-10-002` | `OP-2025-03-00002` | `CERTIFICACION OC` | `ATENDIDO` | `CABLEADO DE EDIFICIOS (CV)` | `954,534.10` | `954534.10` | `P-0055-24-1460-00001` | — | `9216351` | `9405619703` | `240.74` | `3965.00` | `954,534.10` |
| `Ver Detalle` | `M-EXT-24-11-001` | `OP-2025-01-00001` | `ANULACION POS. OC` | `ATENDIDO` | `CABLEADO DE EDIFICIOS (CV)` | `450,424.54` | `0.00` | `P-0055-24-1460-00001` | — | `9241480` | `9405637453` | `240.74` | `1871.00` | `450,424.54` |

### 5.2 Estados de Interfaz Esperados
1. **Protección de Acceso CAPEX:** Si un usuario sin permiso CAPEX accede directamente por ruta o menú, el sistema bloquea la vista y presenta `MSG-ERR-001`.
2. **Higiene de Códigos SAP:** Los campos `SolPed` y `Orden Compra` se presentan depurados de espacios o caracteres ocultos para facilitar búsquedas y copiado directo hacia SAP.
3. **Visibilidad Responsiva:** El expansor de fila y el selector `Visibilidad de Columna` permiten auditar las 26 columnas cómodamente en cualquier resolución.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Acceso autorizado a bandeja CAPEX** | Usuario con permiso específico CAPEX ingresa a `Solicitud OC Item Madre CAPEX`. | Carga la grilla de 26 columnas con `PEP1`, `PEP2` y totales de paginación (`RN-PAN-010`). |
| **Intento de acceso sin permiso CAPEX** | Usuario autenticado (ej. perfil solo OPEX) intenta ingresar a la vista CAPEX. | Bloquea el acceso y despliega `MSG-ERR-001` (`RN-PAN-010`, `RN-GLO-002`). |
| **Filtrado de Obra Madre con `ANULACION POS. OC`** | Usuario filtra `M-EXT-24-11-001`. | Lista tanto `CREACION OC` como `ANULACION POS. OC` mostrando únicamente `Ver Detalle` en ambas filas. |
| **Certificación OC sin firma completada** | Obra CAPEX tiene `CERTIFICACION OC` en circuito de firmas pendiente. | Queda excluida de la grilla hasta completar firmas (`RN-PAN-008`). |
| **Elemento `PEP2` no registrado** | Registro CAPEX con `PEP1` completo y `PEP2` vacío. | Renderiza la fila normalmente dejando `PEP2` vacío o con guion sin error. |
| **Preciario `P` igual a cero o nulo** | Registro histórico CAPEX sin preciario unitario válido. | Muestra `0.00` en la columna `Q` evitando errores aritméticos (`RN-PAN-009`). |
| **Búsqueda de Obra Madre OPEX en bandeja CAPEX** | Usuario filtra `M-EXT-24-06-001` (presupuesto OPEX). | Retorna lista vacía y muestra `MSG-PAN-023`. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-016 @smoke @happy_path
Scenario: Consulta de bandeja CAPEX con 26 columnas de inversión (PEP1/PEP2) y fórmula P*Q
  Given que el Analista de Finanzas e Inversión CAPEX cuenta con permiso específico CAPEX activo
  When navega a "Orden de Compra > Solicitud OC Item Madre CAPEX"
  Then visualiza la grilla con las 26 columnas oficiales incluyendo "PEP1", "PEP2", "SolPed", "Orden Compra", "P", "Q" y "P*Q"
  And confirma que solo se muestran subproyectos de presupuesto CAPEX (RN-PAN-010)
  And verifica que "SolPed" y "Orden Compra" no contienen caracteres ocultos y que no existen controles de validación o carga masiva Excel (RN-PAN-005)

@HU-PAN-016 @happy_path @filter
Scenario: Filtrado por Obra Madre CAPEX y acciones contextuales en Certificación OC
  Given que la Obra Madre CAPEX "M-EXT-24-10-002" registra transacciones "CREACION OC", "EDICION OC" y "CERTIFICACION OC" con firma completa y acta
  When el usuario abre el modal "FILTRAR", ingresa "M-EXT-24-10-002" y pulsa "Aceptar"
  Then visualiza las tres transacciones con "PEP1" igual a "P-0055-24-1460-00001"
  And únicamente la fila "CERTIFICACION OC" habilita "Descargar acta" y "Ver itemplans hijos" junto a "Ver Detalle" (RN-PAN-021)

@HU-PAN-016 @happy_path @export
Scenario: Exportación multiformato y visibilidad de columnas en bandeja CAPEX
  Given que el usuario autorizado visualiza registros CAPEX en la bandeja
  When configura la "Visibilidad de Columna" y selecciona "Excel", "CSV" o "PDF"
  Then descarga el reporte CAPEX respetando los filtros vigentes y las 26 columnas seleccionadas en modo solo lectura

@HU-PAN-016 @negative @security
Scenario: Bloqueo de acceso para usuario sin permiso específico CAPEX
  Given que un usuario autenticado carece del permiso de gestión de órdenes de compra CAPEX
  When intenta acceder a la vista "Solicitud OC Item Madre CAPEX"
  Then el sistema deniega el acceso mostrando el mensaje oficial "MSG-ERR-001" (RN-PAN-010)

@HU-PAN-016 @negative @empty
Scenario: Estado vacío oficial MSG-PAN-023 al filtrar una Obra Madre OPEX en bandeja CAPEX
  Given que el usuario autorizado abre el modal "FILTRAR" en la bandeja CAPEX
  When ingresa el código de Obra Madre OPEX "M-EXT-24-06-001" y pulsa "Aceptar"
  Then la bandeja muestra el mensaje oficial "MSG-PAN-023" sin errores de ejecución

@HU-PAN-016 @negative @edge_case
Scenario: Protección contra división por cero en cálculo de Q cuando P es cero o nulo
  Given una solicitud CAPEX histórica cuyo precio unitario "P" es "0" o vacío
  When el usuario consulta la bandeja CAPEX
  Then la fila se despliega normalmente mostrando "0.00" en la columna "Q" (RN-PAN-009)
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Bandeja Administrativa de Solicitud OC Item Madre CAPEX en Sistema Legacy

![Bandeja Administrativa de Solicitud OC Item Madre CAPEX As-Is](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)

* **Archivo Local:** [administrativo_orden_compra_solicitud_capex_pangeaco.png](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)
* **Descripción Funcional:** Captura real de la consola `SOLICITUD OC ITEM MADRE CAPEX` con navegación activa `ORDEN DE COMPRA > SOLICITUD OC ITEM MADRE CAPEX`. Exhibe los 5 registros históricos CAPEX de las Obras Madre `M-EXT-24-10-002` (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC`) y `M-EXT-24-11-001` (`CREACION OC`, `ANULACION POS. OC`) del subproyecto `CABLEADO DE EDIFICIOS (CV)`, las columnas de inversión `PEP1` (`P-0055-24-1460-00001`) y `PEP2`, trazabilidad `SolPed` (`9216351`, `9241480`) y `Orden Compra` (`9405619703`, `9405637453`), `Costo Total`, `Costo Sap`, `Usua Valida`, `Fecha Valida`, barra de exportación multiformato, las 3 acciones contextuales en `CERTIFICACION OC` y el botón de acceso al modal `FILTRAR`.
* **Brecha / Mockup To-Be:** Pendiente adjuntar mockup To-Be en Figma alineado al Design System de GESOSIS.

---

## 9. Dependencias y Trazabilidad

* **Prerrequisitos Funcionales:** `HU-PAN-001` (Bandeja de Obras Madre), `HU-PAN-005` (Log Solicitudes OC) y `HU-USR-001` (Autenticación).
* **Historias Integradas por Acciones Contextuales:** `HU-PAN-017` (Modal Detalle de Posiciones SAP), `HU-PAN-002` (Modal Obras Hijas) y `HU-PAN-006` (Descarga de Acta Oficial).
* **Historia Hermana (OPEX):** `HU-PAN-015` (Bandeja de Solicitudes OC de Obra Madre - Presupuesto OPEX).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación y permiso específico CAPEX `RN-GLO-002`).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 16)
  * Especificación Técnica SDD: [HU-PAN-016-tecnica.md](HU-PAN-016-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Estructura completa de las 26 columnas CAPEX (`PEP1`, `PEP2`), control de autorización específico CAPEX, buscador rápido, modal `FILTRAR`, visibilidad de columnas y exportación multiformato confirmados en `HU-PAN-016-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`, `RN-PAN-021`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-023`, `MSG-ERR-001`, `MSG-PAN-005` validados contra SSOT.
- [x] Exclusiones operativas legacy (atención manual, edición de `Costo SAP`, certificación manual, reversión a pendiente y carga masiva Excel) delimitadas expresamente.
- [x] Evidencia visual As-Is copiada localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando autorización específica CAPEX (`RN-PAN-010`, `MSG-ERR-001`), filtro de firma completa (`RN-PAN-008`), cálculo `P`, `Q`, `P*Q` con protección de cero (`RN-PAN-009`), limpieza de `SolPed`/`Orden Compra`, acciones contextuales (`RN-PAN-021`) y solo lectura estricta (`RN-PAN-005`).
- [ ] Exportaciones (`Excel`, `CSV`, `PDF`, `Copiar`, `Imprimir`) y estado vacío `MSG-PAN-023` verificados por QA.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
