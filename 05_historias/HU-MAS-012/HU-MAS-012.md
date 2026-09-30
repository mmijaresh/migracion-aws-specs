---
id: HU-MAS-012
title: Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición
epic: Más Despliegue / Gestión de Obras Móviles (+Despliegue)
domain: mas_despliegue
bounded_context: liquidacion_obras
shared_dependencies:
  - usuarios
  - sites_inventory
prerequisites:
  - HU-MAS-011
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-004
  - RN-MAS-006
  - RN-MAS-027
  - RN-MAS-028
  - RN-MAS-029
status: Ready_for_Development
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x (Java 21)
  database: PostgreSQL Aurora
  event_broker: Apache Kafka (MSK)
---

# HU-MAS-012 -- Validación de la Obra en Bandeja y Bifurcación de Solicitudes de Certificación y Edición

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor Integratel (`ROLE_GESTOR_INTEGRATEL`) con perfil de Gestor Validador de obras
* **Quiero:** Consultar las obras en estado `PRE-LIQUIDADO` en la Bandeja de Validación, auditar las partidas ejecutadas de Mano de Obra y descargar el archivo de evidencias fotográficas para validar la conformidad de los trabajos, y ejecutar el dictamen de aprobación o rechazo
* **Para:** Certificar la veracidad física y económica de las obras en campo, generar automáticamente la solicitud de Edición de OC (Tipo 2) si existieron variaciones económicas (`RN-MAS-006`), generar la solicitud de Certificación de OC (Tipo 3) para habilitar el circuito de firmas digitales (`HL-119`), transicionando la obra al estado `TERMINADO` (con edición requerida) o `EN CERTIFICACIÓN` (sin edición), o retornando la obra a `EN OBRA` ante no conformidades

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría Transaccional]: Registro obligatorio del Gestor Integratel validador, timestamp UTC, IP, acción (`Aprobado` o `Rechazado`), motivo de rechazo si aplica, y nuevo estado transicionado.
* `RN-GLO-002` [Control de Acceso RBAC]: Solo gestores con rol `ROLE_GESTOR_INTEGRATEL` y scope `mas-despliegue:obra:validar` pueden auditar y dictaminar liquidaciones.
* `RN-MAS-004` [Premisa de Estado Pre-Liquidado]: Solo se habilitan las acciones de validación si el Itemplan se encuentra estrictamente en estado `PRE-LIQUIDADO`.
* `RN-MAS-006` [Detección de Discrepancia Financiera para Edición de OC]: Si el monto liquidado difiere del monto inicial de la OC, se genera mandatoriamente la solicitud de Edición de OC (Tipo 2) en estado `PENDIENTE`.
* `RN-MAS-027` [Auditoría Obligatoria y Verificación Previa de Evidencias]: Para procesar la aprobación unitaria, el sistema verifica que el gestor haya descargado/abierto previamente el archivo de evidencias (`MSG-MAS-035`) y que la obra no posea solicitudes de edición pendientes sin atender (`MSG-MAS-036`).
* `RN-MAS-028` [Bifurcación de Solicitudes y Transición de Estados Post-Validación]:
  - Si hay edición (`flg_solicitud_edic = 1`): Genera Solicitud de Edición de OC (Tipo 2), Solicitud de Certificación (Tipo 3) y transiciona el Itemplan al estado **`TERMINADO`**.
  - Si no hay edición (`flg_solicitud_edic = 0`): Genera únicamente la Solicitud de Certificación (Tipo 3) y transiciona directamente al estado **`EN CERTIFICACIÓN`**.
  - Si se rechaza: Exige motivo de rechazo y retorna el Itemplan al estado **`EN OBRA`** (`MSG-MAS-037`).
* `RN-MAS-029` [Control de Quiebre por Exceso de Porcentaje en Edición]: Si el incremento porcentual supera el umbral paramétrico de tolerancia, la obra se deriva automáticamente a la bandeja de Quiebre por Porcentaje de Edición (`MSG-MAS-038`).

## 3. Especificación Técnica

### 3.1 Roles y Scopes Requeridos
* **Rol Autorizado:** `ROLE_GESTOR_INTEGRATEL`
* **OAuth2 / JWT Scope:** `mas-despliegue:obra:validar`

### 3.2 Contratos de Integración (REST OpenAPI)

