---
id: HU-PAN-017
title: "Especificación Funcional: Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación"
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
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-017 -- Especificación Funcional: Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión Administrativa — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-004` Consulta Histórica Administrativa de Solicitudes de Órdenes de Compra (OPEX y CAPEX) de Obra Madre  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-017`
* **Título:** Consulta de Detalle de Posiciones SAP por Solicitud OC y Vínculo de Certificación
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Gestión Administrativa / Orden de Compra / Solicitud OC Item Madre (OPEX y CAPEX)
* **Prioridad:** Media
* **Estado:** `Validado_Funcional`
* **Prerrequisitos Obligatorios:** `HU-PAN-015` (Bandeja OC OPEX), `HU-PAN-016` (Bandeja OC CAPEX), `HU-PAN-002` (Modal Obras Hijas) y `HU-PAN-006` (Descarga de Acta Oficial)
* **Flujo Oficial Asociado:** [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio a partir del borrador auditado `HU-PAN-017-input.md` y el flujo oficial `FLUJO-PAN-004`, formalizando el modal transversal `DETALLE SOLICITUD` de 7 columnas SAP (`RN-PAN-021`), la equivalencia financiera con `Costo Total` (`RN-PAN-009`), la integración reutilizable de `Ver itemplans hijos` (`HU-PAN-002`) y `Descargar acta` (`HU-PAN-006`, `RN-PAN-012`) en filas `CERTIFICACION OC` y la inmutabilidad estricta de solo lectura (`RN-PAN-005`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Gestor Administrativo / Analista de Finanzas OPEX o CAPEX:** Para inspeccionar el desglose de posiciones SAP que componen una Solicitud de Orden de Compra (`ITEMPLAN`, `SUBPROYECTO`, `NOMBRE PROYECTO`, `COSTO MO`, `SOLPED`, `OC` y `POSICION`), y en aquellas solicitudes correspondientes a `CERTIFICACION OC`, acceder directamente desde la misma fila a la consulta de Obras Hijas vinculadas y a la descarga del PDF del Acta Oficial de Obra Madre.
  * **Auditor Financiero / Auditor SAP:** Para verificar la correspondencia exacta entre la posición de la orden de compra en SAP, el costo de mano de obra asignado a la posición y los sustentos de certificación (obras hijas liquidadas/certificadas y acta firmada) sin riesgo de modificar registros históricos.
* **Quiero:** Disponer en cada fila de las bandejas de Solicitudes OC OPEX (`HU-PAN-015`) y CAPEX (`HU-PAN-016`) de la acción `Ver Detalle` que despliegue la ventana modal `DETALLE SOLICITUD` con la grilla de 7 columnas de posiciones SAP, contar con buscador rápido, selector de visibilidad de columnas, paginación y exportación multiformato dentro del modal, e integrar en las filas de `CERTIFICACION OC` la invocación reutilizable del modal `ITEMPLANS HIJAS` (`HU-PAN-002`) y la descarga segura del `Acta Oficial` (`HU-PAN-006`); operando al 100% en modalidad de solo lectura.
* **Para:** Completar el circuito de auditoría financiera desde la bandeja contable hasta el nivel atómico de posición SAP y sus sustentos documentales de certificación, evitando duplicar desarrollos mediante la reutilización de componentes transversales y garantizando la inmutabilidad de la información histórica.

### 1.4 Matriz de Actores y Visibilidad (RBAC)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Gestor Administrativo / Analista de Finanzas OPEX** | Posiciones SAP y sustentos de solicitudes **OPEX** | Abrir `DETALLE SOLICITUD`, filtrar/exportar posiciones SAP; en `CERTIFICACION OC`, consultar `Ver itemplans hijos` y ejecutar `Descargar acta`. | Solo lectura (`RN-PAN-005`); sin acceso a posiciones de solicitudes CAPEX si no posee permiso CAPEX (`RN-GLO-002`). |
| **Gestor Administrativo / Analista de Finanzas CAPEX** | Posiciones SAP y sustentos de solicitudes **CAPEX** | Abrir `DETALLE SOLICITUD`, filtrar/exportar posiciones SAP; en `CERTIFICACION OC`, consultar `Ver itemplans hijos` y ejecutar `Descargar acta`. | Solo lectura (`RN-PAN-005`); cero modificación de `SOLPED`, `OC`, `POSICION` ni `COSTO MO`. |
| **Auditor Financiero / Auditor SAP** | Posiciones SAP y sustentos según permisos presupuestarios | Verificar coincidencia exacta entre `COSTO MO` acumulado y `Costo Total` (`P*Q`), revisar obras hijas, evidencias de campo y acta oficial firmada. | Solo lectura estricta; sin controles de atención, validación ni generación dinámica de actas. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En la gestión administrativa de Órdenes de Compra de PangeaCo, cada solicitud (`OP-YYYY-MM-XXXXX`) agrupa una o más posiciones presupuestarias vinculadas a Obras Madre, registrando su propio monto de mano de obra (`COSTO MO`) y su número de posición dentro de la Orden de Compra SAP (`POSICION`, ej. `1`). Tanto en la bandeja OPEX (`HU-PAN-015`) como en la bandeja CAPEX (`HU-PAN-016`), el analista financiero requiere abrir el modal `DETALLE SOLICITUD` para conciliar qué Obras Madre y posiciones integran el `Costo Total` de la solicitud.

Adicionalmente, cuando la fila auditada corresponde a una transacción `CERTIFICACION OC` (la cual ya completó su circuito de firmas conforme a `RN-PAN-008`), el auditor requiere verificar inmediatamente desde la misma fila las Obras Hijas que sustentan el monto (`HU-PAN-002` y sus evidencias en `HU-PAN-010`) y descargar el documento PDF del Acta Oficial firmada (`HU-PAN-006`, condicionado a `RN-PAN-012`), sin abandonar la bandeja administrativa de órdenes de compra.

### 2.2 Matriz de Controles, Acciones Contextuales y Columnas del Modal

| Campo / Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Acción de Fila: `Ver Detalle`** | Acción de fila transversal | Sí | Disponible en el 100% de las filas (`CREACION OC`, `EDICION OC`, `CERTIFICACION OC` y `ANULACION POS. OC`) de las bandejas OPEX (`HU-PAN-015`) y CAPEX (`HU-PAN-016`). Al seleccionarla, consulta las posiciones de la solicitud y abre la ventana modal `DETALLE SOLICITUD`. |
| **Ventana Modal: `DETALLE SOLICITUD`** | Diálogo modal emergente | Sí | Presenta encabezado `DETALLE SOLICITUD`, control superior de cierre (`X`), cuerpo con la barra de herramientas y grilla de 7 columnas de posiciones SAP, paginador y pie con acción `Cerrar`. |
| **Barra de Herramientas del Modal** | Buscador rápido, `Visibilidad de Columna` y exportación (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) | No | Permite buscar posiciones dentro de la solicitud consultada, personalizar columnas visibles y exportar o copiar el desglose SAP sin alterar los datos. |
| **Columna Modal 01: `ITEMPLAN`** | Texto alfanumérico | Sí | Código único de la Obra Madre vinculada a la posición de la solicitud (ej. `M-EXT-24-06-001`, `M-EXT-24-10-002`). |
| **Columna Modal 02: `SUBPROYECTO`** | Texto descriptivo | Sí | Denominación del subproyecto al que pertenece la Obra Madre (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). |
| **Columna Modal 03: `NOMBRE PROYECTO`** | Texto descriptivo | Sí | Nombre o denominación funcional de la Obra Madre (ej. `LIMPIEZA JUNIO`, `cableado edificios 2024`). |
| **Columna Modal 04: `COSTO MO`** | Importe numérico formateado | Sí | Monto de mano de obra de la posición con separador de miles y dos decimales (ej. `196,517.07`, `72,581.52`, `954,534.10`). La sumatoria de esta columna coincide exactamente con el `Costo Total` (`P*Q`) de la fila en la bandeja principal (`RN-PAN-009`). |
| **Columna Modal 05: `SOLPED`** | Código SAP | No | Número de Solicitud de Pedido / Cesta SAP asociado a la posición (ej. `8956798`, `9216351`). Se muestra vacío si la transacción no registra cesta. |
| **Columna Modal 06: `OC`** | Código SAP | No | Número de Orden de Compra SAP asociado a la posición (ej. `9405409490`, `9405619703`). |
| **Columna Modal 07: `POSICION`** | Texto numérico / alfanumérico | Sí | Número de posición dentro de la Orden de Compra SAP (ej. `1`). |
| **Estado Vacío del Modal** | Contenedor informativo en tabla | No | Si por alguna inconsistencia histórica la solicitud no registrara posiciones asociadas, muestra el mensaje oficial `MSG-PAN-024`. |
| **Acción `Cerrar` (Modal Detalle)** | Acción secundaria en pie de modal | Sí | Cierra la ventana modal `DETALLE SOLICITUD` y retorna el foco a la bandeja principal conservando filtros y página activa sin recargar. |
| **Acción Contextual: `Ver itemplans hijos`** | Acción contextual de fila | Condicional | Se habilita en la columna `Acción` de las bandejas OPEX y CAPEX **exclusivamente cuando la transacción de la fila es `CERTIFICACION OC`** (`RN-PAN-021`). Invoca el modal transversal `ITEMPLANS HIJAS` (`HU-PAN-002`) con sus montos, sumatoria consolidada y acceso a evidencias de campo (`HU-PAN-010`). Si no existen hijas registradas, muestra `MSG-PAN-002`. |
| **Acción Contextual: `Descargar acta`** | Acción contextual de fila | Condicional | Se habilita en la columna `Acción` de las bandejas OPEX y CAPEX **exclusivamente cuando la transacción es `CERTIFICACION OC` y la Obra Madre cuenta con documento de acta registrado** (`RN-PAN-012`, `RN-PAN-021`). Ejecuta la descarga directa del PDF del Acta Oficial (`HU-PAN-006`) notificando `MSG-PAN-007` al iniciar o `MSG-PAN-008` si no está disponible temporalmente. |

### 2.3 Alcance Excluido (Fuera de Alcance)
* Ventana modal editable `"ATENDER SOLICITUD"` con campos de entrada para digitar o modificar `SOLPED`, `OC`, `POSICION` y `COSTO SAP`, y acción `"Guardar"`.
* Acción obsoleta de generación dinámica de acta en PDF sin firmas físicas (reemplazada por la descarga del acta oficial firmada custodiada en almacenamiento cloud).
* Edición, creación o eliminación de posiciones SAP, o alteración de montos y estados de Obras Hijas.

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Permite navegar desde una solicitud `CERTIFICACION OC` de Obra Madre hacia sus Obras Hijas vinculadas (`HU-PAN-002`). |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Financiera / SAP | Muestra el vínculo económico entre la Obra Madre, su subproyecto, el `COSTO MO` de cada posición y los documentos SAP (`SOLPED`, `OC`, `POSICION`). |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | El modal de detalle, la exportación, la consulta de obras hijas y la descarga de acta son 100% de solo lectura e idempotentes. |
| **`RN-PAN-008`** | Visibilidad de Certificación OC Condicionada a Firma Completa | Gobernanza / Bloqueante | Las filas `CERTIFICACION OC` auditables en bandeja cuentan previamente con circuito de firmas digitales completado. |
| **`RN-PAN-009`** | Cálculo Financiero de Equivalencia `P`, `Q` y `P*Q` | Consistencia Financiera | La suma de la columna `COSTO MO` de las posiciones en `DETALLE SOLICITUD` coincide con el `Costo Total` (`P*Q`) de la bandeja principal. |
| **`RN-PAN-012`** | Disponibilidad y Descarga Segura de Acta Oficial | Seguridad Documental | La acción `Descargar acta` se habilita únicamente cuando existe acta registrada y descarga de forma segura en solo lectura (`HU-PAN-006`). |
| **`RN-PAN-021`** | Desglose de Posiciones SAP y Acciones Contextuales | Auditoría Modular | Define las 7 columnas obligatorias del modal `DETALLE SOLICITUD` y la habilitación exclusiva de `Ver itemplans hijos` y `Descargar acta` en `CERTIFICACION OC`. |
| **`RN-GLO-002`** | Autenticación y Rol Activo (RBAC) | Seguridad / Bloqueante | Requiere sesión vigente y permiso presupuestario acorde (`OPEX` o `CAPEX`); bloquea accesos no autorizados con `MSG-ERR-001`. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-007`** | Éxito / Informativo | *"Iniciando descarga segura del documento de acta oficial..."* | Al accionar `Descargar acta` en una fila `CERTIFICACION OC` con documento registrado. |
| **`MSG-PAN-024`** | Informativo (Estado Vacío) | *"La solicitud de orden de compra seleccionada no registra posiciones detalladas en el repositorio histórico."* | Al abrir `DETALLE SOLICITUD` para una solicitud sin posiciones asociadas. |
| **`MSG-PAN-002`** | Informativo (Estado Vacío) | *"La Obra Madre seleccionada no cuenta con Itemplans Hijas asociadas en el repositorio histórico."* | Al invocar `Ver itemplans hijos` sobre una Obra Madre sin obras hijas registradas (`HU-PAN-002`). |
| **`MSG-PAN-008`** | Advertencia / Error Cloud | *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."* | Cuando el archivo del acta no se encuentra disponible temporalmente al intentar su descarga. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta de posiciones excede el tiempo máximo de respuesta del servidor. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta información. Por favor inicie sesión nuevamente."* | Cuando caducó la sesión o el usuario intenta consultar posiciones de un presupuesto sin permiso. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Selección de Acción en Bandeja OPEX / CAPEX"]
        start_node(["🟢 Inicio: Fila en Bandeja Solicitudes OC (OPEX / CAPEX)"])
        check_tx{"¿Qué acción de auditoría<br>selecciona el usuario?"}
    end

    subgraph S2 ["2. Modal Transversal DETALLE SOLICITUD (Todas las Transacciones)"]
        req_pos["Consultar posiciones SAP de la solicitud seleccionada"]
        has_pos{"¿Registra posiciones<br>SAP históricas?"}
        empty_pos["Mostrar estado vacío MSG-PAN-024 en modal"]
        show_pos["Renderizar 7 columnas: ITEMPLAN, SUBPROYECTO, NOMBRE PROYECTO, COSTO MO, SOLPED, OC, POSICION"]
        tools_pos["Buscar, ajustar visibilidad de columnas o exportar (PDF/Excel/CSV/Copiar/Imprimir)"]
        close_pos["Pulsar Cerrar y volver a bandeja sin recargar"]
    end

    subgraph S3 ["3. Acciones Contextuales Exclusivas de CERTIFICACION OC (RN-PAN-021)"]
        check_cert{"¿La fila es<br>CERTIFICACION OC?"}
        open_hijas["Invocar modal reutilizable ITEMPLANS HIJAS (HU-PAN-002) y Evidencias (HU-PAN-010)"]
        check_acta{"¿Cuenta con acta<br>registrada (RN-PAN-012)?"}
        dl_acta["Notificar MSG-PAN-007 y descargar PDF desde Cloud Storage (HU-PAN-006)"]
        no_acta["Ocultar botón Descargar acta o notificar MSG-PAN-008 si falla disponibilidad"]
        end_node(["🔴 Fin: Auditoría de Posiciones y Sustentos Completada"])
    end

    start_node --> check_tx
    check_tx -- "Ver Detalle" --> req_pos --> has_pos
    has_pos -- "No" --> empty_pos --> close_pos --> end_node
    has_pos -- "Sí" --> show_pos --> tools_pos --> close_pos --> end_node

    check_tx -- "Ver itemplans hijos" --> check_cert
    check_tx -- "Descargar acta" --> check_cert
    check_cert -- "Sí: Ver Hijos" --> open_hijas --> end_node
    check_cert -- "Sí: Descargar Acta" --> check_acta
    check_acta -- "Sí" --> dl_acta --> end_node
    check_acta -- "No" --> no_acta --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Ejemplo Referencial de Grilla en Modal `DETALLE SOLICITUD`

| ITEMPLAN | SUBPROYECTO | NOMBRE PROYECTO | COSTO MO | SOLPED | OC | POSICION |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| `M-EXT-24-06-001` | `LIMPIEZA` | `LIMPIEZA JUNIO` | `196,517.07` | `8956798` | `9405409490` | `1` |
| `M-EXT-24-10-002` | `CABLEADO DE EDIFICIOS (CV)` | `cableado edificios 2024` | `954,534.10` | `9216351` | `9405619703` | `1` |

### 5.2 Matriz de Visibilidad de Acciones por Tipo de Transacción

| Tipo de Transacción en Bandeja | `Ver Detalle` (Modal 7 cols) | `Ver itemplans hijos` (`HU-PAN-002`) | `Descargar acta` (`HU-PAN-006`) |
| :--- | :---: | :---: | :---: |
| **`CREACION OC`** | Habilitado | No visible | No visible |
| **`EDICION OC`** | Habilitado | No visible | No visible |
| **`ANULACION POS. OC`** | Habilitado | No visible | No visible |
| **`CERTIFICACION OC`** *(con acta registrada)* | Habilitado | Habilitado | Habilitado |
| **`CERTIFICACION OC`** *(sin acta registrada)* | Habilitado | Habilitado | No visible (`RN-PAN-012`) |

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Detalle de solicitud con múltiples posiciones** | Solicitud OC agrupa 2 o más posiciones SAP. | Muestra todas las posiciones con su `COSTO MO` individual; la suma coincide con el `Costo Total` de la bandeja (`RN-PAN-009`). |
| **Solicitud sin `SOLPED` registrada** | Posición histórica de edición o certificación sin número de cesta en ese registro. | Despliega la celda `SOLPED` vacía manteniendo visibles las demás 6 columnas sin error de formato. |
| **Solicitud sin posiciones históricas** | Inconsistencia histórica donde la solicitud no tiene posiciones registradas. | Abre el modal `DETALLE SOLICITUD` y muestra el estado vacío oficial `MSG-PAN-024`. |
| **Consistencia transversal OPEX y CAPEX** | Usuario abre `Ver Detalle` desde OPEX (`HU-PAN-015`) y luego desde CAPEX (`HU-PAN-016`). | Se reutiliza exactamente el mismo componente modal con sus 7 columnas, barra de búsqueda y exportación. |
| **Certificación OC sin acta registrada** | Fila `CERTIFICACION OC` cuya Obra Madre no posee acta registrada. | Muestra `Ver Detalle` y `Ver itemplans hijos`, ocultando `Descargar acta` (`RN-PAN-012`). |
| **Acta temporalmente no disponible en cloud** | Fila `CERTIFICACION OC` con acta registrada cuyo archivo no responde al descargar. | Notifica `MSG-PAN-008` sin cerrar ni alterar la bandeja administrativa. |
| **Cierre de modal sin pérdida de estado** | Usuario aplica búsqueda dentro del modal y presiona `Cerrar` o `X`. | Cierra el modal y mantiene intactos los filtros, búsqueda y página vigente en la bandeja principal. |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-017 @smoke @happy_path
Scenario: Visualización del modal DETALLE SOLICITUD con 7 columnas SAP desde bandeja OPEX
  Given que el Analista de Finanzas OPEX consulta la bandeja "Solicitud OC Item Madre" (HU-PAN-015)
  And la solicitud "OP-2024-06-00002" de la obra "M-EXT-24-06-001" tiene "Costo Total" igual a "196,517.07"
  When presiona "Ver Detalle" en la fila de "OP-2024-06-00002"
  Then se despliega el modal "DETALLE SOLICITUD" con las columnas "ITEMPLAN", "SUBPROYECTO", "NOMBRE PROYECTO", "COSTO MO", "SOLPED", "OC" y "POSICION"
  And comprueba que la suma de "COSTO MO" coincide con "196,517.07" (RN-PAN-009)
  And comprueba que no existen campos editables ni botón "Guardar" (RN-PAN-005)

@HU-PAN-017 @happy_path @capex
Scenario: Reutilización transversal del modal DETALLE SOLICITUD desde bandeja CAPEX
  Given que el Analista de Finanzas CAPEX consulta la bandeja CAPEX (HU-PAN-016)
  When presiona "Ver Detalle" en la fila de la solicitud "OP-2025-03-00002" de "M-EXT-24-10-002"
  Then se despliega el mismo modal transversal "DETALLE SOLICITUD" con sus 7 columnas SAP
  And permite buscar registros, ajustar visibilidad de columnas y exportar en "Excel", "CSV" o "PDF"

@HU-PAN-017 @happy_path @certification
Scenario: Acciones contextuales de Obras Hijas y Descarga de Acta exclusivas de CERTIFICACION OC
  Given que la bandeja muestra una fila "EDICION OC" y una fila "CERTIFICACION OC" con acta registrada
  When el auditor revisa las acciones de cada fila
  Then la fila "EDICION OC" muestra únicamente la acción "Ver Detalle"
  And la fila "CERTIFICACION OC" muestra "Ver Detalle", "Ver itemplans hijos" y "Descargar acta" (RN-PAN-021)
  When presiona "Ver itemplans hijos" en la fila "CERTIFICACION OC"
  Then se despliega el modal reutilizado "ITEMPLANS HIJAS" (HU-PAN-002)
  When presiona "Descargar acta" en la fila "CERTIFICACION OC"
  Then visualiza "MSG-PAN-007" y descarga el archivo PDF oficial de la Obra Madre (HU-PAN-006)

@HU-PAN-017 @negative @empty
Scenario: Estado vacío MSG-PAN-024 para solicitud sin posiciones SAP registradas
  Given que la solicitud "OP-2023-01-00099" no registra posiciones en el repositorio histórico
  When el usuario presiona "Ver Detalle"
  Then el modal "DETALLE SOLICITUD" presenta el mensaje informativo oficial "MSG-PAN-024"

@HU-PAN-017 @negative @storage
Scenario: Aviso controlado MSG-PAN-008 cuando el documento de acta no está disponible en almacenamiento cloud
  Given que la fila "CERTIFICACION OC" muestra la acción "Descargar acta"
  And el archivo de acta no se encuentra disponible temporalmente en almacenamiento cloud
  When el usuario presiona "Descargar acta"
  Then el sistema muestra la advertencia oficial "MSG-PAN-008" manteniendo operativa la bandeja

@HU-PAN-017 @negative @security
Scenario: Bloqueo de acceso a posiciones CAPEX para usuario sin permiso CAPEX
  Given que un usuario autenticado posee únicamente permiso OPEX
  When intenta consultar el detalle de posiciones de una solicitud perteneciente a presupuesto CAPEX
  Then el sistema bloquea el acceso y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Disparadores de Detalle de Posiciones SAP, Hijos y Acta en Bandeja OPEX

![Disparadores de Detalle SAP, Hijos y Acta en Bandeja OPEX As-Is](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png)

* **Archivo Local:** [administrativo_orden_compra_solicitud_opex_pangeaco.png](assets/administrativo_orden_compra_solicitud_opex_pangeaco.png)
* **Descripción Funcional:** En la columna `Acción` de la grilla OPEX se evidencia cómo las filas `CREACION OC` y `EDICION OC` disponen únicamente de la acción `Ver Detalle`, mientras que las filas `CERTIFICACION OC` (`OP-2024-11-00010`, `OP-2024-11-00008`, `OP-2024-11-00004`) habilitan las 3 acciones de auditoría: `Ver Detalle`, `Descargar acta` y `Ver itemplans hijos`.

### Referencia Visual 02: Disparadores de Detalle de Posiciones SAP, Hijos y Acta en Bandeja CAPEX

![Disparadores de Detalle SAP, Hijos y Acta en Bandeja CAPEX As-Is](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)

* **Archivo Local:** [administrativo_orden_compra_solicitud_capex_pangeaco.png](assets/administrativo_orden_compra_solicitud_capex_pangeaco.png)
* **Descripción Funcional:** En la grilla CAPEX se verifica la misma regla contextual transversal: las filas `CREACION OC`, `EDICION OC` y `ANULACION POS. OC` muestran `Ver Detalle`, mientras que la fila `CERTIFICACION OC` (`OP-2025-03-00002` de la obra `M-EXT-24-10-002`) habilita `Ver Detalle`, `Descargar acta` y `Ver itemplans hijos`.
* **Brecha / Mockup To-Be:** Pendiente adjuntar mockup To-Be en Figma alineado al Design System de GESOSIS.

---

## 9. Dependencias y Trazabilidad

* **Prerrequisitos Funcionales:** `HU-PAN-015` (Bandeja OC OPEX), `HU-PAN-016` (Bandeja OC CAPEX), `HU-PAN-002` (Modal Obras Hijas) y `HU-PAN-006` (Descarga de Acta Oficial).
* **Componentes Transversales Reutilizados:** `HU-PAN-002` (`ITEMPLANS HIJAS`), `HU-PAN-010` (Evidencias de Campo desde Obras Hijas) y `HU-PAN-006` (Descarga segura de Acta Oficial).
* **Dependencia Compartida:** Dominio `usuarios` (Autenticación y permisos presupuestarios `RN-GLO-002`).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_solicitudes_oc_madre.md](../../02_contexto/flujos/pangeaco/consulta_solicitudes_oc_madre.md) (`FLUJO-PAN-004`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 17)
  * Especificación Técnica SDD: [HU-PAN-017-tecnica.md](HU-PAN-017-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Las 7 columnas obligatorias del modal `DETALLE SOLICITUD`, su barra de herramientas y las reglas de visibilidad contextual en `CERTIFICACION OC` confirmadas en `HU-PAN-017-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-009`, `RN-PAN-012`, `RN-PAN-021`, `RN-GLO-002` y mensajes `MSG-PAN-007`, `MSG-PAN-024`, `MSG-PAN-002`, `MSG-PAN-008`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas legacy (modal editable `"ATENDER SOLICITUD"` y generador dinámico sin firma) delimitadas expresamente.
- [x] Evidencias visuales As-Is OPEX y CAPEX copiadas localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando el modal de 7 columnas SAP, la paridad matemática de `COSTO MO` con `Costo Total` (`RN-PAN-009`), la reutilización transversal en OPEX y CAPEX, las acciones contextuales de `CERTIFICACION OC` (`RN-PAN-021`, `RN-PAN-012`) y el modo solo lectura estricto (`RN-PAN-005`).
- [ ] Exportaciones del modal (`Excel`, `CSV`, `PDF`, `Copiar`, `Imprimir`) y estados vacíos/error (`MSG-PAN-024`, `MSG-PAN-002`, `MSG-PAN-008`) verificados por QA.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
