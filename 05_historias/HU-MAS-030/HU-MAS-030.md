---
id: HU-MAS-030
title: "Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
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
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/getPtrByHGestionOCItemPlan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-030 -- Auditoría e Inspección Modal de Detalle de Obra y Partidas de Mano de Obra (POs) en OC OPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 2: Auditoría e Inspección Modal)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`) $\rightarrow$ `/getPtrByHGestionOCItemPlan`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario proporciona la capacidad interactiva de auditoría técnica y financiera en ventana modal para cualquier solicitud de Orden de Compra OPEX en Más Despliegue. Permite a los Gestores de Despliegue, Administradores de OC y analistas de finanzas examinar mediante una vista estructurada en dos pestañas (`DETALLE OBRA` y `DETALLE PO`):
1. Los datos maestros y de localización de la obra junto a su combinatoria contable cuatridimensional activa (`Línea OPEX`, `CECO - Centro de Costos`, `Cuenta Contable` y `Área Funcional`) requerida por la normativa corporativa de Telefónica (`RN-MAS-024`).
2. El desglose pormenorizado de las partidas de mano de obra de transporte/mantenimiento valorizadas en campo, auditando baremos oficiales, descripciones normadas, precios unitarios contratados, volúmenes de obra ejecutados y subtotales monetarios.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Despliegue, Administrador de OC o Analista de Gestión Económica (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic en el icono de inspección (lupa) de una solicitud en la bandeja de OC OPEX para abrir una ventana modal interactiva con pestañas de detalle de obra y desglose de partidas de POs.
* **Para:** Auditar la conformidad técnica y económica de las actividades ejecutadas en campo antes de validar adendas de edición (`HU-MAS-032`) o formalizar la certificación contable (`HU-MAS-033`), verificando que los costos correspondan a gasto operativo genuino debidamente respaldado (`RN-MAS-003`, `RN-MAS-024`, `RN-GLO-001`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Inspección técnica de partidas de transporte y mantenimiento.
  * `ROLE_ADMIN_OC`: Auditoría contractual previa a validación de edición o certificación.
  * `ROLE_GETEC`: Verificación financiera y conciliación de cuentas contables OPEX.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:read`
* **Claims Evaluados (ABAC):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Inspección"]
        start_node(["🟢 Inicio: Clic en icnVerDetalleSolicitud"]) --> validate_id{"¿Código de Solicitud Válido?"}
        validate_id -- "No" --> err_invalid["⚠️ MSG-MAS-OPE-002: Hoja de Gestión no válida"]
        validate_id -- "Sí" --> open_dialog["🪟 Abrir Componente mdlDetalleSolicitudOpex"]
        open_dialog --> show_spn["⏳ Activar spnCargaDetalle"]
    end

    subgraph S2 ["2. Recuperación Asíncrona de Datos"]
        show_spn --> fetch_meta["⚙️ Obtener Metadatos de Obra y Combinatoria Contable OPEX"]
        show_spn --> fetch_pos["⚙️ Obtener Desglose de Partidas de POs (Mano de Obra)"]
        fetch_meta --> render_tabs["📋 Poblar Contenedor tabContenedorDetalleOpex"]
        fetch_pos --> render_tabs
    end

    subgraph S3 ["3. Auditoría por Pestañas"]
        render_tabs --> view_obra["📁 Pestaña tabDetalleObraOpex: Zonal, Subproyecto, EECC, CECO, Cuenta, Línea OPEX"]
        render_tabs --> view_po["📁 Pestaña tabDetallePOOpex: Código PO, Partidas, Precios, Cantidades y Subtotales"]
        view_obra --> user_action{"Acción del Operador"}
        view_po --> user_action
        user_action -- "Cerrar Diálogo" --> close_modal["Cerrar mdlDetalleSolicitudOpex"]
        close_modal --> end_node(["🔴 Fin: Inspección OPEX Concluida"])
    end