#### Endpoint: Dictaminar Validación de Obra
* **Ruta:** `POST /api/v1/mas-despliegue/obras/{itemplan}/validacion`
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: <UUID>`
* **Request Body (Aprobación):**
```json
{
  "accion": "APROBAR",
  "motivoRechazo": null
}
```
* **Response 200 OK (Caso Con Edición - Estado TERMINADO):**
```json
{
  "codigo": "MSG-MAS-SUC-006",
  "mensaje": "Obra validada exitosamente. Se generó solicitud de Edición de OC y solicitud de Certificación.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "PRE-LIQUIDADO",
  "estadoNuevo": "TERMINADO",
  "solicitudEdicionId": 78901,
  "solicitudCertificacionId": 78902,
  "fechaValidacion": "2026-09-30T16:15:00Z"
}
```
* **Response 200 OK (Caso Sin Edición - Estado EN CERTIFICACIÓN):**
```json
{
  "codigo": "MSG-MAS-SUC-006",
  "mensaje": "Obra validada exitosamente sin discrepancia. Transiciona directamente a EN CERTIFICACIÓN.",
  "itemplan": "26-1920000015",
  "estadoPrevio": "PRE-LIQUIDADO",
  "estadoNuevo": "EN CERTIFICACION",
  "solicitudCertificacionId": 78903,
  "fechaValidacion": "2026-09-30T16:15:00Z"
}
```

### 3.3 Modelo Relacional Impactado (PostgreSQL Aurora)
* `solicitud_orden_compra`: Inserción de registro tipo 2 (`EDICION_OC`, `PENDIENTE`) y tipo 3 (`CERTIFICACION_OC`, `EN_ESPERA_ACTA`).
* `itemplan`: Actualización de `estado_plan` (`TERMINADO` o `EN CERTIFICACION`), `fecha_validacion` y `usuario_validador`.
* `po_mano_obra`: Actualización de `estado_validacion = 'VALIDADO'`.

### 3.4 Eventos Kafka (Apache Kafka MSK)
* **Topic:** `hublean.mas-despliegue.obra-validada.v1`
* **Payload:**
```json
{
  "eventId": "a7b8c9d0-1e2f-3a4b-5c6d-7e8f9a0b1c2d",
  "eventType": "OBRA_VALIDADA",
  "timestamp": "2026-09-30T16:15:00Z",
  "payload": {
    "itemplan": "26-1920000015",
    "decision": "APROBAR",
    "estadoNuevo": "TERMINADO",
    "requiereEdicion": true,
    "gestorValidador": "gestor.integratel"
  }
}
```

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @liquidacion_obras @validacion_obra
Característica: Validación de la Obra en Bandeja y Bifurcación de Solicitudes

  @smoke @happy_path @con_edicion
  Escenario: Aprobación de validación con discrepancia de montos pasando a estado TERMINADO
    Dado que el Gestor Integratel audita una obra en estado "PRE-LIQUIDADO"
    Y ha descargado previamente el archivo de evidencias fotográficas
    Y el monto liquidado supera al monto inicial de la Orden de Compra
    Cuando el gestor selecciona "Aprobar Validación" y confirma en el diálogo
    Entonces el sistema genera la solicitud de Edición de OC en estado "PENDIENTE"
    Y genera la solicitud de Certificación en estado "EN ESPERA DE ACTA"
    Y transiciona el Itemplan al estado "TERMINADO" con mensaje "MSG-MAS-SUC-006"

  @happy_path @sin_edicion
  Escenario: Aprobación de validación sin discrepancia pasando a EN CERTIFICACIÓN
    Dado que una obra en estado "PRE-LIQUIDADO" tiene monto liquidado igual al monto de compra
    Y el gestor cumplió con la auditoría documental obligatoria
    Cuando el gestor aprueba la validación
    Entonces el sistema genera exclusivamente la solicitud de Certificación
    Y transiciona directamente el estado del Itemplan a "EN CERTIFICACIÓN"

  @happy_path @rechazo
  Escenario: Rechazo de liquidación con retorno de la obra a EN OBRA
    Dado que el gestor validador identifica evidencias ilegibles o partidas no ejecutadas
    Cuando presiona "Rechazar" e ingresa el motivo obligatorio de no conformidad
    Entonces el sistema retorna el estado del Itemplan a "EN OBRA"
    Y emite la notificación "MSG-MAS-037" habilitando a la contrata para corregir

  @negative @evidencias_no_revisadas
  Escenario: Bloqueo de validación por omisión de revisión previa de evidencias
    Dado que el gestor intenta aprobar una obra sin haber descargado las evidencias
    Cuando pulsa "Aprobar Validación"
    Entonces el sistema bloquea la transacción con la advertencia "MSG-MAS-035"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Desacoplamiento de Integraciones:** Refactorización de antiguas llamadas cURL síncronas hacia Site Inventory a eventos de dominio en Kafka MSK ejecutados fuera del bloque transaccional de BD.
* **Seguridad y Auditoría:** Prohibición absoluta de bypass por ID de usuario hardcodeado. Registro criptográfico de la bitácora de auditoría.

### 5.2 Definition of Ready (DoR)
* [x] Insumo funcional revisado en `04_borradores/HU-MAS-012/HU-MAS-012-input.md`.
* [x] Flujo de bifurcación validado en `02_contexto/flujos/mas_despliegue/obras_despliegue.md`.
* [x] Reglas `RN-MAS-027`, `RN-MAS-028` y `RN-MAS-029` registradas.

### 5.3 Definition of Done (DoD)
* [ ] Pruebas unitarias de bifurcación de estados con cobertura $\ge 85\%$.
* [ ] Pruebas de integración de generación concurrente de solicitudes verificadas.
