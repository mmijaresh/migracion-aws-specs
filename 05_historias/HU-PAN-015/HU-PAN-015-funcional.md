---
id: HU-PAN-015
title: "Especificación Funcional: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX"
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

# HU-PAN-015 -- Especificación Funcional: Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión Administrativa — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-004` Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-015`
* **Título:** Bandeja de Consulta Histórica de Solicitudes OC de Obra Madre - Presupuesto OPEX
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión Administrativa / Orden de Compra / Solicitud OC Item Madre (OPEX)
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisitos Obligatorios:** `HU-PAN-001` (Bandeja Principal de Obras Madre), `HU-PAN-005` (Historial de Solicitudes OC) y `HU-USR-001` (Autenticación)
* **Flujo Oficial Asociado:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio a partir del borrador auditado `HU-PAN-015-input.md` y el flujo oficial `FLUJO-PAN-004`, formalizando la bandeja administrativa OPEX de 28 columnas en modalidad estrictamente de solo lectura (`RN-PAN-005`), el filtrado de certificaciones con firma completada (`RN-PAN-008`), el cálculo de equivalencia `P`, `Q` y `P*Q` (`RN-PAN-009`), la imputación contable OPEX (`RN-PAN-010`) y los disparadores contextuales (`RN-PAN-021`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor Administrativo / Analista de Finanzas OPEX:** Para consultar y auditar el historial completo de solicitudes de órdenes de compra (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`) vinculadas a Obras Madre de gasto operativo (`OPEX`), verificando sus dimensiones contables (`Ceco`, `Cuenta`, `Área funcional`, `Linea opex`), su trazabilidad con SAP (`SolPed`, `Orden Compra`, `Cod. Certificacion`, `Contrato Marco`, `Código de material`) y el cálculo financiero de equivalencia (`P`, `Q`, `P*Q`).
  * **Auditor Interno / Control Financiero:** Para fiscalizar la correspondencia entre el costo total calculado de las obras y el costo registrado en SAP en cada transacción de gasto operativo, exportando la sábana contable completa de 28 columnas en formatos descargables sin riesgo de alterar datos históricos.
* **Quiero:** Acceder a una bandeja tabular especializada en solicitudes de órdenes de compra de Obras Madre bajo presupuesto **OPEX** de 28 columnas, provista de buscador rápido en tabla, ventana modal de filtrado por código de Obra Madre, selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y disparadores de acción por fila para abrir el desglose de posiciones SAP (`HU-PAN-017`) y, exclusivamente en transacciones `CERTIFICACION OC`, consultar las Obras Hijas (`HU-PAN-002`) y descargar el PDF del acta oficial (`HU-PAN-006`); operando al 100% en modalidad de solo lectura e idempotente.
* **Para:** Asegurar la transparencia, trazabilidad contable y disponibilidad permanente del histórico financiero OPEX de Obras Madre, eliminando el riesgo de modificaciones accidentales sobre órdenes de compra o certificaciones cerradas y agilizando las auditorías financieras frente a SAP.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor Administrativo / Analista de Finanzas OPEX** | Consolidado OPEX (todas las Obras Madre OPEX) | Consultar las 28 columnas contables, filtrar por Obra Madre, buscar en grilla, ajustar visibilidad de columnas, exportar (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), abrir `Ver Detalle`, `Ver itemplans hijos` y `Descargar acta`. | Solo lectura estricta (`RN-PAN-005`); sin validación manual, edición de `Costo SAP`, reversión a pendiente ni carga masiva de Excel. |
| **Auditor Interno / Control Financiero** | Consolidado OPEX (solo auditoría) | Conciliar `Costo Total`, `Costo Sap`, `SolPed`, `Orden Compra`, `Cod. Certificacion` y equivalencia `P`, `Q`, `P*Q`; exportar reportes íntegros y auditar sustentos de certificación. | Solo lectura estricta; cero facultades de mutación o registro. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
Cada Obra Madre de gasto operativo (`OPEX`) en PangeaCo atraviesa un ciclo financiero frente a SAP respaldado por Solicitudes de Orden de Compra:
1. **`CREACION OC`:** Emisión inicial de la Cesta (`SolPed`) y la Orden de Compra al aperturar la Obra Madre.
2. **`EDICION OC`:** Ajuste presupuestario cuando durante la liquidación de las Obras Hijas el monto ejecutado difiere del estimado inicial.
3. **`CERTIFICACION OC`:** Liberación de pago y registro de código de certificación SAP una vez completado el circuito de firmas digitales del Acta de Obra Madre.
4. **`ANULACION POS. OC`:** Baja o anulación de posición de orden de compra si la obra fue dejada sin efecto.

En la nueva plataforma, la consola se consolida como una bandeja de auditoría financiera 100% de solo lectura (`RN-PAN-005`), proyectando exclusivamente subproyectos de presupuesto **OPEX** (`RN-PAN-010`), aplicando el filtro de firma completada sobre certificaciones (`RN-PAN-008`) y corrigiendo el defecto histórico de visualización de minutos en la columna `Fecha creacion`.

### 2.2 Matriz de Controles de Consola y Modal de Filtrado

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera `SOLICITUD OC ITEM MADRE`** | Título principal y miga de pan (`Bienvenido / Solicitud OC`) | Sí | Identifica la consola administrativa de solicitudes de orden de compra OPEX. |
| **Aviso de Orientación de Filtrado** | Banner informativo superior | No | Indica al usuario: *"Podrá filtrar la tabla haciendo clic al botón en la parte inferior derecha, 'filtrar'"*. |
| **Buscador Rápido en Tabla** | Campo de texto libre (`Buscar registros...`) | No | Filtra dinámicamente las filas por coincidencia parcial en cualquiera de las columnas (código de obra madre, solicitud, orden de compra, SolPed, CeCo, cuenta, validador). |
| **Selector `Visibilidad de Columna`** | Desplegable con casillas de verificación | No | Permite mostrar u ocultar individualmente cualquiera de las 28 columnas de la tabla según el enfoque de auditoría. |
| **Herramientas de Exportación** | Acciones `PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir` | No | Exporta o copia las filas resultantes de la consulta incluyendo la totalidad de columnas contables OPEX y trazabilidad SAP visibles. |
| **Botón `Filtrar`** | Acción de apertura de modal | No | Abre la ventana modal `FILTRAR` para acotar la bandeja por un código específico de Obra Madre. |
| **Modal `FILTRAR`: Campo `Itemplan`** | Campo de texto (`Ingresar Itemplan`) | No | Permite ingresar el código de la Obra Madre (ej. `M-EXT-24-06-001`), limpiando automáticamente guiones bajos residuales si los hubiera. Si se envía vacío, recarga el listado completo OPEX. |
| **Modal `FILTRAR`: Botones `Aceptar` y `Cerrar`** | Acciones primaria y secundaria | Sí | `Aceptar` ejecuta la consulta filtrada mostrando el indicador de carga (`Cargando`) y actualiza la grilla; `Cerrar` descarta el modal conservando los resultados vigentes. |
| **Paginación e Indicador de Registros** | Controles de paginación inferior | Sí | Expone el contador (`Mostrando X de Y de un total de Z registros`), selector de tamaño de página y navegación entre páginas. |

### 2.3 Matriz de las 28 Columnas de la Grilla OPEX

| # | Nombre de Columna | Tipo de Dato / Control | ¿Obligatorio? | Comportamiento Funcional |
| :-: | :--- | :--- | :---: | :--- |
| **01** | **`Acción`** | Acciones contextuales + expansor responsivo | Sí | En todas las filas muestra `Ver Detalle` (`HU-PAN-017`). Exclusivamente en filas `CERTIFICACION OC` habilita `Descargar acta` (visible cuando registra acta según `RN-PAN-012`, `HU-PAN-006`) y `Ver itemplans hijos` (`HU-PAN-002`). |
| **02** | **`Item plan Madre`** | Texto alfanumérico | Sí | Código identificador único de la Obra Madre (ej. `M-EXT-24-06-001`, `M-EXT-24-09-001`). |
| **03** | **`Solicitud`** | Texto alfanumérico | Sí | Código único de la solicitud de orden de compra (ej. `OP-2024-06-00002`, `OP-2024-11-00009`). |
| **04** | **`Transaccion`** | Etiqueta textual | Sí | Tipo de transacción: `CREACION OC`, `EDICION OC`, `CERTIFICACION OC` o `ANULACION POS. OC`. |
| **05** | **`Proyecto`** | Texto descriptivo | Sí | Denominación del proyecto asociado al subproyecto (ej. `PLAN 2024`). |
| **06** | **`Estado`** | Etiqueta de estado | Sí | Estado administrativo histórico (`PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`). |
| **07** | **`Subproyecto`** | Texto descriptivo | Sí | Nombre del subproyecto de gasto operativo (ej. `LIMPIEZA`). |
| **08** | **`EECC`** | Texto descriptivo | Sí | Empresa Colaboradora / proveedor asignado (ej. `PANGEA`). |
| **09** | **`Ceco`** *(OPEX)* | Código contable | Sí | Centro de Costo de imputación OPEX (ej. `55005151`). |
| **10** | **`Cuenta`** *(OPEX)* | Código contable | Sí | Número de Cuenta Contable OPEX (ej. `6220104000`). |
| **11** | **`Área funcional`** *(OPEX)* | Código contable | Sí | Código de Área Funcional OPEX (ej. `90030030`). |
| **12** | **`Linea opex`** *(OPEX)* | Texto descriptivo | Sí | Descripción de la Línea OPEX (ej. `Opex03587`). Si un registro histórico no tiene línea asignada, muestra guion (`-`) o vacío sin excluir la fila. |
| **13** | **`Costo Total`** | Importe numérico formateado | Sí | Sumatoria de costos de mano de obra de las posiciones asociadas, con separador de miles y dos decimales (ej. `196,517.07`). |
| **14** | **`Costo Sap`** | Importe numérico decimal | Sí | Importe validado y registrado en SAP (ej. `196517.07`, `0.00`). |
| **15** | **`Plan`** | Texto corto | Sí | Identificador de plan de la solicitud (ej. `PLAN`). |
| **16** | **`Fecha creacion`** | Fecha y hora (`DD-MM-AAAA HH:mm:ss`) | Sí | Estampa temporal exacta de creación, corrigiendo el formato de minutos para reflejar la hora real almacenada. |
| **17** | **`Usua Valida`** | Texto descriptivo | No | Nombre completo del usuario que validó/atendió la solicitud (ej. `Percy Josias Ramos`, `JAVIER BERNEDO`). Vacío si aún no fue atendida. |
| **18** | **`Fecha Valida`** | Fecha y hora | No | Estampa temporal en que la solicitud fue atendida y validada. |
| **19** | **`SolPed`** | Código SAP | No | Número de Solicitud de Pedido / Cesta SAP (ej. `8956798`, `9142041`). |
| **20** | **`Orden Compra`** | Código SAP | No | Número de Orden de Compra SAP emitida (ej. `9405409490`, `9405560832`). |
| **21** | **`Cod. Certificacion`** | Código SAP | No | Código de certificación / hoja de entrada de servicios SAP en `CERTIFICACION OC` atendidas (ej. `5044762651`). |
| **22** | **`Fecha Cancelado`** | Fecha y hora | No | Fecha de cancelación cuando la solicitud fue anulada. |
| **23** | **`Situacion`** | Texto descriptivo | No | Estatus o situación complementaria registrada para la solicitud. |
| **24** | **`Contrato Marco`** | Código contractual | Sí | Número de Contrato Marco de la Obra Madre (ej. `3300275213`). |
| **25** | **`Código de material`** | Código SAP | Sí | Código de material SAP configurado en el contrato (ej. `5000025716`). |
| **26** | **`P`** | Importe decimal | Sí | Precio unitario contractual (`Preciario`) de la Obra Madre (ej. `43.41`). |
| **27** | **`Q`** | Cantidad decimal calculada | Sí | Cantidad equivalente `ROUND(Costo Total / P, 2)` (`RN-PAN-009`, ej. `4527.00`). Si `P` es `0` o no está registrado, muestra `0.00`. |
| **28** | **`P*Q`** | Importe formateado | Sí | Monto total equivalente (`Costo Total` = `P * Q` consolidado, ej. `196,517.07`). |

### 2.4 Alcance Excluido (Fuera de Alcance)
* Acción `"Validar Solicitud"` y modal `"ATENDER SOLICITUD"` para ingresar `SolPed`, `OC`, `Posición` y `Costo SAP` en creación de OC.
* Modales operativos para validar `EDICION OC` (nuevo `Costo SAP`) o atender `CERTIFICACION OC` (`Código Certificación`).
* Acción de reversión manual de solicitudes de certificación a estado pendiente (`"Pasar a Pdt"`).
* Modal `"CERTIFICACIÓN A PDT."` para carga masiva de archivos Excel de órdenes de compra.
* Consulta de solicitudes CAPEX (`PEP1` y `PEP2`), especificada en `HU-PAN-016`.
* Especificación interna del modal `"DETALLE SOLICITUD"` de 7 columnas SAP, detallada en `HU-PAN-017`.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Expone `Item plan Madre` en cada solicitud y habilita el desglose de Obras Hijas en `CERTIFICACION OC`. |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Financiera / SAP | Consolida creación, edición, certificación y anulación de órdenes de compra sobre la Obra Madre. |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | Garantiza consulta, filtrado y exportación 100% de solo lectura e idempotentes sin controles de mutación. |
| **`RN-PAN-008`** | Visibilidad de Certificación OC Condicionada a Firma Completa | Gobernanza / Bloqueante | Las transacciones `CERTIFICACION OC` solo se muestran si el acta completó su circuito de firmas digitales (`Firma Completada / Atendido Gerente`). |
| **`RN-PAN-009`** | Cálculo Financiero de Equivalencia `P`, `Q` y `P*Q` | Cálculo Financiero | `Costo Total` (`P*Q`) suma los costos de mano de obra de sus posiciones; `Q = ROUND(Costo Total / P, 2)` y retorna `0.00` si `P` es cero o nulo. |
| **`RN-PAN-010`** | Segregación Presupuestaria y Contable OPEX vs. CAPEX | Contable / Acceso | Lista exclusivamente subproyectos **OPEX** exponiendo `Ceco`, `Cuenta`, `Área funcional` y `Linea opex`. |
| **`RN-PAN-021`** | Desglose de Posiciones SAP y Acciones Contextuales | Auditoría Modular | Todas las filas muestran `Ver Detalle` (`HU-PAN-017`); solo `CERTIFICACION OC` habilita `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`). |
| **`RN-GLO-001`** | Transición Observable de Estados | Trazabilidad | Presenta el estado administrativo de la solicitud exclusivamente como dato histórico auditable. |
| **`RN-GLO-002`** | Autenticación y Rol Activo (RBAC) | Seguridad / Bloqueante | Requiere sesión vigente y permisos de consulta OPEX; caso contrario bloquea con `MSG-ERR-001`. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-023`** | Informativo (Estado Vacío) | *"No se encontraron solicitudes de orden de compra para los criterios y el tipo de presupuesto consultados."* | Cuando la consulta o el filtro por Obra Madre no arrojan solicitudes OPEX. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta excede el tiempo máximo de respuesta del servidor. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."* | Cuando la sesión caducó o el usuario no cuenta con permisos vigentes. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Filtrado en Bandeja OPEX"]
        start_node(["🟢 Inicio: Ingreso a Solicitud OC Item Madre OPEX"])
        auth_ok{"¿Sesión y permisos<br>OPEX vigentes (RN-GLO-002)?"}
        deny_msg["Bloquear acceso y mostrar MSG-ERR-001"]
        load_grid["Cargar solicitudes OPEX vigentes (RN-PAN-008 / RN-PAN-010)"]
        want_filter{"¿Desea filtrar por<br>Obra Madre?"}
        open_modal["Abrir modal FILTRAR, ingresar Itemplan y pulsar Aceptar"]
        has_rows{"¿Existen solicitudes<br>OPEX coincidentes?"}
        empty_msg["Mostrar estado vacío oficial MSG-PAN-023"]
        render_grid["Renderizar grilla de 28 columnas OPEX con P, Q y P*Q (RN-PAN-009)"]
    end

    subgraph S2 ["2. Auditoría Contextual y Exportación Read-Only (RN-PAN-005)"]
        pick_action{"¿Qué acción de auditoría<br>realiza el usuario?"}
        act_detalle["Abrir modal Detalle Solicitud de Posiciones SAP (HU-PAN-017)"]
        act_hijos["Abrir modal Ver itemplans hijos en CERTIFICACION OC (HU-PAN-002)"]
        act_acta["Descargar PDF del Acta Oficial en CERTIFICACION OC (HU-PAN-006)"]
        act_export["Exportar sábana OPEX: Excel, CSV, PDF, Copiar o Imprimir"]
        end_node(["🔴 Fin: Auditoría Histórica OPEX Completada"])
    end

    start_node --> auth_ok
    auth_ok -- "No" --> deny_msg --> end_node
    auth_ok -- "Sí" --> load_grid --> want_filter
    want_filter -- "Sí" --> open_modal --> has_rows
    want_filter -- "No" --> has_rows
    has_rows -- "No" --> empty_msg --> want_filter
    has_rows -- "Sí" --> render_grid --> pick_action

    pick_action -- "Ver Detalle" --> act_detalle --> end_node
    pick_action -- "Ver Hijos (Certificación)" --> act_hijos --> end_node
    pick_action -- "Descargar Acta (Certificación)" --> act_acta --> end_node
    pick_action -- "Exportar" --> act_export --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Filas en Bandeja OPEX (`M-EXT-24-06-001`)

| Acción | Item plan Madre | Solicitud | Transaccion | Estado | Subproyecto | Ceco | Cuenta | Área funcional | Linea opex | Costo Total | Costo Sap | P | Q | P*Q |
| :--- | :---: | :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Ver Detalle` | `M-EXT-24-06-001` | `OP-2024-06-00002` | `CREACION OC` | `ATENDIDO` | `LIMPIEZA` | `55005151` | `6220104000` | `90030030` | `Opex03587` | `196,517.07` | `196517.07` | `43.41` | `4527.00` | `196,517.07` |
| `Ver Detalle` | `M-EXT-24-06-001` | `OP-2024-11-00009` | `EDICION OC` | `ATENDIDO` | `LIMPIEZA` | `55005151` | `6220104000` | `90030030` | `Opex03587` | `72,581.52` | `0.00` | `43.41` | `1672.00` | `72,581.52` |
| `Ver Detalle` / `Descargar acta` / `Ver itemplans hijos` | `M-EXT-24-06-001` | `OP-2024-11-00010` | `CERTIFICACION OC` | `ATENDIDO` | `LIMPIEZA` | `55005151` | `6220104000` | `90030030` | `Opex03587` | `72,581.52` | `0.00` | `43.41` | `1672.00` | `72,581.52` |

### 5.2 Estados de Interfaz Esperados
1. **Indicador de Carga:** Al ejecutar el modal `FILTRAR` con `Aceptar`, se muestra el estado `Cargando` mientras el servicio responde.
2. **Columnas Responsivas y Visibilidad:** En resoluciones compactas, el expansor de fila muestra las columnas complementarias (`Fecha Valida` hasta `P*Q`) y el selector `Visibilidad de Columna` permite personalizar las columnas visibles.
3. **Protección de Integridad Histórica:** Si un registro OPEX carece de `Linea opex`, la fila se muestra normalmente con guion (`-`) o vacío en esa celda; si `P` es `0` o nulo, `Q` presenta `0.00`.

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Consulta general OPEX** | Usuario ingresa a `Orden de Compra > Solicitud OC Item Madre`. | Lista únicamente solicitudes OPEX con las 28 columnas oficiales y totales de paginación. |
| **Filtrado con guiones bajos residuales** | Usuario ingresa `M-EXT-24-06-001_` en el modal `FILTRAR`. | Limpia automáticamente los guiones bajos residuales y retorna las solicitudes de `M-EXT-24-06-001`. |
| **Limpieza de filtro en modal** | Usuario deja el campo `Itemplan` vacío y presiona `Aceptar`. | Restablece el listado completo de solicitudes OPEX. |
| **Certificación OC sin firma completa** | Existe una `CERTIFICACION OC` cuyo circuito de firmas está incompleto. | Queda excluida de la grilla en cumplimiento de `RN-PAN-008`. |
| **Certificación OC sin archivo de acta** | Fila `CERTIFICACION OC` con firma completada pero sin acta asociada. | Oculta el botón `Descargar acta` preservando `Ver Detalle` y `Ver itemplans hijos`. |
| **Preciario unitario `P` igual a cero o vacío** | Registro histórico atípico con `P = 0` o vacío. | Calcula y muestra `0.00` en la columna `Q` sin interrumpir la carga (`RN-PAN-009`). |
| **Búsqueda de Obra Madre CAPEX en bandeja OPEX** | Usuario filtra por `M-EXT-24-10-002` (presupuesto CAPEX). | Retorna lista vacía y muestra `MSG-PAN-023` (`RN-PAN-010`). |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-015 @smoke @happy_path
Scenario: Visualización de bandeja OPEX con 28 columnas contables y equivalencia P, Q y P*Q
  Given que el Analista de Finanzas OPEX ha iniciado sesión con permisos vigentes
  When navega a "Orden de Compra > Solicitud OC Item Madre"
  Then visualiza la grilla con las 28 columnas oficiales incluyendo "Ceco", "Cuenta", "Área funcional", "Linea opex", "P", "Q" y "P*Q"
  And comprueba que solo se muestran subproyectos de presupuesto OPEX (RN-PAN-010)
  And verifica que "Fecha creacion" muestra la hora y minutos reales almacenados
  And comprueba que no existen botones de validación manual, atención de OC ni carga de Excel (RN-PAN-005)

@HU-PAN-015 @happy_path @filter
Scenario: Filtrado mediante modal FILTRAR por Obra Madre y limpieza de guiones bajos
  Given que el usuario se encuentra en la bandeja OPEX
  When pulsa el botón "Filtrar", ingresa "M-EXT-24-06-001_" en el campo "Itemplan" y presiona "Aceptar"
  Then el sistema limpia los guiones bajos residuales y filtra las solicitudes OPEX de "M-EXT-24-06-001"
  And en las filas de "CREACION OC" y "EDICION OC" habilita únicamente "Ver Detalle"
  And en la fila "CERTIFICACION OC" con acta registrada habilita "Ver Detalle", "Descargar acta" y "Ver itemplans hijos" (RN-PAN-021)

@HU-PAN-015 @happy_path @export
Scenario: Exportación multiformato y visibilidad de columnas en bandeja OPEX
  Given que la bandeja OPEX despliega solicitudes filtradas
  When el usuario ajusta la "Visibilidad de Columna" y selecciona exportar en formato "Excel", "CSV" o "PDF"
  Then el sistema descarga el archivo respetando los filtros vigentes y las columnas contables OPEX sin alterar los datos

@HU-PAN-015 @negative @empty
Scenario: Estado vacío oficial MSG-PAN-023 al filtrar una obra sin solicitudes OPEX
  Given que el usuario abre el modal "FILTRAR" en la bandeja OPEX
  When ingresa el código de Obra Madre CAPEX "M-EXT-24-10-002" y pulsa "Aceptar"
  Then la bandeja muestra el mensaje oficial "MSG-PAN-023" sin producir errores de sistema

@HU-PAN-015 @negative @edge_case
Scenario: Protección contra división por cero en cálculo de Q y Línea OPEX nula
  Given una solicitud OPEX histórica con precio unitario "P" igual a "0" y sin "Linea opex" asignada
  When el usuario consulta la bandeja OPEX
  Then la fila se despliega normalmente mostrando "0.00" en la columna "Q" y guion o vacío en "Linea opex"

@HU-PAN-015 @negative @security
Scenario: Bloqueo de acceso por sesión expirada o falta de permisos
  Given que la sesión del usuario ha expirado o carece de permisos para la bandeja OPEX
  When intenta consultar o filtrar la bandeja
  Then el sistema impide el acceso y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Bandeja Administrativa de Solicitud OC Item Madre (OPEX) en Sistema Legacy

![Bandeja Administrativa de Solicitud OC Item Madre OPEX As-Is](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png)

* **Archivo Local:** [administrativo_orden_compra_solicitud_opex_pangeaco.png](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png)
* **Descripción Funcional:** Captura real del módulo administrativo `SOLICITUD OC ITEM MADRE` (presupuesto OPEX). Se observan la navegación activa `ORDEN DE COMPRA > SOLICITUD OC ITEM MADRE`, la barra de herramientas (`Buscar registros...`, `Visibilidad de Columna`, `PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), la grilla con registros históricos OPEX (`M-EXT-24-06-001`, `M-EXT-24-09-001`, `M-EXT-24-10-001`, `M-EXT-24-11-002`) mostrando transacciones `CREACION OC`, `EDICION OC` y `CERTIFICACION OC`, las 4 columnas contables OPEX (`Ceco`, `Cuenta`, `Área funcional`, `Linea opex`), los importes `Costo Total` y `Costo Sap`, el expansor de columnas complementarias (`Fecha Valida` hasta `P*Q`), los 3 botones contextuales en `CERTIFICACION OC` y el botón de acceso al modal `FILTRAR`.
* **Brecha / Mockup To-Be:** Pendiente adjuntar mockup To-Be en Figma alineado al Design System de GESOSIS.

