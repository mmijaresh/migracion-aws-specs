---
id: "HU-MAS-082"
title: "Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PROV"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-080"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getMantLineaOpexProveedor"
  permission_db_id: 344
  endpoint: "/updateLineaOpexProveedor"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Reactive Form / Confirmation Dialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads)"
status: Validado_Funcional
priority: "Medium"
estimate_story_points: 6.00
effort_hours:
  frontend: 8.00
  qa: 2.00
  backend: 4.00
  total: 20.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-082: Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización y modernización del flujo de modificación de parámetros y suspensión operativa (*Soft Delete*) de asignaciones de **Línea de Gasto Operativo (OPEX) por Empresa Colaboradora** (módulo legacy `getMantLineaOpexProveedor`, acción `/updateLineaOpexProveedor`). Mediante un diálogo modal reactivo (`mdlEditLineaOpexProv`), el Analista de Finanzas (GETEC) o Supervisor de Finanzas puede actualizar los atributos de la asignación contractual o conmutar su estado operativo entre `ACTIVO` e `INACTIVO`, garantizando la prohibición estricta de eliminación física (`RN-GLO-001`), la trazabilidad inmutable y el bloqueo preventivo inmediato de emisión de órdenes de compra en el downstream operativo (`RN-MAS-022`).

```mermaid
flowchart LR
    subgraph S1 ["1. Selección y Apertura"]
        A["Click en 'Editar' en Grilla<br>(HU-MAS-080)"] --> B["Carga Asíncrona de Datos<br>GET /linea-opex-proveedor/{id}"]
        B --> C["mdlEditLineaOpexProv<br>Valores Vigentes Precargados"]
    end
    subgraph S2 ["2. Modificación de Parámetros"]
        C --> D{"¿Tipo de Modificación?"}
        D -- "Cambio de Estado" --> E["Conmutar cboEditEstado<br>ACTIVO (1) / INACTIVO (0)"]
        D -- "Parámetros Contractuales" --> F["Actualizar Promotor / Línea / Contrata"]
    end
    subgraph S3 ["3. Validación y Confirmación"]
        E --> G["dlgConfirmarEdicion<br>MSG-MAS-CNF-082 con advertencia OC"]
        F --> G
        G --> H{"¿Confirmado por Usuario?"}
        H -- Sí --> I["PUT /linea-opex-proveedor/{id}<br>o PATCH /estado"]
        H -- No --> J["Retorno a Modal sin Cambios"]
    end
    subgraph S4 ["4. Persistencia y Reflejo"]
        I --> K["Actualización Atómica BD<br>Auditoría usuario y timestamp"]
        K --> L["Toast MSG-MAS-SUC-082<br>Badge Actualizado en HU-MAS-080"]
    end
```

---

## 2. Especificación Funcional de Alto Nivel y Alcance

* **Como:** Analista GETEC (Finanzas) / Supervisor de Finanzas.
* **Quiero:** Modificar los parámetros contractuales de una asignación existente o alternar su estado operativo entre `ACTIVO` e `INACTIVO` mediante un diálogo modal con confirmación explícita.
* **Para:** Suspender temporal o definitivamente la emisión de órdenes de compra a una contrata sobre una partida OPEX sin eliminar el registro físico ni corromper el historial financiero de auditoría e imputaciones previas.

### Matriz de Controles y Acciones UI (Estándar Canónico)

| Identificador Control | Tipo de Control UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento Reactivo y Validación (Angular 18+) |
|---|---|:---:|---|---|
| `mdlEditLineaOpexProv` | Diálogo Modal (`MatDialog`) | Sí | Contenedor modal para edición y suspensión de la asignación. | Carga asíncrona de datos vigentes; bloqueo de backdrop. |
| `frmEditLineaOpexProv` | Formulario Reactivo | Sí | Gestiona controles y validaciones del registro a modificar. | Mantiene estado pristine hasta que el usuario altere algún valor. |
| `lblEditIdAsignacion` | Etiqueta de Solo Lectura | Sí | Identificador interno de la asignación (`id_lineaopex_proveedor`). | Visualización no editable con tipografía monospace. |
| `cboEditPromotor` | Selector Dropdown | Sí | Reasigna el Promotor de inversión. Dispara `selectionChange`. | Precargado con el valor actual. |
| `cboEditLineaOrigen` | Selector Dropdown | Sí | Reasigna la Línea OPEX Origen. Dispara `selectionChange`. | Precargado con el valor actual. |
| `cboEditProveedor` | Selector Dropdown | Sí | Reasigna la Empresa Colaboradora. Dispara `selectionChange`. | Dispara recarga en cascada de sub-líneas si se modifica contrata. |
| `cboEditLineaProv` | Selector Dropdown | Sí | Modifica la sub-línea autorizada. Dispara `selectionChange`. | Lista de sub-líneas correspondientes a la contrata seleccionada. |
| `cboEditEstado` | Selector / Toggle Estado | Sí | Conmuta entre `ACTIVO` (1) y `INACTIVO` (0). Dispara `change`. | Selector con badges visuales contextuales (Verde / Rojo). |
| `dlgConfirmarEdicion` | Diálogo Confirmación | Sí | Solicita confirmación explícita previa a la persistencia. | Mensaje `MSG-MAS-CNF-082` con advertencia de impacto en OCs. |
| `btnGuardarEdicion` | Botón Acción Principal | Sí | Dispara confirmación y envía actualización. Dispara `onClick`. | Deshabilitado si el formulario es pristine o inválido. |
| `btnCancelarEdicion` | Botón de Descarte | No | Cierra el modal sin guardar cambios. Dispara `onClick`. | Descarta cambios locales y cierra la ventana emergente. |
| `spnActualizando` | Indicador de Progreso | No | Informa estado de actualización asíncrona. | Spinner sobre el botón de guardado durante la llamada REST. |
| `tstNotificacionEdicion` | Notificación Toast | No | Alerta visual de éxito o error tras la operación. | Toast verde de éxito o rojo de error en esquina superior derecha. |

