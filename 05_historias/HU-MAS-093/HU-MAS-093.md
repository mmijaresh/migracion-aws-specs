---
id: "HU-MAS-093"
title: "Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-092"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandejaQuiebre"
  permission_db_id: 453
  endpoint: "ItemplanBolsa/getDetalleIpHijosByIpBolsa"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Data Tables / Reactive Sum Calculations / Status Badges)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Generated"
priority: "Medium"
estimate_story_points: 8.00
estimated_hours:
  analysis: 8.00
  development: 8.00
  architecture: 2.00
  testing: 4.00
  total: 22.00
responsible: "Carlos Alvarado"
---

# Historia de Usuario Unificada: HU-MAS-093

## Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-093`
* **Título:** Inspección de Causa Raíz y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa en Quiebre
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_oc_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-092/HU-MAS-092.md) (Consola de Consulta y Monitoreo Especializado de Solicitudes de Bolsa en Quiebre Presupuestal)
* **Estimación:** **8.00 Story Points** (22.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Analista GETEC (Finanzas / Gestión Económica) / Gestor Móvil Telefónica.
* **Quiero:** Abrir una ventana modal interactiva desde la bandeja de quiebres para auditar la estructura completa de obras hijas subordinadas al Itemplan Grupal retenido, visualizando la causa del quiebre, los elementos PEP (en CAPEX), las combinatorias CECO/Cuenta/Línea OPEX (en OPEX) y la sumatoria total consolidada de mano de obra.
* **Para:** Determinar la causa raíz del déficit de fondos a nivel granular (obra por obra), corroborando si el quiebre se debe a agotamiento de cupo en un PEP específico o falta de presupuesto OPEX, permitiendo a GETEC gestionar ampliaciones de saldo puntuales antes de liberar la bolsa.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_MOVIL_TELEFONICA`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read` (Permiso DB Legacy 453).
* **Claims Evaluados (ABAC):** `custom:dominio == "mas_despliegue"`, `custom:permiso_quiebres_oc == "true"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Diálogo modal interactivo (`mdlDetalleHijosQuiebre`) invocado al pulsar el botón "Ver Hijos" (`btnVerHijosFila`) sobre cualquier expediente de la Bandeja de Quiebres (`HU-MAS-092`).
  * Tarjeta de diagnóstico contextual (`pnlResumenQuiebre`) en la cabecera del modal, exponiendo la causal formal tipificada (`lblResumenMotivo`), justificación técnica textual (`lblResumenComentario`), fecha de desvío y usuario ejecutor.
  * Grilla detallada de obras hijas (`tblDetalleHijosQuiebre`) con renderizado condicional de imputación financiera según el régimen contable (`RN-MAS-010`):
    * En **CAPEX**: expone el elemento PEP 2.
    * En **OPEX**: expone Centro de Costos (CECO), Cuenta Contable, Área Funcional y Línea OPEX.
  * Formateo de costo cotizado de Mano de Obra (`monto_mo`) en Soles con 3 decimales (`es-PE`).
  * Advertencia visual en fondo rosado suave (`.row-cancelada`) para obras hijas canceladas (`idEstadoPlan == 6`), con exclusión automática de su importe en la sumatoria consolidada del pie de tabla (`lblTotalMontoMo`).
  * Validación del código correlativo de Itemplan contenedor (`MSG-MAS-OCG-006`).
* **Fuera del Alcance:**
  * Modificación de importes, partidas unitarias o desvinculación manual de obras hijas desde este modal de solo lectura.
  * Ejecución del dictamen de liberación transaccional (atendido en `HU-MAS-094`).

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La grilla adapta sus columnas contables: en régimen CAPEX expone PEP 2; en régimen OPEX expone CECO, Cuenta, Área Funcional y Línea OPEX. |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las obras individuales listadas deben mantener integridad relacional con el Itemplan macro a través de `planobra_bolsa_x_solicitud_oc`. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco | La sumatoria consolidada de MO excluye automáticamente obras en condición cancelada (`idEstadoPlan == 6`) para proveer el monto exacto a cubrir ante Finanzas. |
| `RN-GLO-001` | Secuencia Obligatoria de Estados y Auditoría Inmutable | Las obras hijas reflejan su estado operativo real y la inspección no altera su ciclo de vida. |
| `RN-GLO-002` | Autenticación y Rol Activo RBAC/JWT | Requiere sesión activa con el scope `mas_despliegue:solicitud_oc_grupal:quiebre_hijos:read`. |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-093 @smoke @happy_path
Escenario: Desglose y cálculo reactivo exitoso de obras hijas en bolsa en quiebre
  Dado que el Analista de GETEC tiene en pantalla una solicitud en quiebre con Itemplan Grupal "26-0110900010"
  Cuando hace clic en el botón "Ver Hijos" ("btnVerHijosFila")
  Entonces el sistema abre el modal emergente "mdlDetalleHijosQuiebre"
  Y despliega en la cabecera el Motivo de Quiebre y Comentario Justificativo
  Y lista en "tblDetalleHijosQuiebre" las obras hijas con sus imputaciones contables (PEP2 o CECO/Cuenta/Línea OPEX) y costos unitarios de MO
  Y calcula reactivamente en "lblTotalMontoMo" la sumatoria exacta del costo de Mano de Obra excluyendo obras en estado CANCELADO

@HU-MAS-093 @negative @validation
Escenario: Bloqueo de apertura por código de Itemplan Grupal nulo o inválido
  Dado que la fila seleccionada carece de un código de Itemplan Grupal válido
  Cuando se dispara el evento de apertura de detalle de hijos
  Entonces el sistema cancela la invocación al backend
  Y muestra la notificación de error catalogada "MSG-MAS-OCG-006" ("Itemplan Grupal inválido.")
  Y mantiene cerrada la ventana modal

@HU-MAS-093 @alternative @empty_children
Escenario: Itemplan Grupal sin obras hijas activas asociadas
  Dado que una solicitud de bolsa en quiebre no posee obras hijas en base de datos
  Cuando el analista abre el modal de detalle de hijos
  Entonces el sistema despliega el modal mostrando la fila vacía con el mensaje "MSG-MAS-OCG-015"
  Y fija el total acumulado en "lblTotalMontoMo" en "S/ 0.000"

@HU-MAS-093 @alternative @close_modal
Escenario: Cierre de modal y preservación del contexto de la bandeja
  Dado que el analista ha concluido la inspección de obras hijas en el modal
  Cuando presiona el botón "Cerrar" ("btnCerrarModalHijos") o presiona la tecla "Escape"
  Entonces el sistema destruye el diálogo modal sin emitir mutaciones
  Y restituye el foco interactivo a la fila correspondiente en la Bandeja de Quiebres
```

---

## 4. Contratos de Datos y Especificación Técnica

### 4.1 Endpoint REST
* **Método y Ruta:** `GET /api/v1/mas-despliegue/solicitudes-oc-grupal/{itemplanBolsa}/hijos-quiebre`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Response Body (`DetalleHijosQuiebreResponse`):**
  ```json
  {
    "itemplanBolsa": "26-0110900010",
    "codigoSolicitud": "SOL-BOL-2026-0001",
    "tipoPresupuesto": "CAPEX",
    "motivoQuiebre": "DÉFICIT PRESUPUESTAL SAP PS",
    "comentarioQuiebre": "Saldo insuficiente en elemento PEP P-2026-FO-LIMA-01.",
    "fechaQuiebre": "2026-11-11T19:35:00Z",
    "usuarioQuiebre": "CARLOS.ALVARADO",
    "totalHijos": 12,
    "totalActivos": 11,
    "totalCancelados": 1,
    "montoTotalConsolidado": 41280.500,
    "hijos": [
      {
        "itemplan": "26-0110900011",
        "idEstadoPlan": 2,
        "estadoPlan": "EN APROBACIÓN",
        "pep2": "P-2026-FO-LIMA-01-01",
        "ceco": null,
        "cuenta": null,
        "areaFuncional": null,
        "lineaOpex": null,
        "montoMo": 3500.000,
        "esCancelado": false
      },
      {
        "itemplan": "26-0110900015",
        "idEstadoPlan": 6,
        "estadoPlan": "CANCELADO",
        "pep2": "P-2026-FO-LIMA-01-05",
        "ceco": null,
        "cuenta": null,
        "areaFuncional": null,
        "lineaOpex": null,
        "montoMo": 4000.000,
        "esCancelado": true
      }
    ]
  }
  ```

---

## 5. Matriz de Trazabilidad y Dependencias

* **Historia Prerrequisito:** [`HU-MAS-092`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-092/HU-MAS-092.md) (Consola de Consulta y Monitoreo de Solicitudes en Quiebre).
* **Historias Sucesoras Directas:** [`HU-MAS-094`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-094/HU-MAS-094-input.md) (Dictamen Resolutivo y Liberación Transaccional de Solicitudes de Bolsa en Quiebre).
* **Políticas Aplicadas:** `RN-MAS-010`, `RN-MAS-011`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`.

