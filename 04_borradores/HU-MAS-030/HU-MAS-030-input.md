---
id: "HU-MAS-030"
title: "Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories:
  - "HU-MAS-032"
  - "HU-MAS-033"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-024"
  - "RN-GLO-001"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/getPtrByHGestionOCItemPlan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-030`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-OPEX` (Capacidad 2)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-030` (✅ Entregado)
* **Título de la Historia:** Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Modal de Detalle de Gestión de Solicitud de OC OPEX (`C_itemplan_creacion_oc::getPtrsByHojaGestion` / `/getPtrByHGestionOCItemPlan`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Auditoría Técnica de Solicitudes OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Despliegue, Administrador de OC o Analista de Gestión Económica (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar el icono de inspección (lupa) en cualquier fila de la bandeja de OC OPEX para abrir una ventana modal interactiva de dos pestañas (`DETALLE OBRA` y `DETALLE PO`), examinar los datos de cabecera de la obra (Zonal, Subproyecto, Contrato marco y combinatoria contable CECO/Cuenta/Línea OPEX) e inspeccionar el desglose pormenorizado de partidas valorizadas de mano de obra de transporte/mantenimiento, auditando códigos de baremo, descripciones normadas, precios unitarios pactados, cantidades iniciales vs finales ejecutadas y subtotales valorizados. (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar la conformidad técnica y económica de las actividades de campo antes de validar adendas de edición o formalizar la certificación contable de la orden de compra OPEX, verificando que los trabajos correspondan a gasto corriente debidamente soportado (`RN-MAS-003`, `RN-MAS-024`, `RN-GLO-001`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GESTOR_DESPLIEGUE` (Gestor de Despliegue Móvil)
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra y Certificación)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_opex:read`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):**
  - El icono `icnVerDetalleSolicitud` en la grilla abre el componente dialog `mdlDetalleSolicitudOpex` (`MatDialog`), cargando asíncronamente las pestañas mediante llamadas reactivas y mostrando `spnCargaDetalle`.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/detalle` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:read')")`.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Inspección"]
        start_node(["🟢 Inicio: Clic en icnVerDetalleSolicitud"]) --> validate_id{"❓ ¿Código de Solicitud Válido?"}
        validate_id -- "No" --> err_invalid["⚠️ MSG-MAS-OPE-002: Hoja de Gestión no válida"]
        validate_id -- "Sí" --> open_dialog["🪟 Abrir Componente mdlDetalleSolicitudOpex"]
        open_dialog --> show_spn["⏳ Activar spnCargaDetalle"]
    end

    subgraph S2 ["2. Recuperación Asíncrona de Datos"]
        show_spn --> fetch_meta["⚙️ Obtener Metadatos de Obra y Combinatoria Contable OPEX"]
        show_spn --> fetch_pos["⚙️ Obtener Desglose de Partidas de POs (Mano de Obra Transporte)"]
        fetch_meta --> render_tabs["📋 Poblar Contenedor tabContenedorDetalleOpex"]
        fetch_pos --> render_tabs
    end

    subgraph S3 ["3. Auditoría por Pestañas"]
        render_tabs --> view_obra["📁 Pestaña tabDetalleObraOpex: Zonal, Subproyecto, EECC, CECO, Cuenta, Línea OPEX"]
        render_tabs --> view_po["📁 Pestaña tabDetallePOOpex: Código PO, Partidas, Precios, Cantidades y Subtotales"]
        view_obra --> user_action{"❓ Acción del Operador"}
        view_po --> user_action
        user_action -- "Cerrar Diálogo" --> close_modal["Cerrar mdlDetalleSolicitudOpex"]
        close_modal --> end_node(["🔴 Fin: Inspección OPEX Concluida"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles e Indicadores del Modal de Detalle
* **`icnVerDetalleSolicitud`:**
  - **Tipo / Control:** Botón con icono de lupa en cada fila de `tblSolicitudesOcOpex` (`mat-icon: search`).
  - **Disparador:** Clic de usuario; captura el `codigo_solicitud` y abre `mdlDetalleSolicitudOpex`.
* **`mdlDetalleSolicitudOpex`:**
  - **Tipo / Control:** Diálogo modal interactivo de gran formato (`MatDialog` size `lg`/`xl`).
  - **Encabezado:** Muestra `lblCodigoSolicitudModal` y `lblItemplanModal`.
* **`spnCargaDetalle`:**
  - **Tipo / Control:** Spinner de progreso dentro del modal (`MatProgressSpinner`).
* **`tabContenedorDetalleOpex`:**
  - **Tipo / Control:** Contenedor de navegación por pestañas (`MatTabGroup`).
  - **Pestaña 1 (`tabDetalleObraOpex`):** *"Detalle de Obra y Presupuesto OPEX"*.
  - **Pestaña 2 (`tabDetallePOOpex`):** *"Detalle de Partidas PO (Mano de Obra)"*.

### 3.2 Componentes de la Pestaña Detalle de Obra (`tabDetalleObraOpex`)
* **`tblDetalleObraOpex`:**
  - **Tipo / Control:** Panel estructurado en grilla de solo lectura.
  - **Campos Desplegados:**
    - `lblItemplanObra`: Código del Itemplan.
    - `lblNombreObra`: Denominación descriptiva de la obra.
    - `lblSubproyectoObra`: Subproyecto técnico.
    - `lblZonalObra`: Zonal geográfica de la obra.
    - `lblContratistaObra`: Razón social de la EECC.
    - `lblContratoPadre`: Contrato contractual marco.
    - `lblLineaOpexObra`: Denominación de la Línea OPEX presupuestal.
    - `lblCecoObra`: Centro de Costos contable asignado.
    - `lblCuentaObra`: Cuenta contable de imputación.
    - `lblAreaFuncionalObra`: Área Funcional contable.
    - `lblImporteTotal`: Importe acumulado de mano de obra.

### 3.3 Componentes de la Pestaña Detalle de PO (`tabDetallePOOpex`)
* **`tblDetallePartidasPOOpex`:**
  - **Tipo / Control:** Grilla de datos paginada (`MatTable`).
  - **Columnas de la Grilla:**
    - `lblColCodigoPo`: Código de la Purchase Order (PO de transporte).
    - `lblColCodigoPartida`: Código del baremo (ej. `MO-TR-0044`).
    - `lblColDescripcionPartida`: Descripción técnica de la actividad normada.
    - `lblColBaremo`: Baremo asignado.
    - `lblColPrecio`: Costo unitario contratado (`S/`).
    - `lblColCantidadInicial`: Cantidad de unidades cotizadas.
    - `lblColCantidadFinal`: Cantidad final ejecutada.
    - `lblColTotalPartida`: Subtotal de la partida (`Cantidad Final * Precio`).
* **`btnCerrarModalDetalle`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-secondary`).
  - **Función:** Cierra el diálogo sin modificaciones.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPE-002` | Código de solicitud o identificador de hoja no válido | `tstNotificacion` | Error | "Hoja de Gestión o Solicitud no válida." |
| `MSG-MAS-ADM-007` | Solicitud huérfana sin datos de Itemplan en BD | `tstNotificacion` | Error Integridad | "Error interno: la solicitud no cuenta con Itemplan asociado." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud debe vincular unívocamente un único Itemplan base.
* **`RN-MAS-024` (Consistencia Contable OPEX):** Los datos maestros de la obra deben reflejar fidedignamente la combinatoria contable activa (CECO, Cuenta, Línea y AF).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda apertura de auditoría registra la traza de lectura del operador.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Apertura Conforme y Auditoría de Obra y Combinatoria OPEX (Happy Path)
* **Dado que** el Gestor de Despliegue visualiza una solicitud OPEX en la bandeja,
* **Cuando** hace clic en el icono de lupa `icnVerDetalleSolicitud`,
* **Entonces** el sistema abre el modal `mdlDetalleSolicitudOpex`, activa `spnCargaDetalle` y recupera los datos de la obra,
* **Y** despliega en `tabDetalleObraOpex` el Itemplan, zonal, subproyecto, EECC y la combinatoria contable (Línea OPEX, CECO, Cuenta y AF).

### Escenario 2: Inspección de Partidas de Transporte en Segunda Pestaña
* **Dado que** el operador tiene abierto el modal `mdlDetalleSolicitudOpex`,
* **Cuando** selecciona la pestaña `tabDetallePOOpex`,
* **Entonces** el sistema renderiza la grilla `tblDetallePartidasPOOpex` listando cada partida de baremo con su código, descripción, precio unitario pactado, cantidad final ejecutada y subtotal.

### Escenario 3: Bloqueo por Identificador de Solicitud Inválido
* **Dado que** la solicitud referenciada presenta una inconsistencia de clave primaria en base de datos,
* **Cuando** el cliente solicita el detalle al backend,
* **Entonces** el sistema devuelve error HTTP 400 y despliega la notificación `"Hoja de Gestión o Solicitud no válida."` (`MSG-MAS-OPE-002`).

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de inspección modal OPEX).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `tab...`, `tbl...`, `lbl...`, `btn...`, `spn...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_opex:read`).
- [x] Detalle de combinatoria contable cuatridimensional (`RN-MAS-024`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-OPE-002`, `MSG-MAS-ADM-007`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
