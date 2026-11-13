---
id: "HU-MAS-089"
title: "Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-088"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  endpoint: "ItemplanBolsa/getDetalleIpHijosByIpBolsa"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Hierarchical Sub-Table / Client-side Accumulators)"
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

# Historia de Usuario Unificada: HU-MAS-089

## Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-089`
* **Título:** Auditoría Jerárquica y Desglose Financiero de Obras Hijas en Solicitudes de Bolsa
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) (Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal)
* **Estimación:** **8.00 Story Points** (22.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas).
* **Quiero:** Abrir un diálogo modal interactivo desde cualquier fila de la bandeja de solicitudes grupales para auditar partida por partida la composición de todas las obras hijas vinculadas a la bolsa, visualizando su imputación contable (PEP 2 en CAPEX o CECO/Cuenta en OPEX) y calculando en tiempo real la sumatoria de costos con alerta visual para obras canceladas.
* **Para:** Verificar con exactitud matemática y contable la consistencia del techo presupuestal consolidado antes de la atención en SAP ERP, garantizando que ninguna obra cancelada distorsione la liquidación de la orden de compra grupal.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:detalle_hijos:read` (Permiso DB Legacy 452).
* **Claims Evaluados (ABAC):** `custom:segmento == "MAS_DESPLIEGUE"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Diálogo modal interactivo (`mdlDetalleHijosBolsa`) invocado desde la acción "Ver Hijos" (`btnAccionVerHijos`) de la bandeja principal.
  * Recuperación asíncrona no bloqueante de las obras secundarias subordinadas al Itemplan contenedor.
  * Exposición condicional de campos de imputación según el régimen de financiamiento (`RN-MAS-010`):
    * **Modalidad CAPEX:** Muestra la columna PEP 2 y oculta atributos de gasto operativo.
    * **Modalidad OPEX:** Muestra las columnas CECO, Cuenta, Área Funcional y Línea OPEX, ocultando PEP 2.
  * Resaltado visual con fondo rojizo y tooltip explicativo para obras en estado `CANCELADO` (`idEstadoPlan == 6`).
  * Cálculo reactivo del total consolidado en el pie de tabla (`tfoot`), excluyendo automáticamente del cómputo a las obras canceladas.
  * Manejo de excepciones y validación de existencia del contenedor macro (`MSG-MAS-OCG-006`).
* **Fuera del Alcance:**
  * Alta, baja o desvinculación de obras hijas desde la ventana modal (gestionado en Itemplan Grupal).
  * Modificación de montos o partidas de cotización.
  * Tramitación de órdenes de compra fuera de la modalidad de bolsa.

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional OPEX vs CAPEX | Si la bolsa es CAPEX expone PEP 2; si es OPEX expone CECO, Cuenta, Área Funcional y Línea OPEX. |
| `RN-MAS-011` | Asociación Jerárquica Condicional a Itemplan Grupal | Todas las obras desplegadas pertenecen a la relación maestro-detalle subordinada al Itemplan contenedor activo. |
| `RN-MAS-013` | Agrupación y Reglas de Presupuesto en OC Bolsa Móvil | La sumatoria consolidada del pie de tabla concuerda con el techo financiero de la orden de compra global. |
| `RN-MAS-020` | Transición de Estado Condicional de Itemplan Bolsa | Permite auditar que las obras hijas cuenten con su cotización registrada y aprobada. |
| `RN-MAS-021` | Fast-Track de Obras Hijas en Aprobación | El modal identifica las obras en estado `EN APROBACIÓN` que serán beneficiadas por la promoción automática al liquidarse la bolsa. |
| `RN-GLO-001` | Auditoría Inmutable del Sistema | Los datos expuestos reflejan los timestamps y costos registrados sin alteración. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:detalle_hijos:read`. |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-089 @smoke @happy_path @modal
Escenario: Despliegue exitoso del detalle de obras hijas de una bolsa activa
  Dado que el gestor visualiza la solicitud de bolsa para el Itemplan "26-0110900001" en la grilla principal
  Cuando pulsa el botón "Ver Hijos" (.btn-ver)
  Entonces el sistema abre el diálogo modal "mdlDetalleHijosBolsa"
  Y consulta al backend el desglose de obras hijas
  Y despliega la tabla "tblDetalleHijos" con todas las obras vinculadas
  Y muestra el pie de tabla "lblMontoTotalConsolidadoFooter" con la sumatoria consolidada de Mano de Obra

@HU-MAS-089 @happy_path @capex_view
Escenario: Visualización de columnas de imputación estructural para bolsa CAPEX
  Dado que la bolsa consultada corresponde a régimen presupuestal "CAPEX"
  Cuando se despliega el modal de detalle de hijos
  Entonces la tabla muestra visible la columna "PEP2" con el código de elemento WBS asignado
  Y oculta las columnas contables específicas de gasto corriente (CECO, Cuenta, Área Funcional)

@HU-MAS-089 @happy_path @opex_view
Escenario: Visualización de columnas de imputación contable para bolsa OPEX
  Dado que la bolsa consultada corresponde a régimen presupuestal "OPEX"
  Cuando se despliega el modal de detalle de hijos
  Entonces la tabla muestra visibles las columnas "CECO", "CUENTA", "ÁREA FUNCIONAL" y "LÍNEA OPEX"
  Y oculta la columna PEP 2

@HU-MAS-089 @happy_path @canceled_subworks
Escenario: Exclusión de obras hijas canceladas en el cálculo del total consolidado
  Dado que la bolsa contiene 5 obras hijas, de las cuales 1 se encuentra en estado "CANCELADO" (idEstadoPlan = 6) con costo de 2,000.00 PEN
  Y las 4 obras restantes suman 8,000.00 PEN
  Cuando el sistema renderiza el modal de detalle de hijos
  Entonces la fila de la obra cancelada se resalta con fondo rojizo de advertencia
  Y el pie de tabla calcula el monto consolidado total en exactamente "8,000.00 PEN", excluyendo la obra cancelada

@HU-MAS-089 @negative @not_found
Escenario: Error al consultar un identificador de Itemplan Grupal no existente
  Dado que se invoca la acción con un identificador de Itemplan vacío o inexistente
  Cuando se envía la petición al backend
  Entonces el sistema responde con error de validación "MSG-MAS-OCG-006" ("Itemplan Grupal inválido.")
  Y no abre la ventana modal de detalle
```