---

## 3. Criterios de Aceptación (Gherkin BDD)

```gherkin
@HU-MAS-082 @smoke @happy_path @update
Escenario: Actualización exitosa de parámetros de una asignación de Línea OPEX Proveedor
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" seleccionó la asignación ID "145" en la grilla principal
  Y abrió el modal "mdlEditLineaOpexProv" con los datos precargados
  Cuando modifica la sub-línea asignada seleccionando "MANTENIMIENTO PREVENTIVO MÓVIL" en "cboEditLineaProv"
  Y presiona el botón "btnGuardarEdicion"
  Y confirma la operación en el diálogo "dlgConfirmarEdicion"
  Entonces el sistema valida la coherencia de la nueva asignación
  Y persiste la actualización en la entidad "lineaopex_proveedor"
  Y registra el usuario responsable y timestamp de modificación según "RN-GLO-001"
  Y cierra el modal y despliega la notificación toast "MSG-MAS-SUC-082"
  Y la grilla principal actualiza la fila reflejando los nuevos valores

@HU-MAS-082 @happy_path @soft_delete
Escenario: Suspensión lógica de asignación presupuestal (Soft Delete)
  Dado que la asignación ID "145" se encuentra en estado "ACTIVO"
  Cuando el operador abre el modal de edición y cambia el selector "cboEditEstado" a "INACTIVO"
  Y pulsa "btnGuardarEdicion"
  Entonces se despliega el diálogo confirmatorio advirtiendo sobre el bloqueo de órdenes de compra
  Cuando el usuario confirma la acción
  Entonces el sistema actualiza "estado = 0" en la base de datos sin eliminar el registro físico
  Y cierra el diálogo modal
  Y la grilla principal muestra el badge "INACTIVO" en color rojo/gris para dicha fila

@HU-MAS-082 @happy_path @reactivation
Escenario: Reactivación operativa de una asignación suspendida previamente
  Dado que la asignación ID "145" se encuentra en estado "INACTIVO"
  Cuando el operador abre el modal de edición y cambia el selector "cboEditEstado" a "ACTIVO"
  Y confirma la actualización
  Entonces el sistema actualiza "estado = 1" en la base de datos
  Y la contrata queda rehabilitada para emitir órdenes de compra bajo dicha línea
  Y la grilla principal muestra el badge "ACTIVO" en color verde

@HU-MAS-082 @negative @not_found
Escenario: Error al intentar editar un identificador de asignación inexistente
  Dado que se invoca la edición con un identificador ID "999999" que no existe en el sistema
  Cuando se envía la petición de consulta o actualización
  Entonces el backend responde con código HTTP 404 Not Found y el mensaje "MSG-MAS-PRV-004"
  Y la interfaz notifica el error y no abre el formulario modal
```

---

## 4. Arquitectura de Integración y Servicios To-Be

* **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084).
* **Contratos REST:**
  * `GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}`: Carga el registro vigente para poblar el modal.
  * `PUT /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}`: Actualización integral de parámetros contractuales y/o estado.
  * `PATCH /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/{id}/estado`: Conmutación directa de estado operativo (*Soft Delete* / Reactivación).
* **Seguridad y Autorización:**
  * Scope: `mas_despliegue:presupuesto:linea_opex_proveedor:write`.
  * Roles RBAC: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Persistencia y Entidad BD:** Tabla `presupuesto.lineaopex_proveedor` en PostgreSQL Aurora con auditoría de modificación (`usuario_modificacion`, `fecha_modificacion`) y restricción `uq_lineaopex_prov_cuadrupla`.

---

## 5. Matriz de Trazabilidad y Dependencias

| Código Requerimiento | Descripción | Tipo | Estado | Dependencia |
|---|---|:---:|:---:|---|
| `HU-MAS-080` | Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor | Prerrequisito | Formalizada | Invoca el modal de edición desde la grilla principal. |
| `HU-MAS-081` | Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor | Hermana | Formalizada | Comparte catálogo de sublíneas y entidad relacional. |
| `HU-MAS-082` | Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor | Actual | **Generated** | Modificación y conmutación de estado operativo. |
| `HU-MAS-083` | Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Excel | Sucesora | Draft | Alta masiva complementaria. |

