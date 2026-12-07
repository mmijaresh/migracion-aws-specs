---
id: HU-PAN-018
title: "Especificación Funcional: Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto"
epic: HL-PAN-005 Consulta Histórica de Bandeja de Aprobación de Actas y Circuito de Firma Digital de Obra Madre
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
  - HU-PAN-002
  - HU-PAN-004
  - HU-PAN-006
applicable_business_rules:
  - RN-PAN-001
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-PAN-008
  - RN-PAN-011
  - RN-PAN-012
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
last_updated: 2026-12-07
---

# HU-PAN-018 -- Especificación Funcional: Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto

> **Audiencia:** Product Owners, Analistas Funcionales, UX/UI y Analistas de QA.  
> **Dominio / Bounded Context:** `pangeaco` (Gestión de Obra Madre / Aprobación de Acta — Modo estricto Solo Lectura)  
> **Épica Madre:** `HL-PAN-005` Consulta Histórica de Bandeja de Aprobación de Actas y Circuito de Firma Digital de Obra Madre  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Declaración de la Historia

### 1.1 Metadatos de Identificación
* **Código de Historia:** `HU-PAN-018`
* **Título:** Bandeja de Consulta Histórica de Aprobación de Actas de Obra Madre y Estado de Firma por Rol/Subproyecto
* **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)
* **Módulo Funcional:** Aprobación Acta / Bandeja Aprobación Acta (`APROBACIÓN DE ACTA - ITEM MADRE`)
* **Prioridad:** Alta
* **Estado:** `Validado_Funcional`
* **Prerrequisitos Obligatorios:** `HU-PAN-001` (Bandeja Obras Madre), `HU-PAN-002` (Modal Obras Hijas), `HU-PAN-004` (Log Aprobación de Acta), `HU-PAN-006` (Descarga de Acta Oficial) y `HU-USR-001` (Autenticación)
* **Flujo Oficial Asociado:** [consulta_aprobacion_acta.md](../../02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md) (`FLUJO-PAN-005`)

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-12-07 | Antigravity AI / Analista Funcional | Generación inicial en limpio a partir del borrador auditado `HU-PAN-018-input.md` y el flujo oficial `FLUJO-PAN-005`, formalizando la consola histórica `APROBACIÓN DE ACTA - ITEM MADRE` de 14 columnas en modo estricto de solo lectura (`RN-PAN-005`), la visibilidad global para el perfil Administrador y segmentada por rol/subproyecto/etapa para perfiles operativos (`RN-PAN-011`), la progresión de etapas de firma (`RN-PAN-003`) y la reutilización de accesos a Obras Hijas (`HU-PAN-002`) y descarga de Acta (`HU-PAN-006`, `RN-PAN-012`). |

### 1.3 Narrativa de Valor (Como / Quiero / Para)
* **Como:**
  * **Administrador Pangea / Auditor de Gobernanza:** Para consultar de forma global todas las solicitudes de certificación de Obras Madre (`CERTIFICACION OC`) junto con la etapa alcanzada en su circuito de firma digital (`Estado Firma`: `PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO SUPERVISOR`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE`, `RECHAZADO`), verificando sus datos contables (`Orden Compra`, `Costo Total`, `Ceco`, `Cuenta`, `Área Funcional`), sus obras hijas vinculadas y el archivo PDF del acta sin restricción de subproyecto.
  * **Aprobador por Rol en Subproyecto (`Jefe EECC` / `Jefe de Obra` / `Gerente`):** Para consultar el historial de actas de certificación de los subproyectos asignados a mi rol y etapa de firma (`RN-PAN-011`), verificando el sustento de obras hijas y descargando el documento PDF del acta en modalidad de solo lectura.
* **Quiero:** Visualizar la consola tabular `APROBACIÓN DE ACTA - ITEM MADRE` estructurada en 14 columnas técnico-contables y de gobernanza de firmas, disponer de un buscador rápido en tabla, un modal de filtrado multicriterio, selector de visibilidad de columnas, exportación multiformato (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`) y acciones por fila para consultar las Obras Hijas (`HU-PAN-002`) —con acceso a Evidencias de Campo (`HU-PAN-010`)— y descargar el archivo PDF del Acta Oficial (`HU-PAN-006`); operando al 100% en modalidad de solo lectura y eliminando cualquier acción de firma digital o cambio de estado.
* **Para:** Auditar el cumplimiento del circuito multinivel de firmas digitales de las actas de certificación de Obras Madre en la nueva plataforma cloud, garantizando la visibilidad segmentada según la matriz de gobernanza por rol y subproyecto y asegurando la inmutabilidad absoluta de las firmas históricas.

