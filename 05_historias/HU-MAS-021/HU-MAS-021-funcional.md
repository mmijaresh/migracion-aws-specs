---
id: HU-MAS-021
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX con Gobernanza RBAC B2B - Especificación Funcional"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-010
  - HU-MAS-012
successor_stories:
  - HU-MAS-022
  - HU-MAS-023
  - HU-MAS-024
  - HU-MAS-025
  - HU-MAS-026
  - HU-MAS-027
  - HU-MAS-028
applicable_business_rules:
  - RN-MAS-003
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-003
status: Generated
priority: High
target_audience:
  - Product Owner
  - Analistas Funcionales
  - Diseñadores UX/UI
  - QA Engineers
last_updated: "2026-11-11"
---

# HU-MAS-021 -- Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX con Gobernanza RBAC B2B
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Proyectos de Despliegue Móvil (`ROLE_GESTOR_DESPLIEGUE`), Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`) o Analista de Gestión Económica (`ROLE_GETEC`)
* **Quiero:** Acceder a una consola centralizada de consulta con filtros relacionales (Estado de solicitud, Promotores con segmentación B2B, Gerencia, Código de Solicitud y Código Itemplan), ejecutar búsquedas dinámicas y visualizar la grilla paginada de solicitudes de Orden de Compra CAPEX con sus atributos financieros, estado de tramitación, indicadores visuales de transacción y herramientas de ordenamiento y búsqueda en tiempo real
* **Para:** Supervisar de forma integral el parque de solicitudes de Orden de Compra bajo gasto de capital (CAPEX) en Más Despliegue, garantizando el aislamiento de datos corporativos de promotores B2B (`RN-GLO-003`) y facilitando la identificación inmediata de solicitudes pendientes de creación, edición, certificación, anulación o desvío a quiebres para su atención downstream.

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
En la gestión de obras de telecomunicaciones de Más Despliegue financiadas mediante presupuesto de inversión (**CAPEX**), los gestores y administradores requieren una consola única que centralice todas las solicitudes generadas a lo largo del ciclo de vida de la obra: emisión de la orden inicial, adendas económicas de incremento de costo, certificaciones contables de liquidación y bajas de posiciones.

Esta bandeja proporciona un tablero de supervisión ágil y potente con filtros combinados, asegurando que las cuentas corporativas con acuerdos de confidencialidad B2B operen bajo una estricta segregación visual (`RN-GLO-003`), de modo que los operadores con perfil exclusivo B2B solo vean sus obras y los operadores estándar no tengan acceso a proyectos corporativos protegidos. Además, desde cada fila de la grilla se habilitan de forma contextual los botones de acción para las microhistorias especializadas de detalle, validación y certificación.

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|:---:|---|---|
| `lblTituloBandeja` | Etiqueta / Header | No (Display) | Despliega el título principal: "Bandeja de Gestión de Órdenes de Compra CAPEX". | Texto estático con badge de dominio `Más Despliegue` y modalidad `CAPEX`. |
| `pnlFiltros` | Panel Colapsable | No (Display) | Agrupa los controles de filtrado relacional. | Permite expandir o colapsar el panel de criterios de búsqueda para optimizar el espacio visual de la grilla. |
| `cboEstado` | Selector Desplegable | No | Permite filtrar las solicitudes por su estado transaccional. | Opciones: `Todos`, `PENDIENTE`, `ATENDIDO`, `CANCELADO`, `EN ESPERA DE EDICION`, `EN ESPERA DE ACTA`. |
| `cboPromotores` | Selector Selección Múltiple | No | Permite filtrar por uno o varios promotores de la obra. | Gobernado por `RN-GLO-003`:<br>• Si el usuario tiene acceso exclusivo B2B (`ONLY_B2B`), el control se fija bloqueado en el promotor B2B.<br>• Si tiene acceso corporativo estándar (`ALL_EXCEPT_B2B`), el promotor B2B se oculta de la lista.<br>• Si tiene acceso irrestricto, permite selección múltiple libre. |
| `cboGerencia` | Selector Desplegable | No | Filtra por la gerencia responsable de la obra. | Carga el catálogo de gerencias activas. |
| `txtCodigoSolicitud` | Cuadro de Texto | No | Permite buscar por el código exacto de la solicitud. | Admite correlativo anual `YYYY-MM-XXXXX` (hasta 15 caracteres). |
| `txtItemplan` | Cuadro de Texto | No | Permite buscar por el código de la obra (Itemplan). | Campo alfanumérico estándar (13 a 16 caracteres, ej. `26-4220000002`). |
| `btnConsultar` | Botón Acción Primario | **Sí** | Ejecuta la consulta combinada al backend. Dispara evento `onClick`. | Envía los parámetros configurados, muestra el spinner y refresca la grilla paginada. |
| `btnLimpiarFiltros` | Botón Acción Secundario | No | Restablece los filtros a sus valores predeterminados. Dispara evento `onClick`. | Limpia los campos de texto y resetea los selectores al valor por defecto, ejecutando una nueva búsqueda. |
| `spnCargandoBandeja` | Indicador de Progreso | No (Display) | Informa que la bandeja está recuperando datos del servidor. | Spinner reactivo que previene interacciones duplicadas durante la consulta. |
| `tblSolicitudesOcCapex` | Grilla DataTable | **Sí** | Despliega el listado de solicitudes con sus atributos de negocio. | Grilla interactiva paginada (10/25/50/100 registros), ordenable por columna y con buscador en memoria. |
| `lblColAcciones` | Columna Grilla | **Sí** | Agrupa los botones de acción contextuales por fila. | Los botones se habilitan condicionalmente según la tipología (`CREACION`, `EDICION`, `CERTIFICACION`, `ANULACION`) y el estado (`PENDIENTE`). |
| `icnVerDetalleSolicitud` | Botón Icono (Lupa) | **Sí** | Abre el modal de auditoría de detalle de obra y desglose de POs. | Invoca la historia sucesora [HU-MAS-022](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-022/HU-MAS-022-input.md). Disponible en todas las filas. |
| `icnValidarEdicion` | Botón Icono (Check verde) | No (Condicional) | Dispara la conciliación de Costo SAP para solicitudes de Edición. | Visible únicamente si `Transacción == EDICION OC` y `Estado == PENDIENTE`. Invoca [HU-MAS-023](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-023/HU-MAS-023-input.md). |
| `icnCertificarSolicitud` | Botón Icono (Moneda) | No (Condicional) | Abre el formulario de imputación de código contable de certificación. | Visible únicamente si `Transacción == CERTIFICACION OC` y `Estado == PENDIENTE`. Invoca [HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md). |
| `icnAnularPosicionOc` | Botón Icono (Maletín) | No (Condicional) | Inicia el flujo de baja de posición de OC. | Visible si `Transacción == ANULACION POS. OC` y `Estado == PENDIENTE`. Invoca [HU-MAS-025](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-025/HU-MAS-025-input.md). |
| `icnSuspenderQuiebre` | Botón Icono (Cruz roja) | No (Condicional) | Abre el modal de derivación de solicitud a quiebre presupuestal. | Visible en solicitudes `PENDIENTE` que presenten observaciones presupuestales. Invoca [HU-MAS-026](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-026/HU-MAS-026-input.md). |
| `icnDescargarActaPdf` | Botón Icono (PDF) | No (Condicional) | Descarga el documento formal del Acta de Certificación suscrita. | Visible si existe acta digital generada. Invoca [HU-MAS-027](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-027/HU-MAS-027-input.md). |
| `icnVerEvidenciasAws` | Botón Icono (Carpeta) | No (Condicional) | Abre la galería de evidencias fotográficas en Amazon S3. | Visible para obras con repositorio de fotos vinculado. Invoca [HU-MAS-028](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-028/HU-MAS-028-input.md). |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de orden de compra cuenta con un código correlativo anual (`YYYY-MM-XXXXX`) y vincula estrictamente una única obra (Itemplan).
* **`RN-GLO-003` (Gobernanza de Acceso RBAC para Promotores B2B):**
  - **Perfil B2B Exclusivo (`VIEW_ONLY_B2B`):** El usuario solo tiene autorización para consultar y operar solicitudes pertenecientes al promotor B2B. Los demás promotores no son accesibles ni visualizables.
  - **Perfil Corporativo General (`VIEW_ALL_DATA_EXCEPT_B2B`):** El usuario tiene expresamente bloqueado el acceso a obras y solicitudes del promotor B2B para salvaguardar acuerdos de confidencialidad comercial.
  - **Perfil Irrestricto (`UNRESTRICTED`):** Usuarios con rol de administración global acceden al universo completo de promotores.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional y de Consulta):** Los accesos y filtros aplicados en la consulta quedan registrados en las trazas de auditoría de la plataforma.
* **`RN-GLO-002` (Control de Concurrencia y Consistencia):** La bandeja refleja el estado en tiempo real de cada expediente, evitando que dos operadores procesen la misma solicitud simultáneamente.

### 3.2 Catálogo Oficial de Mensajería del Sistema
* **Seguridad y Sesión:**
  * `MSG-MAS-ADM-003`: `"Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."`
* **Integridad de Datos:**
  * `MSG-MAS-ADM-007`: `"Error interno: la solicitud no cuenta con Itemplan asociado."`
* **Información:**
  * `MSG-MAS-ADM-011`: `"No se encontraron solicitudes de Orden de Compra para los criterios ingresados."`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Gobernanza RBAC B2B"]
        start_node(["🟢 Inicio: Acceso a Bandeja de OC CAPEX"]) --> check_auth{"¿Sesión activa y scope autorizado?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden / Redirigir a Login"]
        check_auth -- "Sí" --> eval_b2b{"¿Perfil de acceso B2B del usuario?"}
        eval_b2b -- "ONLY_B2B" --> lock_b2b["🔒 Bloquear cboPromotores en Promotor B2B"]
        eval_b2b -- "ALL_EXCEPT_B2B" --> hide_b2b["🚫 Excluir Promotor B2B de cboPromotores"]
        eval_b2b -- "UNRESTRICTED" --> full_b2b["🔓 Habilitar catálogo completo de promotores"]
        lock_b2b --> render_console["📋 Desplegar Consola con Filtros de Cabecera"]
        hide_b2b --> render_console
        full_b2b --> render_console
    end

    subgraph S2 ["2. Configuración y Búsqueda"]
        render_console --> set_filters["📝 Operador configura filtros: cboEstado, cboGerencia, txtCodigoSolicitud, txtItemplan"]
        set_filters --> click_search["👆 Clic en btnConsultar"]
        click_search --> show_spn["⏳ Activar spnCargandoBandeja"]
    end

    subgraph S3 ["3. Consulta y Presentación en Grilla"]
        show_spn --> query_backend["⚙️ Ejecutar búsqueda paginada en el backend"]
        query_backend --> check_results{"¿Existen registros coincidentes?"}
        check_results -- "No" --> show_empty["ℹ️ Mostrar mensaje informativo: MSG-MAS-ADM-011"]
        check_results -- "Sí" --> render_table["📊 Renderizar tblSolicitudesOcCapex con atributos completos"]
        render_table --> apply_badges["🏷️ Asignar Badges semánticos de Estado y Transacción"]
        apply_badges --> enable_buttons["🔘 Habilitar botones de acción según tipología de la solicitud"]
        show_empty --> end_node(["🔴 Fin: Bandeja en Espera de Acción"])
        enable_buttons --> end_node
    end
```

