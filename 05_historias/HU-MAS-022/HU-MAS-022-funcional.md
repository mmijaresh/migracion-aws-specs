---
id: HU-MAS-022
title: "Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX - Especificación Funcional"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories:
  - HU-MAS-023
  - HU-MAS-024
applicable_business_rules:
  - RN-MAS-003
  - RN-GLO-001
status: Generated
priority: High
target_audience:
  - Product Owner
  - Analistas Funcionales
  - Diseñadores UX/UI
  - QA Engineers
last_updated: "2026-11-11"
---

# HU-MAS-022 -- Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX
## Especificación Funcional Detallada

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Proyectos de Despliegue Móvil (`ROLE_GESTOR_DESPLIEGUE`), Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`) o Analista de Gestión Económica (`ROLE_GETEC`)
* **Quiero:** Seleccionar el icono de inspección (lupa) sobre cualquier solicitud en la bandeja de OC CAPEX para abrir una ventana modal interactiva de dos pestañas (`DETALLE OBRA` y `DETALLE PO`), inspeccionar los datos estructurales de la obra (WBS PEP 2, estación matriz, contratista, montos presupuestales) y examinar el desglose pormenorizado de las POs asociadas, visualizando partidas de baremo, descripciones técnicas, cantidades cotizadas vs ejecutadas, costos unitarios y motivos de cancelación si existieran
* **Para:** Auditar la consistencia técnica, contractual y económica de los trabajos liquidados antes de autorizar la edición de montos ([HU-MAS-023](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-023/HU-MAS-023-input.md)) o la certificación contable ([HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md)) de la orden de compra, garantizando que ninguna partida no autorizada sea imputada contra el presupuesto de capital de la obra (`RN-MAS-003`, `RN-GLO-001`).

---

## 2. Necesidad del Negocio y Matriz de Campos / Controles UI

### 2.1 Justificación Operativa y Valor de Negocio
Durante el ciclo de vida de una solicitud de Orden de Compra CAPEX, el analista financiero o gestor técnico no puede validar adendas de incremento ni aprobar certificaciones a ciegas basándose únicamente en el monto resumen de la cabecera. Es imperativo disponer de una herramienta de auditoría modal que permita desglosar el expediente técnico: verificar en qué estación se ubica el nodo celular, corroborar el elemento presupuestal PEP 2 de inversión y revisar el desglose exacto de partidas valorizadas de mano de obra (POs), con sus unidades de medida, costos unitarios de baremo y justificaciones técnicas en caso de partidas canceladas.

Esta microhistoria proporciona el componente modal interactivo que atiende dicha necesidad de forma rápida y sin recargar la página principal, permitiendo a los revisores emitir dictámenes informados y transparentes.

### 2.2 Matriz de Controles de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento Reactivo (Angular 18+) |
|---|---|:---:|---|---|
| `icnVerDetalleSolicitud` | Botón Icono (Lupa) | **Sí** | Abre el modal de auditoría para la solicitud seleccionada en la grilla. Dispara evento `onClick`. | Captura el identificador de solicitud y despliega `mdlDetalleSolicitud`, iniciando la carga de datos. |
| `mdlDetalleSolicitud` | Diálogo Modal | **Sí** | Ventana emergente interactiva de alta resolución (`MatDialog`). | Mantiene el foco accesible, bloquea el fondo y presenta cabecera fija con código de solicitud y código de obra. |
| `lblCodigoSolicitudModal` | Etiqueta / Header | No (Display) | Despliega el código de la solicitud en la cabecera del modal (ej. `2026-03-00012`). | Texto destacado en color índigo. |
| `lblItemplanModal` | Etiqueta / Header | No (Display) | Despliega el código de la obra (Itemplan) vinculada (ej. `26-4220000002`). | Texto secundario tipo badge. |
| `spnCargaDetalle` | Indicador de Progreso | No (Display) | Informa que los datos de obra y partidas se están recuperando del servidor. | Spinner centrado que se oculta al renderizar las pestañas. |
| `tabContenedorDetalle` | Grupo de Pestañas | **Sí** | Permite alternar entre los metadatos de obra y el desglose de partidas. | Control `MatTabGroup` con transiciones animadas y persistencia de estado entre pestañas. |
| `tabDetalleObra` | Pestaña 1 | **Sí** | Muestra los datos estructurales, contractuales y presupuestales de la obra. | Vista de solo lectura con panel informativo organizado en dos columnas. |
| `lblItemplanObra` | Campo Informativo | No (Display) | Código identificador de la obra (Itemplan). | Texto de solo lectura. |
| `lblNombreObra` | Campo Informativo | No (Display) | Denominación técnica oficial del proyecto. | Texto descriptivo completo. |
| `lblSubproyectoObra` | Campo Informativo | No (Display) | Subproyecto de despliegue asignado. | Texto descriptivo. |
| `lblEstacionObra` | Campo Informativo | No (Display) | Estación matriz o emplazamiento físico del nodo. | Código y nombre de estación. |
| `lblWbsPep2` | Campo Informativo | No (Display) | Elemento WBS presupuestal PEP 2 de financiamiento CAPEX. | Código PEP 2 de 24 caracteres. |
| `lblContratistaObra` | Campo Informativo | No (Display) | Razón social de la empresa colaboradora (EECC) adjudicada. | Nombre de la contratista. |
| `lblCostoTotalWebPo` | Campo Informativo | No (Display) | Importe total liquidado de mano de obra en Web PO (`S/`). | Monto formateado con separadores de miles y 2 decimales. |
| `lblCostoSapConciliado` | Campo Informativo | No (Display) | Importe registrado y conciliado en SAP ERP (`S/`). | Monto formateado en moneda nacional. |
| `tabDetallePO` | Pestaña 2 | **Sí** | Despliega la grilla de detalle de Purchase Orders (POs) y partidas de baremo. | Contiene la grilla paginada de partidas. |
| `tblDetallePartidasPO` | Grilla DataTable | **Sí** | Desglose línea por línea de las actividades valorizadas. | Grilla interactiva paginada con buscador rápido de actividades. |
| `lblColCodigoPo` | Columna Grilla | **Sí** | Código unívoco de la orden de pedido (PO). | Código alfanumérico de la PO. |
| `lblColCodigoPartida` | Columna Grilla | **Sí** | Código de la partida de baremo (ej. `MO-00123`). | Código de baremo estandarizado. |
| `lblColDescripcionPartida` | Columna Grilla | **Sí** | Descripción técnica detallada del trabajo liquidado. | Texto explicativo del baremo. |
| `lblColUnidadMedida` | Columna Grilla | **Sí** | Unidad de medida oficial (GLB, METRO, UND, etc.). | Sigla de unidad de medida. |
| `lblColPrecioBaremo` | Columna Grilla | **Sí** | Precio unitario acordado en el contrato marco (`S/`). | Monto unitario. |
| `lblColCantidadInicial` | Columna Grilla | **Sí** | Cantidad presupuestada en el expediente original. | Valor numérico decimal. |
| `lblColCantidadFinal` | Columna Grilla | **Sí** | Cantidad real ejecutada y aprobada en liquidación. | Valor numérico decimal. |
| `lblColSubtotalPartida` | Columna Grilla | **Sí** | Total valorizado de la línea (`Cantidad Final * Precio Baremo`). | Monto calculado en moneda nacional. |
| `bdgEstadoPartida` | Badge de Estado | **Sí** | Indicador visual de la partida (Activa / Modificada / Cancelada). | Badge verde `ACTIVA` o badge rojo `CANCELADA`. |
| `lblColMotivoCancelacion` | Columna Grilla | No | Justificación técnica en caso de partida cancelada. | Texto explicativo; muestra guión si la partida no fue cancelada. |
| `btnCerrarModalDetalle` | Botón Acción | **Sí** | Cierra la ventana modal y retorna a la bandeja. Dispara evento `onClick`. | Cierra el diálogo sin aplicar cambios. |

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas de Negocio
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de orden de compra debe vincular unívocamente un único Itemplan base, garantizando la consistencia de las partidas desplegadas en la auditoría técnica.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional y de Consulta):** Toda apertura y consulta de auditoría de detalle de partidas queda sujeta a traza de lectura en logs estructurados con la identidad del operador y fecha y hora de acceso.

### 3.2 Catálogo Oficial de Mensajería del Sistema
* **Integridad de Datos:**
  * `MSG-MAS-ADM-007`: `"Error interno: la solicitud no cuenta con Itemplan asociado."`
* **Excepción de Identificador:**
  * `MSG-MAS-ADM-009`: `"Hoja de Gestión o Solicitud no válida."`

---

## 4. Flujo Operativo del Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Inspección"]
        start_node(["🟢 Inicio: Clic en icnVerDetalleSolicitud"]) --> validate_id{"¿Código de Solicitud Válido?"}
        validate_id -- "No" --> err_invalid["⚠️ Notificación: MSG-MAS-ADM-009"]
        validate_id -- "Sí" --> open_dialog["🪟 Abrir Componente mdlDetalleSolicitud"]
        open_dialog --> show_spn["⏳ Activar spnCargaDetalle"]
    end

    subgraph S2 ["2. Recuperación Asíncrona de Datos"]
        show_spn --> fetch_meta["⚙️ Cargar Metadatos de Obra, Estación y WBS PEP 2"]
        show_spn --> fetch_pos["⚙️ Cargar Desglose de Partidas de POs de Mano de Obra"]
        fetch_meta --> render_tabs["📋 Poblar Contenedor tabContenedorDetalle"]
        fetch_pos --> render_tabs
    end

    subgraph S3 ["3. Auditoría por Pestañas"]
        render_tabs --> view_obra["📁 tabDetalleObra: Itemplan, PEP 2, Estación, Contratista, Montos"]
        render_tabs --> view_po["📁 tabDetallePO: Código PO, Partidas, Cantidades, Precios, Subtotales"]
        view_obra --> user_action{"¿Acción del Operador?"}
        view_po --> user_action
        user_action -- "Revisar Partidas Canceladas" --> audit_cancel["🔍 Inspeccionar motivos de cancelación de partidas"]
        user_action -- "Cerrar Modal" --> close_modal["Cerrar mdlDetalleSolicitud"]
        audit_cancel --> close_modal
        close_modal --> end_node(["🔴 Fin: Auditoría Concluida"])
    end
```