```

### 2.3 Componentes de Interfaz de Usuario
* **Disparador:** `icnVerDetalleSolicitud` (botón con icono de lupa en cada fila de `tblSolicitudesOcOpex`).
* **Modal Contenedor (`mdlDetalleSolicitudOpex`):** Diálogo maximizable con encabezado que exhibe `lblCodigoSolicitudModal` y `lblItemplanModal`.
* **Indicador de Progreso:** `spnCargaDetalle` (spinner reactivo de carga).
* **Pestaña 1 (`tabDetalleObraOpex`):**
  * Metadatos de Obra: `lblItemplanObra`, `lblNombreObra`, `lblSubproyectoObra`, `lblZonalObra`, `lblContratistaObra`, `lblContratoPadre`.
  * Combinatoria Contable OPEX (`RN-MAS-024`): `lblLineaOpexObra`, `lblCecoObra`, `lblCuentaObra`, `lblAreaFuncionalObra`, `lblImporteTotal`.
* **Pestaña 2 (`tabDetallePOOpex`):**
  * Grilla de Partidas (`tblDetallePartidasPOOpex`): Columnas para `Código PO`, `Código Partida` (baremo), `Descripción Partida`, `Baremo`, `Precio Unitario (S/)`, `Cantidad Inicial`, `Cantidad Final` y `Total Partida (S/)`.
* **Botón de Cierre:** `btnCerrarModalDetalle` para descartar el diálogo sin alterar el estado.

### 2.4 Reglas de Negocio y Mensajería (SSOT)
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud debe vincular unívocamente un único Itemplan base.
* **`RN-MAS-024` (Consistencia Contable OPEX):** Los datos maestros deben reflejar la correlación vigente entre Línea OPEX, CECO, Cuenta y Área Funcional.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Toda apertura del modal de detalle registra la traza de lectura en auditoría.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** Consulta sobre réplica sincronizada en tiempo real.
* **Mensajes Oficiales:**
  * `MSG-MAS-OPE-002`: *"Hoja de Gestión o Solicitud no válida."*
  * `MSG-MAS-ADM-007`: *"Error interno: la solicitud no cuenta con Itemplan asociado."*

---

## 3. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
Característica: Auditoría e Inspección Modal de Detalle de Obra y Partidas PO en OC OPEX

  Escenario: Apertura Conforme y Auditoría de Obra y Combinatoria OPEX (Happy Path)
    Dado que el Gestor de Despliegue visualiza una solicitud OPEX en la bandeja
    Cuando hace clic en el icono de lupa "icnVerDetalleSolicitud"
    Entonces el sistema abre el modal "mdlDetalleSolicitudOpex", activa "spnCargaDetalle" y recupera los datos de la obra
    Y despliega en "tabDetalleObraOpex" el Itemplan, zonal, subproyecto, EECC y la combinatoria contable (Línea OPEX, CECO, Cuenta y AF) segun "RN-MAS-024"

  Escenario: Inspección de Partidas de Transporte en Segunda Pestaña
    Dado que el operador tiene abierto el modal "mdlDetalleSolicitudOpex"
    Cuando selecciona la pestaña "tabDetallePOOpex"
    Entonces el sistema renderiza la grilla "tblDetallePartidasPOOpex" listando cada partida de baremo con su código, descripción, precio unitario pactado, cantidad final ejecutada y subtotal valorizado

  Escenario: Bloqueo por Identificador de Solicitud Inválido
    Dado que la solicitud referenciada no existe o contiene un formato no admisible
    Cuando el cliente solicita el detalle al backend
    Entonces el sistema devuelve código HTTP 404 y despliega la notificación "Hoja de Gestión o Solicitud no válida." segun "MSG-MAS-OPE-002"
```

---

## 4. Especificación Técnica y Arquitectura Cloud

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Endpoint:** `GET /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/detalle`
* **Seguridad:** Bearer Token JWT con scope `mas_despliegue:orden_compra_opex:read`
* **Respuesta Exitosa HTTP 200 (`DetalleSolicitudOcOpexResponseDto`):**
  ```json
  {
    "detalleObra": {
      "itemplan": "26-4220000002",
      "nombreObra": "AMPLIACION NODO 5G SAN ISIDRO",
      "subproyecto": "AMPLIACION 5G",
      "zonal": "LIMA",
      "contratista": "COBRA PERU S.A.",
      "contratoPadre": "CT-2024-0012",
      "lineaOpex": "LINEA MOVIL CORE 2026",
      "ceco": "PE10203040",
      "cuentaContable": "63210001",
      "areaFuncional": "AF_TRANSPORTE",
      "importeTotal": 14500.00
    },
    "partidasPo": [
      {
        "codigoPo": "PO-2026-TR-001",
        "codigoPartida": "MO-TR-0044",
        "descripcionPartida": "Tendido de Fibra Óptica Autosoportada 24 FO",
        "baremo": 1.25,
        "precioUnitario": 120.00,
        "cantidadInicial": 100.00,
        "cantidadFinal": 115.00,
        "subtotal": 13800.00
      }
    ]
  }
  ```

### 4.2 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor / Admin OC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Replica)

    Note over Usuario,DB: Fase 1: Petición de Detalle Modal y Validación de Seguridad
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/opex/solicitud/{id}/detalle (JWT)
    APIGW->>MS: Forward request con claims validados (Scope read)
    MS->>DB: Consultar metadatos de obra y combinatoria contable OPEX (RN-MAS-024)
    alt Solicitud no encontrada
        DB-->>MS: Fila no encontrada
        MS-->>APIGW: 404 Not Found (MSG-MAS-OPE-002)
        APIGW-->>Usuario: 404 Alerta "Hoja de Gestión o Solicitud no válida."
    else Solicitud Encontrada
        DB-->>MS: Registro maestro de obra y combinatoria contable
        MS->>DB: Consultar partidas de mano de obra de transporte vinculadas al Itemplan
        DB-->>MS: Lista de partidas valorizadas (Baremos, cantidades y precios)
        MS->>DB: INSERT INTO log_auditoria_consultas (RN-GLO-001)
        MS-->>APIGW: 200 OK DetalleSolicitudOcOpexResponseDto
        APIGW-->>Usuario: Renderizar mdlDetalleSolicitudOpex con pestañas tabDetalleObra y tabDetallePO
    end
```

---

## 5. Matriz de Trazabilidad y Calidad Docs-as-Code

| Elemento Funcional / Criterio | Artefacto Técnico / Implementación | Regla Vinculada | Estado |
|---|---|---|:---:|
| **Inspección de Metadatos y Combinatoria Contable** | Objeto `detalleObra` en DTO de respuesta | `RN-MAS-024` | Conforme |
| **Auditoría de Partidas de PO de Mano de Obra** | Lista `partidasPo` con baremos y precios unitarios | `RN-MAS-003` | Conforme |
| **Auditoría Transaccional de Consulta** | Registro en `log_auditoria_consultas` | `RN-GLO-001` | Conforme |
| **Manejo de Errores e Identificadores Inválidos** | Excepción `SolicitudNotFoundException` con HTTP 404 | `MSG-MAS-OPE-002` | Conforme |