---

## 5. Casos de Uso y Escenarios Detallados

### 5.1 Caso de Uso Principal (Happy Path)
1. El Gestor de Despliegue con rol `ROLE_GESTOR_DESPLIEGUE` ingresa a la bandeja de gestión de Órdenes de Compra CAPEX.
2. El sistema evalúa sus permisos y despliega la consola con los filtros relacionales.
3. El operador selecciona el estado `"PENDIENTE"`, la gerencia responsable y hace clic en `btnConsultar`.
4. El sistema realiza la búsqueda y presenta las solicitudes coincidentes en `tblSolicitudesOcCapex`.
5. Cada fila exhibe el código de solicitud correlativo, código de Itemplan, promotor, gerencia, proyecto, subproyecto, contratista, PEP 2, Cesta, número de OC e importes financieros.
6. El operador puede inspeccionar el detalle de obra haciendo clic en el icono de lupa (`icnVerDetalleSolicitud`), abriendo el modal de [HU-MAS-022](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-022/HU-MAS-022-input.md).

### 5.2 Casos de Excepción y Flujos Alternos
* **Segregación de Promotor B2B Exclusivo:** Si un usuario pertenece a una contrata o célula B2B (`ONLY_B2B`), el combo de promotores aparece bloqueado en el promotor B2B y las consultas filtran automáticamente solo obras B2B, impidiendo el acceso a proyectos no B2B (`RN-GLO-003`).
* **Exclusión de Promotor B2B para Usuarios Estándar:** Si el usuario tiene perfil `ALL_EXCEPT_B2B`, el promotor B2B ni siquiera aparece listado en las opciones y sus expedientes nunca son visibles en la grilla.
* **Búsqueda sin Resultados:** Si los filtros no coinciden con ningún registro, la grilla se muestra vacía con el mensaje descriptivo `MSG-MAS-ADM-011`.
* **Restablecimiento de Filtros:** Al hacer clic en `btnLimpiarFiltros`, se limpian los campos y se ejecuta una búsqueda predeterminada sin recargar la página.