---

## 5. Casos de Uso y Escenarios Detallados

### 5.1 Caso de Uso Principal (Happy Path)
1. El analista de GETEC o Administrador de OC visualiza una solicitud en la grilla principal de [HU-MAS-021](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021-funcional.md).
2. Hace clic en el icono de lupa `icnVerDetalleSolicitud` correspondiente a la fila.
3. Se abre el diálogo modal `mdlDetalleSolicitud` mostrando en cabecera el código de la solicitud y el código de Itemplan.
4. En la pestaña `tabDetalleObra`, el operador verifica el nombre del proyecto, la estación base, el contratista adjudicado y la bolsa presupuestal WBS PEP 2.
5. Cambia a la pestaña `tabDetallePO` para revisar el listado de partidas valorizadas. Constata que las cantidades ejecutadas y los precios unitarios concuerdan con el contrato marco.
6. Pulsa `btnCerrarModalDetalle` para cerrar el modal y proceder con la validación de edición ([HU-MAS-023](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-023/HU-MAS-023-input.md)) o certificación ([HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md)).

### 5.2 Casos de Excepción y Flujos Alternos
* **Partidas Canceladas:** Si durante la liquidación de campo se anularon partidas que figuraban en la cotización inicial, la grilla las resalta con badge rojo `CANCELADA` y detalla en la columna de motivo la justificación técnica de la exclusión (por ejemplo, *"Actividad no ejecutada por replanteo de diseño"*).
* **Solicitud no Reconocida:** Si el identificador de solicitud enviado es inválido o no existe en el sistema, el backend emite error 404 y se muestra la notificación `MSG-MAS-ADM-009`.