---

## 4. Especificación Técnica y Contratos de Integración

### 4.1 Endpoint REST y Contrato OpenAPI 3.0
* **Método y Ruta:** `GET /api/v1/mas-despliegue/solicitudes-oc-grupal/{itemplanBolsa}/hijos`
* **Propósito:** Recuperar el desglose pormenorizado de obras hijas y costos individuales asociados a un Itemplan Bolsa.
* **Parámetros de Ruta:** `itemplanBolsa` (String, formato `YY-XXXXXXXXXX`).
* **Payload Response (JSON - 200 OK):**
  ```json
  {
    "itemplanBolsa": "24-0010000001",
    "tipoPresupuesto": 1,
    "tipoPresupuestoDescripcion": "CAPEX",
    "totalHijos": 3,
    "totalHijosActivos": 2,
    "montoTotalConsolidado": 48500.000,
    "hijos": [
      {
        "itemplanHijo": "24-0100000101",
        "idEstadoPlan": 2,
        "estadoDescripcion": "EN APROBACIÓN",
        "pep2": "PEP2-001",
        "ceco": null,
        "cuenta": null,
        "areaFuncional": null,
        "lineaOpex": null,
        "montoMo": 28500.000,
        "esCancelado": false
      },
      {
        "itemplanHijo": "24-0100000102",
        "idEstadoPlan": 2,
        "estadoDescripcion": "EN APROBACIÓN",
        "pep2": "PEP2-001",
        "ceco": null,
        "cuenta": null,
        "areaFuncional": null,
        "lineaOpex": null,
        "montoMo": 20000.000,
        "esCancelado": false
      },
      {
        "itemplanHijo": "24-0100000103",
        "idEstadoPlan": 6,
        "estadoDescripcion": "CANCELADO",
        "pep2": "PEP2-001",
        "ceco": null,
        "cuenta": null,
        "areaFuncional": null,
        "lineaOpex": null,
        "montoMo": 5000.000,
        "esCancelado": true
      }
    ]
  }
  ```

### 4.2 Query SQL Optimizada (Aurora PostgreSQL)
```sql
SELECT 
    h.itemplan AS itemplan_hijo,
    h.id_estado_plan,
    ep.estado AS estado_descripcion,
    h.pep2,
    h.ceco,
    h.cuenta,
    h.area_funcional,
    lo.descripcion AS linea_opex,
    COALESCE(po.costo_total_mo, 0.000) AS monto_mo,
    (h.id_estado_plan = 6) AS es_cancelado
FROM obras.planobra h
INNER JOIN catalogos.estado_plan ep ON h.id_estado_plan = ep.id
LEFT JOIN obras.ptr_planta_interna po ON h.itemplan = po.itemplan AND po.flg_activa = 1
LEFT JOIN catalogos.linea_opex lo ON h.idlineaopex = lo.id
WHERE h.itemplan_padre = :itemplanBolsa
ORDER BY h.fecha_registro ASC;
```

---

## 5. Consideraciones Técnicas, Dependencias y Matriz CoE

* **Eficiencia de Consulta y Cache:** Consulta ejecutada con `@Transactional(readOnly = true)`. Al tratarse de un desglose acotado a las obras de una bolsa ($N \le 200$), la carga se realiza en memoria sin necesidad de paginación adicional en el modal.
* **Resiliencia en Frontend:** Si alguna obra hija registra `idEstadoPlan == 6`, el cálculo en Angular aplica un `computed()` reactivo que filtra automáticamente los cancelados:
  $$\text{totalMonto} = \text{hijos}().\text{filter}(h \implies !h.\text{esCancelado}).\text{reduce}((acc, h) \implies acc + h.\text{montoMo}, 0)$$
* **Matriz de Cumplimiento CoE:**
  * **API Government:** Contrato OpenAPI 3.0 con records inmutables Java 21 y DTOs tipados.
  * **Observabilidad:** Métrica Micrometer `mas_despliegue.detalle_hijos.consultas` (Counter) y Timer de latencia.
  * **DevSecOps:** Validación de regex en el identificador de Itemplan (`^[0-9]{2}-[0-9]{10}$`) para prevenir ataques de inyección.