---

## 6. Matriz de Trazabilidad e Integraciones Funcionales

| Elemento Origen | Elemento Destino | Tipo de Enlace | Propósito Operativo |
|---|---|:---:|---|
| Consola Legacy `/createOC` | Consola Angular `/mas-despliegue/administrativo/bandeja-oc-capex` | Migración To-Be | Modernización de la consola a Angular 18+ con componentes Standalone y Signals. |
| Controlador Legacy `C_creacion_oc.php` | `ms-obras-mas-despliegue` | Backend Target | Desacoplamiento a microservicio Spring Boot 3 con arquitectura Cloud-Native. |
| `HU-MAS-010` (Creación OC CAPEX) | `HU-MAS-021` | Pre-requisito | Generación previa de la solicitud de creación de OC en estado pendiente. |
| `HU-MAS-012` (Bandeja OC) | `HU-MAS-021` | Pre-requisito | Contexto administrativo macro de órdenes de compra en Más Despliegue. |
| `HU-MAS-021` | `HU-MAS-022` (Detalle Obra y POs) | Sucesor Funcional | Despliegue modal de auditoría de partidas y Purchase Orders. |
| `HU-MAS-021` | `HU-MAS-023` (Validación Edición) | Sucesor Funcional | Conciliación de Costo SAP para solicitudes de edición en estado pendiente. |
| `HU-MAS-021` | `HU-MAS-024` (Certificación Operativa) | Sucesor Funcional | Asignación de código contable de certificación para solicitudes pendientes. |
| `HU-MAS-021` | `HU-MAS-025` (Anulación Posición) | Sucesor Funcional | Validación de anulación de posiciones de OC. |
| `HU-MAS-021` | `HU-MAS-026` (Quiebres Capex) | Sucesor Funcional | Desvío de solicitudes suspendidas a la bandeja de quiebres presupuestales. |
| `HU-MAS-021` | `HU-MAS-027` (Acta PDF) | Sucesor Funcional | Generación y descarga del Acta de Certificación formal en PDF. |
| `HU-MAS-021` | `HU-MAS-028` (Evidencias AWS S3) | Sucesor Funcional | Auditoría y descarga de fotos de obra alojadas en Amazon S3. |

