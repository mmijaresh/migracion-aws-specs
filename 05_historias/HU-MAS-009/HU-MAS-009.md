---
id: HU-MAS-009
title: Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: validacion_cotizacion
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-008
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-002
  - RN-MAS-013
  - RN-MAS-021
  - RN-MAS-022
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora
  event_broker: Apache Kafka (MSK)
---

# HU-MAS-009 -- Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor Integratel (`ROLE_GESTOR_INTEGRATEL`) con permisos de supervisión técnica y aprobación económica
* **Quiero:** Consultar en la bandeja de obras aquellas que se encuentren en estado `EN APROBACIÓN`, revisar la consistencia presupuestal cotizada por la contrata y seleccionar la acción de evaluación (`validar` o `Rechazar`) en el modal interactivo de decisión rápida
* **Para:** Garantizar la legitimidad contractual del proveedor, verificar la disponibilidad presupuestal en SAP ERP (CAPEX/OPEX), aplicar la ruta ágil Fast-Track en obras tipo OC Bolsa o Itemplan Hijo promoviéndolas directamente a `EN OBRA` con la OC heredada, enrutar obras estándar a `PDT. OC` para emisión por GETEC, o retornar obras con inconsistencias a `REGISTRADO` para subsanación inmediata de la contrata

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría Transaccional]: Registro obligatorio de usuario (`ROLE_GESTOR_INTEGRATEL`), timestamp UTC, dirección IP de origen, estado previo (`EN APROBACIÓN`) y nuevo estado en la bitácora histórica.
* `RN-GLO-002` [Control de Acceso RBAC]: Solo usuarios autenticados con rol Gestor Integratel y scope `mas-despliegue:cotizacion:decision` están autorizados para validar o rechazar cotizaciones.
* `RN-MAS-002` [Retorno por Rechazo de Cotización a la EECC]: Al seleccionar `Rechazar`, la PO de cotización pasa a estado `CANCELADO` y el Itemplan retrocede automáticamente a `REGISTRADO` emitiendo `MSG-MAS-029`.
* `RN-MAS-013` [Reglas de Presupuesto en OC Bolsa Móvil]: Los Itemplans Hijos operan bajo el marco financiero de su bolsa contenedora sin requerir emisión de OC individual externa en SAP.
* `RN-MAS-021` [Fast-Track y Bypass de Solicitud de OC para Obras Bolsa e Itemplans Hijos]: Si la obra opera bajo modalidad OC Bolsa o es Itemplan Hijo, la validación hereda la OC y Cesta de la bolsa, marca la OC como atendida y transiciona directamente a `EN OBRA` (`MSG-MAS-028`). En obras estándar, genera solicitud de compra y pasa a `PDT. OC` (`MSG-MAS-SUC-003`).
* `RN-MAS-022` [Validación Presupuestal, Costo Mínimo y Vigencia de Contrato Marco]: Previo a aprobar, verifica que el Contrato Marco de la EECC esté activo (`MSG-MAS-025`), que el monto cotizado supere S/ 30.00 (`MSG-MAS-026`) y que exista saldo suficiente en el PEP SAP (CAPEX) o CECO/Fase (OPEX) (`MSG-MAS-027`).

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Rol Autorizado:** `ROLE_GESTOR_INTEGRATEL`
* **OAuth2 / JWT Scope:** `mas-despliegue:cotizacion:decision`