---

## 9. Dependencias y Trazabilidad

* **Prerrequisitos Funcionales:** `HU-PAN-001` (Bandeja de Obras Madre), `HU-PAN-005` (Log Solicitudes OC) y `HU-USR-001` (Autenticación).
* **Historias Integradas por Acciones Contextuales:** `HU-PAN-017` (Modal Detalle de Posiciones SAP), `HU-PAN-002` (Modal Obras Hijas) y `HU-PAN-006` (Descarga de Acta Oficial).
* **Historia Hermana (CAPEX):** `HU-PAN-016` (Bandeja de Solicitudes OC de Obra Madre - Presupuesto CAPEX).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación y control RBAC `RN-GLO-002`).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 15)
  * Especificación Técnica SDD: [HU-PAN-015-tecnica.md](HU-PAN-015-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Estructura completa de las 28 columnas OPEX, buscador rápido, modal `FILTRAR`, visibilidad de columnas y exportación multiformato confirmadas en `HU-PAN-015-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-010`, `RN-PAN-021`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-023`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas legacy (validación manual, atención OC, reversión a pendiente y carga masiva de Excel) delimitadas expresamente.
- [x] Evidencia visual As-Is copiada localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando segregación OPEX (`RN-PAN-010`), filtro de firma completa (`RN-PAN-008`), cálculo `P`, `Q`, `P*Q` con protección de cero (`RN-PAN-009`), corrección de minutos en `Fecha creacion`, acciones contextuales (`RN-PAN-021`) y solo lectura estricta (`RN-PAN-005`).
- [ ] Exportaciones (`Excel`, `CSV`, `PDF`, `Copiar`, `Imprimir`) y estado vacío `MSG-PAN-023` verificados por QA.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
