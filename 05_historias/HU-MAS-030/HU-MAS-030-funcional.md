---
id: HU-MAS-030
title: "Especificación Funcional: Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-030 -- Especificación Funcional: Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores Operativos (TDP / GETEC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 2: Auditoría e Inspección Modal)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/getPtrByHGestionOCItemPlan`  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa la capacidad de auditoría e inspección técnica y financiera en ventana modal para cualquier solicitud de Orden de Compra operada bajo gasto corriente (**OPEX**) en el dominio de Más Despliegue. Provee a los gestores de proyecto, administradores contractuales y auditores de finanzas una consola modal de dos pestañas (`DETALLE OBRA` y `DETALLE PO`) para examinar en detalle la información maestra de la obra, verificar la consistencia de las cuatro dimensiones contables obligatorias (`Línea OPEX`, `CECO - Centro de Costos`, `Cuenta Contable` y `Área Funcional`) requeridas por Telefónica (`RN-MAS-024`), e inspeccionar el desglose pormenorizado de las partidas de mano de obra de transporte y mantenimiento valorizadas en campo.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic sobre el icono de inspección (lupa) en cualquier fila de la bandeja de OC OPEX para abrir una ventana modal interactiva con dos pestañas de consulta pormenorizada.
* **Para:** Auditar exhaustivamente la justificación técnica de las actividades de campo, contrastar las cantidades cotizadas contra las ejecutadas y verificar la imputación contable antes de autorizar adendas por edición (`HU-MAS-032`) o tramitar la certificación contable definitiva (`HU-MAS-033`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones en la Modal |
|---|---|---|
| **Gestor de Despliegue** | `ROLE_GESTOR_DESPLIEGUE` | Inspección de la conformidad física y técnica de las partidas ejecutadas por la contrata. |
| **Administrador de OC** | `ROLE_ADMIN_OC` | Auditoría de las condiciones contractuales, contrato padre y montos de mano de obra antes de validar adendas. |
| **Analista GETEC** | `ROLE_GETEC` | Verificación financiera de la combinatoria contable asignada y control de partidas valorizadas. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe contar con una sesión activa con permisos de lectura sobre la bandeja de Órdenes de Compra OPEX.
2. La solicitud seleccionada debe existir en el sistema y encontrarse vinculada a una obra Itemplan válida.
3. Deben existir órdenes de trabajo de mano de obra (POs de transporte) registradas y valorizadas para la obra.

### 3.2 Disparadores
* El usuario hace clic sobre el icono de lupa `icnVerDetalleSolicitud` en la columna de acciones de cualquier fila de la grilla principal de solicitudes OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Inspección"]
        start_node(["🟢 Inicio: Clic en icnVerDetalleSolicitud"]) --> validate_id{"¿Código de Solicitud Válido?"}
        validate_id -- "No" --> err_invalid["⚠️ Notificar: 'Hoja de Gestión o Solicitud no válida'"]
        validate_id -- "Sí" --> open_dialog["🪟 Abrir Componente mdlDetalleSolicitudOpex"]
        open_dialog --> show_spn["⏳ Activar Indicador de Carga spnCargaDetalle"]
    end

    subgraph S2 ["2. Recuperación Asíncrona de Datos"]
        show_spn --> fetch_meta["⚙️ Obtener Metadatos de Obra y Combinatoria Contable"]
        show_spn --> fetch_pos["⚙️ Obtener Desglose de Partidas de PO de Mano de Obra"]
        fetch_meta --> render_tabs["📋 Cargar Pestañas en tabContenedorDetalleOpex"]
        fetch_pos --> render_tabs
    end

    subgraph S3 ["3. Auditoría por Pestañas"]
        render_tabs --> view_obra["📁 Pestaña 'Detalle Obra': Localización, EECC, CECO, Cuenta, Línea OPEX"]
        render_tabs --> view_po["📁 Pestaña 'Detalle PO': Código PO, Partidas, Precios, Cantidades y Subtotales"]
        view_obra --> user_action{"¿Acción del Operador?"}
        view_po --> user_action
        user_action -- "Cerrar Diálogo" --> close_modal["Cerrar mdlDetalleSolicitudOpex"]
        close_modal --> end_node(["🔴 Fin: Inspección Modal Concluida"])
    end
```

---

## 5. Descripción Detallada del Flujo Funcional

### 5.1 Flujo Principal: Inspección Modal de Detalle (Happy Path)
1. **Disparo de la Acción:** En la grilla principal de solicitudes OPEX, el operador ubica la solicitud de interés y presiona el icono de lupa `icnVerDetalleSolicitud`.
2. **Apertura de la Ventana Modal:** El sistema despliega el diálogo modal `mdlDetalleSolicitudOpex`, mostrando en el encabezado el código unívoco de la solicitud (`lblCodigoSolicitudModal`) y el código del Itemplan (`lblItemplanModal`). Simultáneamente se presenta el spinner de progreso `spnCargaDetalle`.
3. **Pestaña 1 - Detalle de Obra y Combinatoria Contable (`tabDetalleObraOpex`):**
   - Presenta de forma estructurada los datos maestros de la obra: denominación de la obra, zonal geográfica, subproyecto técnico, empresa colaboradora (EECC) y contrato padre adjudicado.
   - Exhibe la imputación financiera de cuatro dimensiones: `Línea OPEX`, `CECO (Centro de Costos)`, `Cuenta Contable` y `Área Funcional` (`RN-MAS-024`), junto con el importe total acumulado en Nuevos Soles (`S/`).
4. **Pestaña 2 - Detalle de Partidas PO de Mano de Obra (`tabDetallePOOpex`):**
   - El operador selecciona la segunda pestaña y la grilla `tblDetallePartidasPOOpex` muestra el desglose de todas las actividades normadas ejecutadas.
   - Cada fila detalla: código de la Purchase Order (PO de transporte), código de baremo oficial (ej. `MO-TR-0044`), descripción técnica de la partida, baremo asignado, precio unitario contratado, cantidad inicial cotizada, cantidad final ejecutada y subtotal valorizado de la línea (`Cantidad Final * Precio`).
5. **Cierre de la Inspección:** El operador examina la información y pulsa el botón `Cerrar` (`btnCerrarModalDetalle`), retornando a la bandeja principal sin alterar el estado de la obra ni de la solicitud.

### 5.2 Flujos Alternativos y Excepcionales
* **FA-1: Identificador de Solicitud Inexistente o Inválido:** Si la solicitud referenciada fue eliminada o su identificador presenta inconsistencias, el sistema interrumpe la carga, cierra el modal y despliega la notificación de error `MSG-MAS-OPE-002` (*"Hoja de Gestión o Solicitud no válida."*).
* **FA-2: Solicitud sin Obra Itemplan Vinculada:** Si la solicitud no cuenta con una obra base asociada, se presenta la alerta `MSG-MAS-ADM-007` (*"Error interno: la solicitud no cuenta con Itemplan asociado."*).

---

## 6. Catálogo de Componentes de Interfaz y Comportamiento UI

### 6.1 Encabezado y Estructura del Modal (`mdlDetalleSolicitudOpex`)
* **`mdlDetalleSolicitudOpex`:** Ventana modal flotante de gran formato con backdrop desenfocado y scroll independiente.
* **`lblCodigoSolicitudModal`:** Etiqueta en el título del diálogo mostrando el formato `Solicitud: YYYY-MM-XXXXX`.
* **`lblItemplanModal`:** Badge informativo complementario con el código de obra `Itemplan: 26-XXXXXXXXXX`.
* **`spnCargaDetalle`:** Rueda de carga animada activa mientras se sincronizan los datos desde el servidor.
* **`tabContenedorDetalleOpex`:** Contenedor de pestañas con navegación fluida entre *"Detalle de Obra y Presupuesto"* y *"Detalle de Partidas PO"*.

### 6.2 Componentes de la Pestaña Detalle de Obra (`tabDetalleObraOpex`)
* **`lblItemplanObra`:** Código fiscal del Itemplan.
* **`lblNombreObra`:** Nombre descriptivo de la obra en campo.
* **`lblSubproyectoObra`:** Subproyecto de despliegue móvil asociado.
* **`lblZonalObra`:** Región o zonal geográfica de ejecución.
* **`lblContratistaObra`:** Razón social de la contrata adjudicada.
* **`lblContratoPadre`:** Número de contrato marco regulatorio.
* **`lblLineaOpexObra`:** Denominación de la Línea OPEX presupuestal asignada.
* **`lblCecoObra`:** Código del Centro de Costos financiero.
* **`lblCuentaObra`:** Código de Cuenta Contable imputada.
* **`lblAreaFuncionalObra`:** Código de Área Funcional contable de destino de gasto.
* **`lblImporteTotal`:** Monto total acumulado de mano de obra en formato moneda (`S/ 0,000.00`).

### 6.3 Componentes de la Pestaña Detalle de PO (`tabDetallePOOpex`)
* **`tblDetallePartidasPOOpex`:** Grilla de datos paginada y ordenable con columnas:
  * `lblColCodigoPo`: Código unívoco de la Purchase Order.
  * `lblColCodigoPartida`: Código del baremo normado.
  * `lblColDescripcionPartida`: Glosa descriptiva de la actividad de campo.
  * `lblColBaremo`: Factor multiplicador o baremo técnico.
  * `lblColPrecio`: Precio unitario contratado en Nuevos Soles.
  * `lblColCantidadInicial`: Cantidad cotizada en el plan inicial.
  * `lblColCantidadFinal`: Cantidad real ejecutada en liquidación.
  * `lblColTotalPartida`: Valorización final calculada para la partida.
* **`btnCerrarModalDetalle`:** Botón de acción para desestimar y cerrar el modal.

---

## 7. Reglas de Negocio Aplicables (Glosario SSOT)

* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de orden de compra cuenta con una numeración correlativa única anual y vincula obligatoriamente a un único Itemplan base.
* **`RN-MAS-024` (Consistencia Contable OPEX):** Los datos maestros deben reflejar la combinatoria contable activa y congruente (Línea OPEX, CECO, Cuenta y Área Funcional), permitiendo al auditor comprobar la imputación presupuestaria antes de autorizar adendas o certificaciones.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Toda consulta y apertura del modal de detalle genera un evento inmutable de auditoría registrando el operador, fecha, hora y dirección IP de origen.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La información mostrada se obtiene de réplicas sincronizadas en tiempo real para evitar bloqueos en operaciones de campo en curso.

---

## 8. Matriz de Mensajes y Notificaciones

| Código Oficial | Nivel / Tipo | Canal / Componente | Mensaje Literal de Negocio | Causa Disparadora |
|---|---|---|---|---|
| `MSG-MAS-OPE-002` | Error | Notificación Toast | *"Hoja de Gestión o Solicitud no válida."* | La solicitud especificada no existe o su identificador es inválido. |
| `MSG-MAS-ADM-007` | Error de Integridad | Notificación Toast | *"Error interno: la solicitud no cuenta con Itemplan asociado."* | Inconsistencia de clave foránea huérfana en el registro de solicitud. |

---

## 9. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Apertura Conforme y Auditoría de Obra y Combinatoria OPEX (Happy Path)
* **Dado que** el Gestor de Despliegue visualiza una solicitud OPEX en la bandeja,
* **Cuando** hace clic sobre el icono de lupa `icnVerDetalleSolicitud`,
* **Entonces** el sistema abre el modal `mdlDetalleSolicitudOpex`, activa `spnCargaDetalle` y recupera los datos de la obra,
* **Y** despliega en `tabDetalleObraOpex` el Itemplan, zonal, subproyecto, EECC y la combinatoria contable (Línea OPEX, CECO, Cuenta y Área Funcional) según la regla `RN-MAS-024`.

### Escenario 2: Inspección de Partidas de Transporte en Segunda Pestaña
* **Dado que** el operador tiene abierto el modal `mdlDetalleSolicitudOpex`,
* **Cuando** selecciona la pestaña `tabDetallePOOpex`,
* **Entonces** el sistema renderiza la grilla `tblDetallePartidasPOOpex` listando cada partida de baremo con su código, descripción, precio unitario pactado, cantidad final ejecutada y subtotal valorizado.

### Escenario 3: Bloqueo por Identificador de Solicitud Inválido
* **Dado que** la solicitud referenciada contiene un identificador no válido o inexistente,
* **Cuando** el usuario solicita abrir el modal de detalle,
* **Entonces** el sistema interrumpe la carga y despliega la notificación de error `MSG-MAS-OPE-002` (*"Hoja de Gestión o Solicitud no válida."*).

---

## 10. Dependencias e Impacto Cross-Domain

* **Pre-requisitos Funcionales:**
  * `HU-MAS-029`: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX.
* **Historias Sucesoras Habilitadas:**
  * `HU-MAS-032`: Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera.
  * `HU-MAS-033`: Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable.