### 3.2 Contratos de Integración (REST OpenAPI)
* **Endpoint:** `POST /api/v1/mas-despliegue/obras/{itemplan}/cotizacion/decision`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`
* **Request Payload (Decisión):**
```json
{
  "accion": "VALIDAR",
  "motivoRechazo": null
}
```
* **Response Payload (200 OK - Fast-Track):**
```json
{
  "codigo": "MSG-MAS-028",
  "mensaje": "La cotización ha sido aprobada bajo modalidad OC Bolsa / Itemplan Hijo. Se asignó la OC de la bolsa y la obra transicionó directamente a EN OBRA.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "EN APROBACION",
  "estadoNuevo": "EN OBRA",
  "ordenCompra": "4500123456",
  "cesta": "10009876",
  "ruta": "FAST_TRACK",
  "fechaTransaccion": "2026-09-30T15:20:00Z"
}
```
* **Response Payload (200 OK - Estándar):**
```json
{
  "codigo": "MSG-MAS-SUC-003",
  "mensaje": "La cotización del Itemplan 26-1920000015 ha sido validada exitosamente. La obra transiciona al estado PDT. OC.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "EN APROBACION",
  "estadoNuevo": "PDT. OC",
  "solicitudOcId": 54201,
  "ruta": "ESTANDAR",
  "fechaTransaccion": "2026-09-30T15:20:00Z"
}
```

### 3.3 Modelo Relacional Impactado (PostgreSQL Aurora)
* `itemplan`: Actualización de columnas `estado_plan` (`PDT. OC`, `EN OBRA` o `REGISTRADO`), `orden_compra` y `cesta` (en Fast-Track).
* `po_mano_obra`: Actualización de `estado` a `APROBADO` o `CANCELADO`.
* `solicitud_orden_compra`: Inserción de registro con `tipo_solicitud = 1` (Creación OC), `estado = 'PENDIENTE'` en ruta estándar.
* `auditoria_itemplan`: Inserción del evento y actor de decisión.

### 3.4 Eventos Kafka (Apache Kafka MSK)
* **Topic:** `hublean.mas-despliegue.cotizacion-decidida.v1`
* **Clave de partición:** `itemplan`
* **Payload:**
```json
{
  "eventId": "c7a8b9f0-281b-4d33-bc44-59e2f9d8a110",
  "eventType": "COTIZACION_DECIDIDA",
  "timestamp": "2026-09-30T15:20:00Z",
  "payload": {
    "itemplan": "26-1920000015",
    "decision": "VALIDAR",
    "nuevoEstado": "EN OBRA",
    "tipoRuta": "FAST_TRACK",
    "ordenCompra": "4500123456",
    "gestorUsuario": "carlos.alvarado"
  }
}
```

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @validacion_cotizacion
Característica: Validación y Decisión de Cotización de Obra con Enrutamiento Fast-Track

  @smoke @happy_path @ruta_estandar
  Escenario: Validación exitosa de cotización para obra estándar CAPEX con pase a PDT. OC
    Dado que el Gestor Integratel consulta un Itemplan estándar en estado "EN APROBACIÓN"
    Y el proveedor cuenta con Contrato Marco activo y vigente
    Y el monto cotizado supera el umbral mínimo de S/ 30.00
    Y existe disponibilidad presupuestal suficiente en el elemento PEP SAP
    Cuando el gestor abre el modal de decisión y presiona "validar"
    Entonces el sistema reserva el saldo en el elemento PEP
    Y genera la solicitud de "CREACIÓN OC" en estado "PENDIENTE"
    Y transiciona el estado del Itemplan a "PDT. OC" con código de respuesta "MSG-MAS-SUC-003"

  @smoke @happy_path @fast_track
  Escenario: Aprobación Fast-Track para obra bajo modalidad OC Bolsa o Itemplan Hijo
    Dado que el Itemplan en estado "EN APROBACIÓN" opera bajo modalidad "OC Bolsa" o es "Itemplan Hijo"
    Y cuenta con Contrato Marco activo y presupuesto validado en la bolsa contenedora
    Cuando el Gestor Integratel presiona el botón "validar"
    Entonces el sistema hereda automáticamente la Orden de Compra y Cesta de la bolsa
    Y registra la Orden de Compra como atendida sin generar solicitud a SAP
    Y transiciona directamente el estado del Itemplan a "EN OBRA" emitiendo "MSG-MAS-028"

  @happy_path @rechazo
  Escenario: Rechazo de cotización con retroceso automático al estado REGISTRADO
    Dado que el Gestor Integratel detecta inconsistencias en los montos cotizados del Itemplan
    Cuando abre el modal de decisión y presiona el botón "Rechazar"
    Entonces el sistema actualiza el estado de la PO de Mano de Obra a "CANCELADO"
    Y transiciona automáticamente el estado del Itemplan a "REGISTRADO"
    Y emite la notificación "MSG-MAS-029" dejando la obra disponible para nueva cotización

  @negative @contrato_inactivo
  Escenario: Bloqueo de validación por Contrato Marco inactivo o no vigente
    Dado que la Empresa Colaboradora asociada al Itemplan tiene su Contrato Marco inactivo
    Cuando el Gestor Integratel intenta validar la cotización
    Entonces el sistema bloquea la transacción sin modificar el estado de la obra
    Y retorna código de error 422 con mensaje "MSG-MAS-025"

  @validation @presupuesto_insuficiente
  Escenario: Bloqueo de validación por saldo presupuestal insuficiente en PEP
    Dado que el elemento PEP asignado al Itemplan CAPEX no dispone de saldo suficiente en SAP
    Cuando el Gestor Integratel presiona "validar"
    Entonces el sistema deniega la aprobación, deriva la obra a la bandeja de quiebres presupuestales
    Y retorna código de error 409 con mensaje "MSG-MAS-027"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Tiempo de Respuesta:** Latencia máxima de 1.8 segundos en la validación estándar y 800 ms en la resolución Fast-Track.
* **Concurrencia:** Bloqueo pesimista o select for update a nivel de fila sobre el `itemplan` para evitar doble validación o carreras entre gestores.
* **Trazabilidad y Observabilidad:** Inyección de `traceId` / `spanId` en cabeceras HTTP y eventos Kafka, con logs estructurados en formato JSON.

### 5.2 Definition of Ready (DoR)
* [x] Insumo funcional revisado y auditado en `04_borradores/HU-MAS-009/HU-MAS-009-input.md`.
* [x] Flujo de procesos y máquina de estados ratificada en `02_contexto/flujos/mas_despliegue/obras_despliegue.md`.
* [x] Reglas de negocio catalogadas (`RN-MAS-021`, `RN-MAS-022`) en `01_glosario/reglas_negocio/mas_despliegue.md`.

### 5.3 Definition of Done (DoD)
* [ ] Pruebas unitarias con cobertura $\ge 85\%$ en servicios de decisión y enrutador Fast-Track.
* [ ] Escenarios BDD Gherkin automatizados en suite de integración.
* [ ] Contrato OpenAPI validado sin discrepancias en schema DTO.
* [ ] Bitácora de auditoría transaccional verificada en base de datos.