---

## 7. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-MAS-021 @smoke @happy_path
Scenario: Consulta general conforme con filtros combinados en bandeja de OC CAPEX
  Given el usuario con rol "ROLE_GESTOR_DESPLIEGUE" y scope "mas_despliegue:orden_compra_capex:read" está autenticado en HubLean
  And accede a la bandeja de gestión de Órdenes de Compra CAPEX
  When selecciona el estado "PENDIENTE", la gerencia "GERENCIA DE DESPLIEGUE" y pulsa "btnConsultar"
  Then el backend procesa la consulta relacional con paginación
  And despliega en "tblSolicitudesOcCapex" las solicitudes coincidentes con sus atributos completos
  And asigna a cada fila sus badges de estado y transacción correspondientes
  And habilita los botones de acción contextuales según la tipología y estado de la solicitud

@HU-MAS-021 @security @rbac @b2b
Scenario: Restricción de visibilidad para usuario con perfil exclusivo B2B
  Given el usuario autenticado posee el claim "custom:b2b_access == ONLY_B2B"
  When se inicializa la consola de gestión de OC CAPEX
  Then el control "cboPromotores" se fija automáticamente en el promotor B2B y permanece bloqueado
  And la grilla muestra exclusivamente registros pertenecientes al promotor B2B
  And ninguna solicitud corporativa estándar es visible ni consultable en la bandeja (RN-GLO-003)

