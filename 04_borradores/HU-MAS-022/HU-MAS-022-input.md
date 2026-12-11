---
id: "HU-MAS-022"
title: "Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-021"
successor_stories:
  - "HU-MAS-023"
  - "HU-MAS-024"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-GLO-001"
legacy_reference:
  route: "createOC"
  permission_db_id: 256
  endpoint: "/getPtrByHGestionOC"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-022`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-CAPEX` (Capacidad 2)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-022` (✅ Entregado)
* **Título de la Historia:** Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Modal de Detalle de Gestión de Solicitud de OC (`C_creacion_oc::getPtrsByHojaGestion` / `/getPtrByHGestionOC`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Auditoría Técnica de Solicitudes CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Despliegue, Administrador de OC o Analista de Gestión Económica (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar el icono de inspección (lupa) sobre cualquier solicitud en la bandeja de OC CAPEX para abrir una ventana modal interactiva de dos pestañas (`DETALLE OBRA` y `DETALLE PO`), inspeccionar los datos estructurales de la obra (WBS PEP 2, estación matriz, contratista, montos presupuestales) y examinar el desglose pormenorizado de las POs asociadas, visualizando partidas de baremo, descripciones técnicas, cantidades cotizadas vs ejecutadas, costos unitarios y motivos de cancelación si existieran. (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar la consistencia técnica, contractual y económica de los trabajos liquidados antes de autorizar la edición de montos o la certificación contable de la orden de compra, garantizando que ninguna partida no autorizada sea imputada contra el presupuesto de capital de la obra (`RN-MAS-003`, `RN-GLO-001`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GESTOR_DESPLIEGUE` (Gestor de Despliegue Móvil)
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra y Certificación)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_capex:read`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):**
  - El icono `icnVerDetalleSolicitud` en la grilla dispara la apertura del componente dialog `mdlDetalleSolicitud` (`MatDialog`), cargando asíncronamente las pestañas mediante llamadas reactivas con `spnCargaDetalle`.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/capex/solicitud/{codigoSolicitud}/detalle` protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read')")`.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Inspección"]
        start_node(["🟢 Inicio: Clic en icnVerDetalleSolicitud"]) --> validate_id{"❓ ¿Código de Solicitud Válido?"}
        validate_id -- "No" --> err_invalid["⚠️ MSG-MAS-ADM-009: Solicitud No Válida"]
        validate_id -- "Sí" --> open_dialog["🪟 Abrir Componente mdlDetalleSolicitud"]
        open_dialog --> show_spn["⏳ Activar spnCargaDetalle"]
    end

    subgraph S2 ["2. Recuperación Asíncrona de Datos"]
        show_spn --> fetch_meta["⚙️ Obtener Metadatos de Obra y WBS PEP 2"]
        show_spn --> fetch_pos["⚙️ Obtener Desglose de Partidas de POs (Mano de Obra)"]
        fetch_meta --> render_tabs["📋 Poblar Contenedor tabContenedorDetalle"]
        fetch_pos --> render_tabs
    end

    subgraph S3 ["3. Auditoría por Pestañas"]
        render_tabs --> view_obra["📁 Pestaña tabDetalleObra: Itemplan, PEP 2, Estación, Contratista, Montos"]
        render_tabs --> view_po["📁 Pestaña tabDetallePO: Código PO, Partidas, Cantidades, Precios Unitarios, Subtotales"]
        view_obra --> user_action{"❓ Acción del Operador"}
        view_po --> user_action
        user_action -- "Revisar Partidas Canceladas" --> audit_cancel["🔍 Inspeccionar motivos de cancelación de partidas"]
        user_action -- "Cerrar Diálogo" --> close_modal["Cerrar mdlDetalleSolicitud"]
        audit_cancel --> close_modal
        close_modal --> end_node(["🔴 Fin: Inspección Concluida"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles e Indicadores del Modal de Detalle
* **`icnVerDetalleSolicitud`:**
  - **Tipo / Control:** Botón con icono de lupa en cada fila de `tblSolicitudesOcCapex` (`icn-search` / `mat-icon`).
  - **Disparador:** Clic de usuario; captura el `codigo_solicitud` y abre `mdlDetalleSolicitud`.
* **`mdlDetalleSolicitud`:**
  - **Tipo / Control:** Diálogo modal emergente de alta resolución (`MatDialog` de tamaño `lg`/`xl`).
  - **Función:** Contiene la cabecera informativa de la solicitud y las pestañas de detalle técnico.
  - **Encabezado:** Muestra `lblCodigoSolicitudModal` (código de solicitud) y `lblItemplanModal` (Itemplan de la obra).
* **`spnCargaDetalle`:**
  - **Tipo / Control:** Rueda de progreso / Spinner dentro del modal (`MatProgressSpinner`).
  - **Función:** Se muestra mientras se consumen los endpoints de detalle de obra y desglose de POs.
* **`tabContenedorDetalle`:**
  - **Tipo / Control:** Contenedor de navegación por pestañas (`MatTabGroup`).
  - **Pestaña 1 (`tabDetalleObra`):** *"Detalle de Obra / Siom"*.
  - **Pestaña 2 (`tabDetallePO`):** *"Detalle de Purchase Orders (POs)"*.

### 3.2 Componentes de la Pestaña Detalle de Obra (`tabDetalleObra`)
* **`tblDetalleObra`:**
  - **Tipo / Control:** Panel estructurado en grilla de solo lectura (`DescriptionList` / Data Table de atributos clave).
  - **Campos Desplegados:**
    - `lblItemplanObra`: Código de la obra.
    - `lblNombreObra`: Nombre descriptivo del Itemplan.
    - `lblSubproyectoObra`: Subproyecto técnico asignado.
    - `lblEstacionObra`: Estación matriz o nodo celular.
    - `lblWbsPep2`: Código de WBS presupuestal PEP 2.
    - `lblContratistaObra`: Razón social de la EECC.
    - `lblCostoTotalWebPo`: Monto total liquidado en Web PO.
    - `lblCostoSapConciliado`: Monto reportado por SAP ERP.
    - `lblEstadoSolicitud`: Badge descriptivo del estado actual.

### 3.3 Componentes de la Pestaña Detalle de PO (`tabDetallePO`)
* **`tblDetallePartidasPO`:**
  - **Tipo / Control:** Grilla de datos paginada (`MatTable`).
  - **Función Operativa:** Permite auditar línea por línea la composición económica de la solicitud.
  - **Columnas de la Grilla:**
    - `lblColCodigoPo`: Código de la Orden de Pedido (PO de mano de obra).
    - `lblColCodigoPartida`: Código del baremo (ej. `MO-00123`).
    - `lblColDescripcionPartida`: Descripción técnica de la actividad valorizada.
    - `lblColUnidadMedida`: Unidad de medida oficial (GLB, METRO, UND, etc.).
    - `lblColPrecioBaremo`: Costo unitario contratado (`S/`).
    - `lblColCantidadInicial`: Cantidad de unidades cotizadas inicialmente.
    - `lblColCantidadFinal`: Cantidad final ejecutada y liquidada.
    - `lblColSubtotalPartida`: Total de la partida (`Cantidad Final * Precio Baremo`).
    - `lblColEstadoPartida`: Badge indicando si la partida se encuentra activa, modificada o cancelada.
    - `lblColMotivoCancelacion`: Texto explicativo si la partida fue cancelada en la liquidación.
* **`btnCerrarModalDetalle`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-secondary`).
  - **Función:** Cierra el modal sin realizar modificaciones y retorna el foco a la bandeja.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-ADM-009` | Código de solicitud o identificador inexistente o inválido | `tstNotificacion` | Error | "Hoja de Gestión o Solicitud no válida." |
| `MSG-MAS-ADM-007` | Solicitud huérfana sin datos de Itemplan en BD | `tstNotificacion` | Error Integridad | "Error interno: la solicitud no cuenta con Itemplan asociado." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud debe vincular unívocamente un único Itemplan base, garantizando la consistencia de las partidas desplegadas en la auditoría.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda apertura y consulta de auditoría de detalle de partidas queda sujeta a traza de lectura en logs de seguridad.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Apertura Conforme y Consulta de Detalle de Obra (Happy Path)
* **Dado que** el Gestor de Despliegue visualiza una solicitud en la bandeja de OC CAPEX,
* **Cuando** hace clic en el icono de lupa `icnVerDetalleSolicitud`,
* **Entonces** el sistema abre el modal `mdlDetalleSolicitud`, activa `spnCargaDetalle` y recupera los datos de la obra,
* **Y** despliega en `tabDetalleObra` el Itemplan, nombre de obra, estación, EECC y WBS PEP 2 de forma clara.

### Escenario 2: Inspección de Partidas y Desglose de POs en Segunda Pestaña
* **Dado que** el operador tiene abierto el modal `mdlDetalleSolicitud`,
* **Cuando** selecciona la pestaña `tabDetallePO`,
* **Entonces** el sistema renderiza la grilla `tblDetallePartidasPO` listando cada partida de baremo con su código, descripción, cantidad final y subtotal en moneda nacional.

### Escenario 3: Visualización de Motivo de Cancelación en Partidas Canceladas
* **Dado que** una PO asociada a la solicitud cuenta con partidas canceladas durante la fase de liquidación de obra,
* **Cuando** el analista revisa las filas de `tblDetallePartidasPO`,
* **Entonces** dichas partidas exhiben el badge `CANCELADA` en rojo y despliegan en la columna de motivo la justificación técnica de su exclusión.

### Escenario 4: Bloqueo por Identificador de Solicitud Inválido
* **Dado que** la solicitud referenciada presenta una inconsistencia de clave primaria en base de datos,
* **Cuando** el cliente solicita el detalle al backend,
* **Entonces** el sistema devuelve error HTTP 400 y despliega la notificación `"Hoja de Gestión o Solicitud no válida."` (`MSG-MAS-ADM-009`).

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de inspección y auditoría).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `tab...`, `tbl...`, `lbl...`, `btn...`, `spn...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_capex:read`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-ADM-007`, `MSG-MAS-ADM-009`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-CAPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