---

## 6. Matriz de Trazabilidad e Integraciones Funcionales

| Elemento Origen | Elemento Destino | Tipo de Enlace | Propósito Operativo |
|---|---|:---:|---|
| Modal Legacy `#modalCertificarHG` | Componente Angular `DetalleSolicitudModalComponent` | Migración To-Be | Modernización a componente modal reactivo Angular 18+. |
| Endpoint Legacy `/getPtrByHGestionOC` | `GET /api/v1/.../solicitudes/{codigoSolicitud}/detalle` | Backend Target | Desacoplamiento a endpoint REST en `ms-obras-mas-despliegue`. |
| `HU-MAS-021` (Bandeja OC CAPEX) | `HU-MAS-022` | Pre-requisito | La bandeja principal aloja el disparador de inspección `icnVerDetalleSolicitud`. |
| `HU-MAS-022` | `HU-MAS-023` (Validación Edición) | Sucesor Funcional | Auditoría previa a la conciliación de Costo SAP de solicitudes de edición. |
| `HU-MAS-022` | `HU-MAS-024` (Certificación Operativa) | Sucesor Funcional | Auditoría previa a la imputación del código de certificación contable. |

---

## 7. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-MAS-022 @smoke @happy_path
Scenario: Apertura conforme y visualización de metadatos de obra en primera pestaña
  Given el usuario con rol "ROLE_GESTOR_DESPLIEGUE" y scope "mas_despliegue:orden_compra_capex:read" está autenticado en HubLean
  And visualiza la grilla de solicitudes en la bandeja de OC CAPEX
  When hace clic en el icono de lupa "icnVerDetalleSolicitud" de una solicitud válida ("2026-03-00012")
  Then el sistema abre el modal "mdlDetalleSolicitud" y activa el spinner "spnCargaDetalle"
  And recupera asíncronamente los datos desde el backend
  And despliega en la pestaña "tabDetalleObra" el código de Itemplan, nombre de obra, subproyecto, estación, contratista y WBS PEP 2