@HU-MAS-021 @security @rbac @b2b
Scenario: Exclusión de datos de promotores B2B para usuario corporativo estándar
  Given el usuario autenticado posee el claim "custom:b2b_access == ALL_EXCEPT_B2B"
  When despliega las opciones del selector "cboPromotores"
  Then la opción del promotor B2B no está presente en la lista desplegable
  And al ejecutar la consulta, el backend excluye estrictamente cualquier registro vinculado al promotor B2B

@HU-MAS-021 @query @itemplan
Scenario: Búsqueda directa por código de Itemplan específico
  Given el operador ingresa un código de Itemplan existente ("26-4220000002") en "txtItemplan"
  When pulsa "btnConsultar" o presiona la tecla Enter
  Then el sistema recupera la solicitud vinculada a dicha obra
  And despliega en la grilla el código de solicitud, número de OC, Cesta, PEP 2 e importes financieros

@HU-MAS-021 @query @no_results
Scenario: Presentación de grilla ante consulta sin registros coincidentes
  Given el operador ingresa criterios de búsqueda que no corresponden a ninguna solicitud registrada
  When pulsa el botón "btnConsultar"
  Then la grilla "tblSolicitudesOcCapex" no despliega filas de datos
  And visualiza el mensaje informativo "No se encontraron solicitudes de Orden de Compra para los criterios ingresados." (MSG-MAS-ADM-011)

@HU-MAS-021 @alternative @reset
Scenario: Restablecimiento de filtros de búsqueda a valores predeterminados
  Given el analista ha configurado múltiples filtros en la bandeja
  When pulsa el botón "btnLimpiarFiltros"
  Then todos los controles de filtro se restablecen a su estado inicial
  And la grilla ejecuta automáticamente una nueva consulta con la configuración predeterminada
```

---

## 8. Matriz de Permisos y Autorizaciones (RBAC / ABAC)

| Rol del Usuario | Consulta General | Consulta B2B Exclusiva | Acciones de Validación / Edición | Scope OAuth2 Requerido |
|---|:---:|:---:|:---:|---|
| **Gestor de Despliegue (`ROLE_GESTOR_DESPLIEGUE`)** | **Sí** | Condicionado por claim | **Sí** | `mas_despliegue:orden_compra_capex:read` |
| **Administrador de OC (`ROLE_ADMIN_OC`)** | **Sí** | Condicionado por claim | **Sí** | `mas_despliegue:orden_compra_capex:read` |
| **Analista GETEC (`ROLE_GETEC`)** | **Sí** | Condicionado por claim | **Sí** | `mas_despliegue:orden_compra_capex:read` |
| **Contratista / Supervisor (`ROLE_CONTRATISTA`)** | No | No | No | Ninguno |

---

## 9. Supuestos y Dependencias Funcionales

1. **Catálogos Maestros:** Se asume que los catálogos de gerencias, promotores y subproyectos se encuentran sincronizados y activos en la base de datos de Más Despliegue.
2. **Disponibilidad de Microhistorias Accesorias:** Las acciones avanzadas por fila (detalle de POs, conciliación de Costo SAP, certificación y desvío a quiebres) son gobernadas por sus respectivas microhistorias ([HU-MAS-022](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-022/HU-MAS-022-input.md) a [HU-MAS-028](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-028/HU-MAS-028-input.md)).
3. **Aislamiento Presupuestal CAPEX:** Esta consola supervisa exclusivamente solicitudes de financiamiento de capital (CAPEX). Las órdenes operativas OPEX son gobernadas en sus consolas dedicadas.

---

## 10. Glosario Funcional y Referencias

* **Bandeja de Órdenes de Compra CAPEX:** Consola principal de supervisión y gestión administrativa de expedientes de compra para proyectos de inversión móvil.
* **Itemplan:** Código unívoco del proyecto de obra en Más Despliegue (ej. `26-4220000002`).
* **Código de Solicitud:** Correlativo anual de identificación del trámite de orden de compra (ej. `2026-03-00012`).
* **Promotor B2B:** Cuenta comercial corporativa con acuerdos de exclusividad y aislamiento de datos (`RN-GLO-003`).
* **PEP 2:** Elemento de la Estructura de Desglose del Trabajo (WBS) de SAP que representa la bolsa presupuestal de inversión asignada a la obra.
* **Cesta:** Número agrupador de compra generado por SAP previo a la emisión formal de la Orden de Compra.