### 1.4 Matriz de Actores y Visibilidad (RBAC — `RN-PAN-011`)

| Actor / Perfil de Usuario | Alcance de Visibilidad | Acciones Habilitadas | Restricciones Operativas |
| :--- | :--- | :--- | :--- |
| **Administrador Pangea / Auditor de Gobernanza** | Global: 100% de solicitudes `CERTIFICACION OC` en todos los subproyectos y todas las etapas de firma (sin requerir asignación operativa por subproyecto) | Consultar las 14 columnas, filtrar por Obra Madre / Proyecto / Subproyecto / Estado Firma, buscar, ajustar columnas, exportar (`PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), abrir `Ver itemplans hijos` y `Descargar acta`. | Solo lectura estricta (`RN-PAN-005`); sin firma individual, validación masiva (`Validar all`) ni rechazo. |
| **Aprobador Operativo (`Jefe EECC` — Rol 3)** | Subproyectos asignados a su rol en Etapa 1 (`PENDIENTE EECC`) e histórico firmado de sus subproyectos | Consultar, filtrar dentro de su jurisdicción, exportar y revisar sustentos (`Ver itemplans hijos`, `Descargar acta`). | Sin visibilidad sobre subproyectos ajenos; solo lectura estricta. |
| **Aprobador Operativo (`Jefe de Obra` — Rol 2)** | Subproyectos asignados a su rol en Etapa 2 (`ATENDIDO EECC`) e histórico firmado de sus subproyectos | Consultar, filtrar dentro de su jurisdicción, exportar y revisar sustentos (`Ver itemplans hijos`, `Descargar acta`). | Sin visibilidad sobre subproyectos ajenos; solo lectura estricta. |
| **Aprobador Operativo (`Gerente` — Rol 1)** | Subproyectos asignados a su rol en Etapa 4 (`ATENDIDO JEFE OBRA`) e histórico firmado de sus subproyectos | Consultar, filtrar dentro de su jurisdicción, exportar y revisar sustentos (`Ver itemplans hijos`, `Descargar acta`). | Sin visibilidad sobre subproyectos ajenos; solo lectura estricta. |

---

## 2. Necesidad de Negocio y Matriz de Campos

### 2.1 Contexto Operativo
En PangeaCo, antes de que una solicitud de `CERTIFICACION OC` de Obra Madre pueda ser atendida financieramente en las bandejas administrativas de Órdenes de Compra (`HU-PAN-015` y `HU-PAN-016`, según `RN-PAN-008`), su Acta de Obra Madre debe superar un circuito secuencial de firmas digitales (`RN-PAN-003`):
1. **Etapa 1 (`PENDIENTE EECC`):** Primera instancia a cargo del representante de la Empresa Colaboradora (`Jefe EECC` — Rol 3).
2. **Etapa 2 (`ATENDIDO EECC`):** Pendiente de revisión técnica del `Jefe de Obra` (Rol 2).
3. **Etapa 4 (`ATENDIDO JEFE OBRA`):** Pendiente de aprobación ejecutiva del `Gerente` (Rol 1).
4. **Etapa 5 (`ATENDIDO GERENTE` / Firma Completada):** Culminación del circuito que habilita la solicitud en las bandejas OC.

En la plataforma migrada, la consola `APROBACIÓN DE ACTA - ITEM MADRE` opera como módulo de auditoría de gobernanza 100% de solo lectura (`RN-PAN-005`). Como mejora de gobernanza frente al sistema anterior, el perfil **Administrador** visualiza de inmediato el universo completo de solicitudes y etapas sin depender de estar inscrito en la matriz operativa de aprobadores por subproyecto, mientras los perfiles operativos consultan únicamente los subproyectos de su jurisdicción (`RN-PAN-011`).

### 2.2 Matriz de Controles de Consola y Modal de Filtrado

| Control en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional y Validaciones |
| :--- | :--- | :---: | :--- |
| **Cabecera `APROBACIÓN DE ACTA - ITEM MADRE`** | Título principal y miga de pan (`Bienvenido / Aprobación de acta`) | Sí | Identifica la consola histórica de gobernanza y aprobación de actas de Obra Madre accedida desde `Aprobación Acta > Bandeja Aprobación Acta`. |
| **Aviso de Orientación de Filtrado** | Banner informativo superior | No | Indica al usuario: *"Podrá filtrar la tabla haciendo clic al botón en la parte inferior derecha, 'filtrar'"*. |
| **Buscador Rápido en Tabla** | Campo de texto libre (`Buscar registros...`) | No | Filtra dinámicamente en tiempo real las filas visibles por código de Obra Madre, código de solicitud, proyecto, subproyecto, orden de compra, estado de firma o CeCo. |
| **Selector `Visibilidad de Columna`** | Desplegable con casillas de verificación | No | Permite mostrar u ocultar dinámicamente cualquiera de las 14 columnas de la tabla. |
| **Herramientas de Exportación** | Acciones `PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir` | No | Permite exportar o copiar los registros filtrados de la bandeja con sus 14 columnas de gobernanza y contabilidad. |
| **Botón `Filtrar` y Modal de Filtros** | Acción de apertura y diálogo modal | No | Despliega la ventana modal de filtrado multicriterio con los campos `Itemplan` (código de Obra Madre), `Proyecto` / `Subproyecto` y `Estado de Firma`, junto con las acciones `Aceptar` y `Cerrar`. |
| **Estado Vacío de la Tabla** | Mensaje informativo en grilla | No | Cuando no existen registros para los filtros seleccionados o para los subproyectos asignados al rol del usuario, muestra el mensaje oficial `MSG-PAN-025`. |
| **Paginación e Indicador de Registros** | Controles de paginación inferior | Sí | Muestra el contador (`Mostrando X de Y de un total de Z registros`) y la navegación entre páginas. |

### 2.3 Matriz de las 14 Columnas de la Grilla

| # | Nombre de Columna | Tipo de Dato / Control | ¿Obligatorio? | Comportamiento Funcional |
| :-: | :--- | :--- | :---: | :--- |
| **01** | **`(Acción)`** *(Encabezado de acciones)* | Contenedor de acciones de fila | Sí | Agrupa exclusivamente acciones de solo lectura: 1) `Ver itemplans hijos` (invoca modal transversal `HU-PAN-002` con acceso a evidencias `HU-PAN-010`) y 2) `Descargar acta` (visible únicamente cuando la Obra Madre cuenta con archivo de acta registrado según `RN-PAN-012`, invoca `HU-PAN-006`). Queda suprimida la acción legacy de firma/validación. |
| **02** | **`Itemplan`** | Texto alfanumérico | Sí | Código único de la Obra Madre (ej. `M-EXT-24-06-001`, `M-EXT-24-10-002`). |
| **03** | **`Solicitud`** | Texto alfanumérico | Sí | Código único de la solicitud de certificación de OC (ej. `OP-2024-11-00010`, `OP-2025-03-00002`). |
| **04** | **`Proyecto`** | Texto descriptivo | Sí | Nombre del proyecto al que pertenece la Obra Madre (ej. `PLAN 2024`). |
| **05** | **`Subproyecto`** | Texto descriptivo | Sí | Descripción del subproyecto asociado a la Obra Madre (ej. `LIMPIEZA`, `CABLEADO DE EDIFICIOS (CV)`). |
| **06** | **`EECC`** | Texto descriptivo | Sí | Razón social o nombre de la Empresa Colaboradora responsable (ej. `PANGEA`). |
| **07** | **`Orden Compra`** | Código SAP | No | Número de Orden de Compra SAP asociado a la solicitud (ej. `9405409490`, `9405619703`). |
| **08** | **`Costo Total`** | Importe numérico formateado | Sí | Sumatoria del costo de mano de obra de las posiciones vinculadas a la solicitud de certificación formateada a dos decimales (ej. `72,581.52`, `954,534.10`). |
| **09** | **`Estado Firma`** | Etiqueta de etapa de firma | Sí | Descripción oficial de la etapa de firma digital alcanzada por el acta: `PENDIENTE EECC`, `ATENDIDO EECC`, `ATENDIDO SUPERVISOR`, `ATENDIDO JEFE OBRA`, `ATENDIDO GERENTE` o `RECHAZADO` (`RN-PAN-003`). |
| **10** | **`Transaccion`** | Etiqueta textual | Sí | Tipo de transacción (exclusivamente `CERTIFICACION OC` en esta bandeja). |
| **11** | **`Estado Sol.`** | Etiqueta de estado | Sí | Estado administrativo de la solicitud de orden de compra (`EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`, `PENDIENTE`, `ATENDIDO`, `CANCELADO`). |
| **12** | **`Ceco`** | Código contable | No | Centro de Costo asociado a la solicitud (ej. `55005151`). |
| **13** | **`Cuenta`** | Código contable | No | Número de Cuenta Contable asociado a la solicitud (ej. `6220104000`). |
| **14** | **`Área Funcional`** | Código contable | No | Código de Área Funcional asociado a la solicitud (ej. `90030030`). |

### 2.4 Alcance Excluido (Fuera de Alcance)
* Acción `"Validar"` por fila para estampar firma digital del acta, avanzar etapa de firma o transicionar estados de la Obra Madre o de la solicitud.
* Acción de `"Validación Masiva Automática de Firmas"` (`Validar all`).
* Acción de rechazo o cancelación de firma digital.
* Especificación interna de los modales reutilizados de Obras Hijas (`HU-PAN-002`), Evidencias de Campo (`HU-PAN-010`), Log de Aprobación de Acta (`HU-PAN-004`) y Descarga de Acta Oficial (`HU-PAN-006`).

---

## 3. Reglas de Negocio (RN) y Mensajería Oficial

### 3.1 Catálogo de Reglas Aplicables

| Código RN | Nombre de la Regla | Categoría | Descripción Funcional Aplicada |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-001`** | Jerarquía Itemplan Madre/Hija | Integridad / Trazabilidad | Provee acceso directo desde cada fila al desglose de Obras Hijas (`HU-PAN-002`) y sus evidencias técnicas (`HU-PAN-010`). |
| **`RN-PAN-002`** | Certificación Económica Centralizada | Financiera / Contable | Expone los datos financieros consolidados sobre la Obra Madre (`Orden Compra`, `Costo Total`, `Ceco`, `Cuenta`, `Área Funcional`). |
| **`RN-PAN-003`** | Aprobación Multinivel para Acta IP MADRE | Gobernanza / Auditoría | El campo `Estado Firma` refleja la secuencia jerárquica del circuito de firmas (`EECC` $\rightarrow$ `Jefe de Obra` $\rightarrow$ `Gerente`). |
| **`RN-PAN-005`** | Inmutabilidad Estricta en Consulta Histórica | Bloqueante Read-Only | Consulta, filtrado y exportación 100% de solo lectura; suprime todos los controles de firma y cambio de estado. |
| **`RN-PAN-008`** | Visibilidad de Certificación OC Condicionada a Firma Completa | Gobernanza / Articulación | Permite auditar en esta bandeja las solicitudes `CERTIFICACION OC` en cualquier etapa de firma, explicando cuáles están habilitadas en las bandejas OC (`HU-PAN-015` y `HU-PAN-016`). |
| **`RN-PAN-011`** | Enrutamiento y Visibilidad por Rol, Subproyecto y Etapa | Gobernanza / Autorización | Administrador visualiza el 100% de registros y etapas; perfiles operativos visualizan únicamente los subproyectos asignados a su rol (`Jefe EECC` Etapa 1, `Jefe de Obra` Etapa 2, `Gerente` Etapa 4, más su histórico). |
| **`RN-PAN-012`** | Disponibilidad y Descarga Segura de Acta Oficial | Seguridad Documental | Muestra `Descargar acta` únicamente cuando existe documento registrado y descarga por canal seguro (`HU-PAN-006`). |
| **`RN-GLO-001`** | Transición Observable de Estados | Trazabilidad | Expone `Estado Firma` y `Estado Sol.` como etiquetas de auditoría histórica sin permitir cambios manuales. |
| **`RN-GLO-002`** | Autenticación y Rol Activo (RBAC) | Seguridad / Bloqueante | Requiere sesión vigente y rol autorizado; bloquea accesos inválidos con `MSG-ERR-001`. |

### 3.2 Catálogo Oficial de Mensajes (`MSG`)

| Código Oficial | Severidad | Texto Exacto del Mensaje | Condición de Activación |
| :--- | :--- | :--- | :--- |
| **`MSG-PAN-007`** | Éxito / Informativo | *"Iniciando descarga segura del documento de acta oficial..."* | Al accionar `Descargar acta` sobre una fila con documento registrado. |
| **`MSG-PAN-025`** | Informativo (Estado Vacío) | *"No existen actas de certificación registradas para los criterios o subproyectos asignados a su rol."* | Cuando no existen registros para los filtros o subproyectos del rol autenticado. |
| **`MSG-PAN-008`** | Advertencia / Error Cloud | *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."* | Cuando falla temporalmente la disponibilidad del archivo PDF en almacenamiento cloud. |
| **`MSG-PAN-005`** | Advertencia (Timeout) | *"Ha excedido el tiempo de espera en la consulta. Por favor seleccione un rango de fechas o proyecto más acotado."* | Cuando la consulta excede el tiempo máximo de respuesta del servidor. |
| **`MSG-ERR-001`** | Error / Bloqueo Seguridad | *"Su sesión ha expirado o no posee los permisos requeridos para consultar esta bandeja. Por favor inicie sesión nuevamente."* | Cuando la sesión caducó o el usuario carece de permisos para consultar la bandeja. |

---

## 4. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Segregación de Visibilidad por Rol (RN-PAN-011)"]
        start_node(["🟢 Inicio: Ingreso a Aprobación Acta > Bandeja Aprobación Acta"])
        auth_ok{"¿Sesión y permisos<br>vigentes (RN-GLO-002)?"}
        err_auth["Bloquear acceso y mostrar MSG-ERR-001"]
        check_role{"¿Perfil del usuario<br>autenticado?"}
        load_admin["Perfil Administrador / Auditoría: Cargar 100% de solicitudes CERTIFICACION OC"]
        load_op["Perfil Operativo: Filtrar por subproyectos asignados al rol y etapa de firma"]
        open_filter{"¿Aplica filtros en<br>modal Filtrar?"}
        apply_filter["Filtrar por Itemplan, Proyecto/Subproyecto o Estado Firma y pulsar Aceptar"]
        has_rows{"¿Existen actas de<br>certificación elegibles?"}
        empty_msg["Mostrar estado vacío oficial MSG-PAN-025"]
        render_grid["Renderizar grilla de 14 columnas en modo solo lectura (RN-PAN-005)"]
    end

    subgraph S2 ["2. Auditoría de Sustentos en Cascada y Exportación"]
        pick_act{"¿Qué acción realiza<br>el usuario?"}
        act_hijas["Abrir modal ITEMPLANS HIJAS (HU-PAN-002) y Evidencias (HU-PAN-010)"]
        act_acta["Notificar MSG-PAN-007 y descargar PDF Acta Oficial (HU-PAN-006 / RN-PAN-012)"]
        act_export["Exportar grilla: Excel, CSV, PDF, Copiar o Imprimir"]
        end_node(["🔴 Fin: Auditoría de Aprobación de Actas Completada"])
    end

    start_node --> auth_ok
    auth_ok -- "No" --> err_auth --> end_node
    auth_ok -- "Sí" --> check_role
    check_role -- "Administrador / Auditor" --> load_admin --> open_filter
    check_role -- "Jefe EECC / Jefe Obra / Gerente" --> load_op --> open_filter
    open_filter -- "Sí" --> apply_filter --> has_rows
    open_filter -- "No" --> has_rows
    has_rows -- "No" --> empty_msg --> open_filter
    has_rows -- "Sí" --> render_grid --> pick_act

    pick_act -- "Ver Obras Hijas" --> act_hijas --> end_node
    pick_act -- "Descargar Acta" --> act_acta --> end_node
    pick_act -- "Exportar" --> act_export --> end_node
```

---

## 5. Prototipos y Estados Observables To-Be

### 5.1 Matriz de Etapas de Firma Digital Observables (`Estado Firma`)

| Etapa | Estado Firma Observable | Responsable del Nivel | Efecto Administrativo Observable |
| :---: | :--- | :--- | :--- |
| **Etapa 1** | `PENDIENTE EECC` | `Jefe EECC` (Rol 3) | Primera instancia de conformidad de la Empresa Colaboradora. |
| **Etapa 2** | `ATENDIDO EECC` | `Jefe de Obra` (Rol 2) | Revisión técnica de obra pendiente de aprobación de jefatura. |
| **Etapa 3** | `ATENDIDO SUPERVISOR` | Supervisor Técnico | Registro histórico de visto bueno de supervisión cuando aplica. |
| **Etapa 4** | `ATENDIDO JEFE OBRA` | `Gerente` (Rol 1) | Instancia ejecutiva pendiente de firma gerencial final. |
| **Etapa 5** | `ATENDIDO GERENTE` | Histórico Consolidado | Firma completada; habilita la visibilidad de la certificación en bandejas OC (`RN-PAN-008`). |
| **Excepción** | `RECHAZADO` | Cualquier instancia | Registro histórico de acta devuelta o rechazada en su ciclo de firma. |

### 5.2 Ejemplo Referencial de Fila en Bandeja

| Acción | Itemplan | Solicitud | Proyecto | Subproyecto | EECC | Orden Compra | Costo Total | Estado Firma | Transaccion | Estado Sol. | Ceco | Cuenta | Área Funcional |
| :--- | :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Ver itemplans hijos` / `Descargar acta` | `M-EXT-24-06-001` | `OP-2024-11-00010` | `PLAN 2024` | `LIMPIEZA` | `PANGEA` | `9405409490` | `72,581.52` | `ATENDIDO GERENTE` | `CERTIFICACION OC` | `ATENDIDO` | `55005151` | `6220104000` | `90030030` |

---

## 6. Escenarios Operativos y Casos de Borde

| Escenario | Condición de Entrada | Comportamiento Esperado del Sistema |
| :--- | :--- | :--- |
| **Consulta por Administrador sin asignación operativa** | Administrador ingresa sin figurar en la matriz operativa de aprobadores por subproyecto. | Visualiza el 100% de solicitudes `CERTIFICACION OC` en todas sus etapas de firma (`RN-PAN-011`). |
| **Consulta por Aprobador Operativo** | `Jefe de Obra` asignado al subproyecto `LIMPIEZA` accede a la bandeja. | Visualiza exclusivamente las actas del subproyecto `LIMPIEZA` en su etapa e histórico (`RN-PAN-011`). |
| **Usuario operativo sin subproyectos asignados** | Usuario autenticado carece de subproyectos asignados en la matriz de gobernanza. | Presenta grilla vacía con el mensaje oficial `MSG-PAN-025` sin exponer datos ajenos. |
| **Solicitud sin documento PDF de acta registrado** | Fila `CERTIFICACION OC` sin documento de acta custodiado. | Oculta la acción `Descargar acta` preservando `Ver itemplans hijos` (`RN-PAN-012`). |
| **Navegación en cascada de 2 niveles de modales** | Usuario abre `Ver itemplans hijos` (`HU-PAN-002`) y luego `Evidencia` de una obra hija (`HU-PAN-010`). | Gestiona la superposición limpia de ambos modales conservando los filtros activos de la bandeja al cerrar. |
| **Acta en etapa pendiente histórica** | Registro histórico detenido en `PENDIENTE EECC` o `ATENDIDO JEFE OBRA`. | Se muestra como registro auditable sin habilitar ningún control de firma ni cambio de estado (`RN-PAN-005`). |

---

## 7. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-PAN-018 @smoke @happy_path
Scenario: Visualización global de la bandeja APROBACIÓN DE ACTA para Administrador con 14 columnas
  Given que el Administrador Pangea ha iniciado sesión con permisos vigentes
  When navega a "Aprobación Acta > Bandeja Aprobación Acta"
  Then visualiza la grilla con las 14 columnas oficiales incluyendo "Itemplan", "Solicitud", "Orden Compra", "Costo Total", "Estado Firma", "Transaccion", "Estado Sol.", "Ceco", "Cuenta" y "Área Funcional"
  And comprueba que se listan únicamente transacciones "CERTIFICACION OC" en todas sus etapas de firma (RN-PAN-011)
  And verifica que no existen botones de firma individual, "Validar all" ni rechazo (RN-PAN-005)

@HU-PAN-018 @happy_path @rbac
Scenario: Visibilidad restringida por rol y subproyecto para aprobador operativo
  Given que un usuario con rol "Jefe EECC" está asignado únicamente al subproyecto "LIMPIEZA"
  When consulta la bandeja "APROBACIÓN DE ACTA - ITEM MADRE"
  Then visualiza únicamente las solicitudes "CERTIFICACION OC" del subproyecto "LIMPIEZA" vinculadas a su etapa e histórico (RN-PAN-011)
  And al intentar filtrar por un subproyecto no asignado obtiene estado vacío oficial "MSG-PAN-025"

@HU-PAN-018 @happy_path @filter
Scenario: Filtrado multicriterio mediante modal Filtrar y exportación multiformato
  Given que el usuario abre el modal "Filtrar" en la bandeja de aprobación de actas
  When selecciona el subproyecto "LIMPIEZA" y el estado de firma "ATENDIDO GERENTE" y presiona "Aceptar"
  Then la grilla actualiza mostrando solo los registros coincidentes con su contador paginado
  And permite ajustar "Visibilidad de Columna" y exportar en "Excel", "CSV", "PDF", "Copiar" o "Imprimir"

@HU-PAN-018 @happy_path @reuse
Scenario: Inspección de Obras Hijas, Evidencias en cascada y Descarga segura de Acta
  Given que la bandeja presenta una fila de Obra Madre con acta registrada
  When el usuario selecciona "Ver itemplans hijos"
  Then se despliega el modal reutilizado "ITEMPLANS HIJAS" (HU-PAN-002) permitiendo abrir "Evidencia" (HU-PAN-010) sin perder los filtros de la bandeja
  When selecciona "Descargar acta"
  Then visualiza "MSG-PAN-007" y descarga el PDF del acta desde almacenamiento cloud (HU-PAN-006)

@HU-PAN-018 @negative @empty
Scenario: Estado vacío oficial MSG-PAN-025 cuando no existen actas elegibles
  Given que el usuario ingresa criterios sin coincidencias o carece de subproyectos asignados
  When la bandeja ejecuta la consulta
  Then despliega el mensaje informativo oficial "MSG-PAN-025" sin errores de sistema

@HU-PAN-018 @negative @security
Scenario: Bloqueo de acceso por sesión expirada o falta de permisos
  Given que la sesión del usuario ha expirado o carece de permisos para la bandeja
  When intenta acceder o filtrar la bandeja de aprobación de actas
  Then el sistema impide el acceso y muestra el mensaje oficial "MSG-ERR-001"
```

---

## 8. Evidencias Visuales As-Is

### Referencia Visual 01: Bandeja de Aprobación de Acta - Item Madre en Sistema Legacy

![Bandeja de Aprobación de Acta - Item Madre As-Is](assets/administrativo_aprobacion_acta_bandeja_pangeaco.png)

* **Archivo Local:** [administrativo_aprobacion_acta_bandeja_pangeaco.png](assets/administrativo_aprobacion_acta_bandeja_pangeaco.png)
* **Descripción Funcional:** Captura real de la vista `APROBACIÓN DE ACTA - ITEM MADRE` accedida desde el menú `APROBACION ACTA > BANDEJA APROBACION ACTA`. Muestra la barra superior (`Buscar registros...`, `Visibilidad de Columna`, `PDF`, `Excel`, `CSV`, `Copiar`, `Imprimir`), la cabecera tabular con las 14 columnas exactas (`(Acción)`, `Itemplan`, `Solicitud`, `Proyecto`, `Subproyecto`, `EECC`, `Orden Compra`, `Costo Total`, `Estado Firma`, `Transaccion`, `Estado Sol.`, `Ceco`, `Cuenta` y `Área Funcional`), el estado vacío informativo (que en el legacy ocurría cuando un Administrador no figuraba en la matriz operativa por subproyecto, corregido por `RN-PAN-011`) y los controles de paginación.
* **Brecha / Mockup To-Be:** Pendiente adjuntar mockup To-Be en Figma alineado al Design System de GESOSIS.

---

## 9. Dependencias y Trazabilidad

* **Prerrequisitos Funcionales:** `HU-PAN-001` (Bandeja Obras Madre), `HU-PAN-002` (Modal Obras Hijas), `HU-PAN-004` (Log Aprobación de Acta), `HU-PAN-006` (Descarga de Acta Oficial) y `HU-USR-001` (Autenticación).
* **Componentes Transversales Reutilizados:** `HU-PAN-002` (`ITEMPLANS HIJAS`), `HU-PAN-010` (Evidencias de Campo) y `HU-PAN-006` (Descarga segura de Acta Oficial).
* **Dependencia Compartida:** Dominio `usuarios` (Identidad, perfil Administrador y matriz de roles por subproyecto `RN-GLO-002`).
* **Referencias Oficiales del Repositorio:**
  * Flujo de Proceso: [consulta_aprobacion_acta.md](../../02_contexto/flujos/pangeaco/consulta_aprobacion_acta.md) (`FLUJO-PAN-005`)
  * Glosario del Dominio: [pangeaco.md](../../01_glosario/dominios/pangeaco.md)
  * Reglas de Negocio: [pangeaco.md](../../01_glosario/reglas_negocio/pangeaco.md) y [globales.md](../../01_glosario/reglas_negocio/globales.md)
  * Matriz de Dominio: [matriz_pangeaco.csv](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 18)
  * Especificación Técnica SDD: [HU-PAN-018-tecnica.md](HU-PAN-018-tecnica.md)

---

## 10. Quality Gates Funcionales (DoR / DoD)

### Definition of Ready (DoR)
- [x] Estructura completa de las 14 columnas, buscador rápido, modal `Filtrar`, visibilidad de columnas y exportación multiformato confirmadas en `HU-PAN-018-input.md`.
- [x] Reglas `RN-PAN-001`, `RN-PAN-002`, `RN-PAN-003`, `RN-PAN-005`, `RN-PAN-008`, `RN-PAN-011`, `RN-PAN-012`, `RN-GLO-001`, `RN-GLO-002` y mensajes `MSG-PAN-007`, `MSG-PAN-025`, `MSG-PAN-008`, `MSG-PAN-005`, `MSG-ERR-001` validados contra SSOT.
- [x] Exclusiones operativas legacy (firma individual, validación masiva `Validar all` y rechazo de firma) delimitadas expresamente.
- [x] Evidencia visual As-Is copiada localmente en `assets/`.

### Definition of Done (DoD)
- [ ] Escenarios BDD ejecutados en verde validando visibilidad global de Administrador, segregación por rol/subproyecto/etapa (`RN-PAN-011`), exclusividad de `CERTIFICACION OC`, navegación en cascada a Obras Hijas y Evidencias (`HU-PAN-002`, `HU-PAN-010`), descarga segura de acta (`HU-PAN-006`, `RN-PAN-012`) y modo solo lectura estricto (`RN-PAN-005`).
- [ ] Exportaciones (`Excel`, `CSV`, `PDF`, `Copiar`, `Imprimir`) y estado vacío `MSG-PAN-025` verificados por QA.
- [ ] Validación funcional aprobada por Product Owner e Integratel.