@HU-MAS-022 @query @detail_po
Scenario: Inspección de partidas y desglose de POs en segunda pestaña
  Given el operador tiene abierto el modal "mdlDetalleSolicitud"
  When selecciona la pestaña "tabDetallePO"
  Then el sistema renderiza la grilla "tblDetallePartidasPO"
  And lista cada partida de mano de obra con su código de baremo, descripción técnica, unidad de medida, precio unitario, cantidad cotizada y cantidad final liquidada
  And muestra el subtotal calculado en moneda nacional (S/)

@HU-MAS-022 @query @cancelled_items
Scenario: Auditoría de partidas canceladas con visualización de motivo técnico
  Given una de las POs asociadas a la solicitud registra partidas canceladas durante la liquidación técnica
  When el analista inspecciona la grilla en "tabDetallePO"
  Then dichas partidas se resaltan con badge "CANCELADA" en color rojo
  And muestran en la columna de motivo la justificación técnica de su exclusión

@HU-MAS-022 @negative @validation
Scenario: Rechazo de petición por código de solicitud inexistente en el sistema
  Given el usuario intenta abrir el detalle de una solicitud que no existe en el sistema
  When el sistema ejecuta la consulta
  Then emite la notificación "Hoja de Gestión o Solicitud no válida." (MSG-MAS-ADM-009)

@HU-MAS-022 @alternative @close
Scenario: Cierre del modal de detalle sin impacto transaccional
  Given el analista ha culminado la auditoría visual de los datos de obra y partidas
  When pulsa el botón "btnCerrarModalDetalle" o presiona la tecla Escape
  Then el modal se cierra fluidamente
  And el foco regresa a la bandeja principal sin ejecutar mutaciones en el sistema
```

---

## 8. Matriz de Permisos y Autorizaciones (RBAC / ABAC)

| Rol del Usuario | Acceso a Modal de Detalle | Inspección de Obra | Inspección de Partidas PO | Scope OAuth2 Requerido |
|---|:---:|:---:|:---:|---|
| **Gestor de Despliegue (`ROLE_GESTOR_DESPLIEGUE`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra_capex:read` |
| **Administrador de OC (`ROLE_ADMIN_OC`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra_capex:read` |
| **Analista GETEC (`ROLE_GETEC`)** | **Sí** | **Sí** | **Sí** | `mas_despliegue:orden_compra_capex:read` |
| **Contratista / Supervisor (`ROLE_CONTRATISTA`)** | No | No | No | Ninguno |

---

## 9. Supuestos y Dependencias Funcionales

1. **Disponibilidad de Datos en SIOM / Web PO:** Se asume que las obras consultadas cuentan con sus Purchase Orders (POs) liquidadas y valorizadas en el módulo SIOM de mano de obra.
2. **Componente de Solo Lectura:** Este modal es estrictamente de inspección y auditoría; no incluye formularios de mutación ni re-liquidación de partidas.

---

## 10. Glosario Funcional y Referencias

* **Modal de Detalle:** Ventana flotante de supervisión que expone el expediente técnico y económico de una solicitud de OC.
* **PO (Purchase Order de Mano de Obra):** Orden de pedido asociada a una empresa colaboradora para la ejecución de partidas de obra física.
* **Baremo:** Catálogo contractual de actividades valorizadas con precios unitarios aprobados.
* **Partida Cancelada:** Actividad técnica cotizada inicialmente pero excluida durante la liquidación final por replanteo de campo.
* **WBS PEP 2:** Elemento de asignación presupuestal de inversión en SAP ERP.

