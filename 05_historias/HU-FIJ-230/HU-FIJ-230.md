---
id: HU-FIJ-230
title: "Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-228
  - HU-FIJ-229
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-019
  - RN-FIJ-020
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatDialog / Angular Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-230 — Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-230` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Modales de Liquidación Presupuestal (`#modalLiquidacion`, `#modalConfirmacionPreventiva`, `#modalExitoLiquidacion`) |
| **Flujo Origen** | `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md)) |
| **Actores Principales** | Controlador de Planificación (FinOps), Jefe de Ingeniería TDP, Gestor de Integratel (TDP) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL` (ID `406`) |
| **Scope OAuth2** | `fija:habilitacion_presupuestal:settle` |

### Declaración de la Historia de Usuario
* **Como:** Controlador de Planificación / Jefe de Ingeniería TDP / Gestor de Integratel con perfil autorizado (`PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`),
* **Quiero:** Disponer del ícono de herramienta/llave en las filas en estado `GESTIONADO` de la bandeja `/getSolHabiPres` para abrir el modal interactivo `LIQUIDAR SOLICITUD`, ingresar el código del Elemento PEP1 con presupuesto disponible en SAP ERP, confirmar la operación en el pop-up preventivo interactivo, y tras ratificar con `SÍ`, transicionar la solicitud a estado `ATENDIDO`, vincular formalmente la clave PEP1 en el expediente del Itemplan Madre, disparar de manera automática y desatendida la Solicitud de Creación de Orden de Compra ante SAP ERP en estado `PENDIENTE` conservando el importe de la obra, y visualizar el pop-up modal con check verde de éxito (`MSG-FIJ-676`),
* **Para:** Imputar la bolsa financiera oficial al expediente de obra pública macro, automatizar la generación de la Solicitud de Orden de Compra de diseño sin reprocesos manuales, y habilitar la tramitación directa de la OC ante SAP ERP y GETEC.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles autorizados (`112`, `132`, `130`, `149`, `106`). Retorna `HTTP 403 Forbidden` ante perfiles no autorizados. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `406`. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido terminantemente el acceso a la liquidación presupuestal y generación de OC internas bajo política SoD. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría Transaccional:** La liquidación registra de forma inmutable en bitácora el usuario responsable (`usuario_atencion`), marca temporal oficial UTC (`fecha_atencion = NOW()`), código PEP1 y registro en `solicitud_habilitacion_presupuestal_log`. | N/A |
| `RN-FIJ-018` | Transición / Bloqueante | **Asignación Formal de PEP1 en Liquidación:** La liquidación exige que la solicitud se encuentre en estado previo `GESTIONADO`, el ingreso obligatorio de un código PEP1 (`MSG-FIJ-673`), validación de sintaxis canónica de PEP (`MSG-FIJ-674`) y constatación en backend de que el Itemplan Madre no cuente con una Solicitud de OC previa registrada (`MSG-FIJ-675`). Al liquidar, imputa la PEP1 al expediente del Itemplan Madre. | `MSG-FIJ-673`, `MSG-FIJ-674`, `MSG-FIJ-675`, `MSG-FIJ-678` |
| `RN-FIJ-019` | Automatización / Transaccional | **Disparo Automático de Solicitud de Creación de OC:** Al transicionar la solicitud a estado `ATENDIDO`, el sistema genera automáticamente para el Itemplan Madre su Solicitud de Creación de Orden de Compra ante SAP ERP en estado `PENDIENTE`, conservando el importe presupuestal parametrizado en la obra macro. | `MSG-FIJ-676` |
| `RN-FIJ-020` | Calidad de Datos | **Gobierno de Obras Elegibles en Estado Registrado:** La habilitación presupuestal y liquidación aplican exclusivamente a obras madre con viabilidad técnica vigente (`Registrado`), previniendo compromisos financieros sobre proyectos cancelados. | `MSG-FIJ-675` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-673` [Bloqueante]: *"Debe ingresar una PEP1 para liquidar la solicitud presupuestal."*
* `MSG-FIJ-674` [Bloqueante]: *"El formato de la PEP1 esta errado. Debe contener una estructura alfanumérica válida."*
* `MSG-FIJ-675` [Bloqueante]: *"No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."*
* `MSG-FIJ-676` [Éxito]: *"Se liquidó con éxito la solicitud"* (Desplegado en pop-up modal con check verde).
* `MSG-FIJ-678` [Confirmación]: *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Requerido:** `fija:habilitacion_presupuestal:settle`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:settle')")` en el controlador Spring Boot 3.

### 3.2 Contratos REST OpenAPI 3.0

#### 1. Endpoint para Liquidar Solicitud con Asignación de PEP1 (PUT):
```http
PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/liquidar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Request Body DTO (Java 21 Record):
```java
public record LiquidarSolicitudPresupuestalRequestDTO(
    @NotBlank(message = "MSG-FIJ-673")
    @Pattern(
        regexp = "^[A-Za-z0-9]{1,4}(-[A-Za-z0-9]{2,6}){2,5}$",
        message = "MSG-FIJ-674"
    )
    String pep1
) {}
```

#### Response Body DTO (Java 21 Record):
```java
public record SolicitudLiquidadaResponseDTO(
    Long id,
    String codigoSolicitud,
    String itemplanMadre,
    String pep1,
    String estado,
    Long solicitudOcId,
    BigDecimal montoObra,
    String usuarioAtencion,
    LocalDateTime fechaAtencion,
    String mensaje
) {}
```

### 3.3 Modelo de Datos PostgreSQL Aurora Serverless v2

```sql
-- Transición atómica de la solicitud a ATENDIDO
UPDATE solicitud_habilitacion_presupuestal
SET estado = 'ATENDIDO',
    pep1 = :pep1,
    usuario_atencion = :usuario,
    fecha_atencion = NOW(),
    updated_at = NOW()
WHERE id = :id
  AND estado = 'GESTIONADO';

-- Imputación de PEP1 en el expediente macro Itemplan Madre
UPDATE itemplan_madre
SET pep1 = :pep1,
    updated_at = NOW()
WHERE itemplan_madre = :itemplanMadre;

-- Inserción automática de Solicitud de Orden de Compra ante SAP ERP
INSERT INTO solicitud_orden_compra_madre (
    itemplan_madre,
    pep1,
    monto_oc,
    moneda,
    tipo_solicitud,
    origen,
    estado,
    usuario_creacion,
    fecha_creacion
) VALUES (
    :itemplanMadre,
    :pep1,
    :montoObra,
    'PEN',
    'CREACION',
    'HABILITACION_PRESUPUESTAL',
    'PENDIENTE',
    :usuario,
    NOW()
);

-- Registro inmutable de auditoría transaccional
INSERT INTO solicitud_habilitacion_presupuestal_log (
    id_solicitud,
    estado_anterior,
    estado_nuevo,
    usuario,
    accion,
    comentario,
    fecha
) VALUES (
    :id,
    'GESTIONADO',
    'ATENDIDO',
    :usuario,
    'LIQUIDACION_CON_PEP1',
    CONCAT('Asignación de Elemento PEP1: ', :pep1, ' y generación de Solicitud de OC'),
    NOW()
);
```

### 3.4 Evento de Integración en Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.habilitacion-presupuestal-liquidada.v1`
* **Partition Key:** `itemplanMadre`
* **Payload Avro/JSON Schema:**
```json
{
  "eventId": "c7a8b912-3456-4789-abcd-0123456789ab",
  "eventType": "HabilitacionPresupuestalLiquidadaEvent",
  "timestamp": "2026-10-19T22:15:00Z",
  "data": {
    "solicitudId": 1042,
    "codigoSolicitud": "SHP-2026-001042",
    "itemplanMadre": "M-26-10-016",
    "pep1": "P-0000-24-0137-00002",
    "montoObra": 150000.00,
    "solicitudOcId": 5012,
    "estadoSolicitud": "ATENDIDO",
    "estadoSolicitudOc": "PENDIENTE",
    "usuarioAtencion": "JESUS.SALAZAR",
    "fechaAtencion": "2026-10-19T22:15:00Z"
  }
}
```

---

## Sección 4: Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-230 @smoke @happy_path @liquidar
Característica: Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC

  Escenario: Liquidación exitosa con asignación de PEP1 y disparo automático de Solicitud de OC
    Dado que el usuario autenticado con perfil "PLANESTRATEGICA_CONTROLADOR" visualiza en la grilla una solicitud en estado "GESTIONADO" vinculada al Itemplan Madre "M-26-10-016" con monto "150000.00"
    Cuando presiona el ícono de herramienta "icnLiquidar"
    Entonces el sistema abre el diálogo modal "mdlLiquidarSolicitud" mostrando la cabecera "SOLICITUD: SHP-2026-001042"
    Cuando ingresa el código válido "P-0000-24-0137-00002" en el campo "txtPep1"
    Y presiona el botón "btnLiquidar"
    Entonces el sistema despliega el pop-up preventivo "mdlConfirmacionPreventiva" con el mensaje oficial "MSG-FIJ-678": "¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"
    Cuando el usuario presiona el botón "btnConfirmarSi" ("SÍ")
    Entonces el microservicio backend valida que no exista Solicitud de OC previa para el Itemplan Madre
    Y actualiza el estado de la solicitud presupuestal a "ATENDIDO", registrando el usuario y fecha actual de atención
    Y vincula formalmente el código "P-0000-24-0137-00002" en la columna "PEP1" del Itemplan Madre
    Y genera automáticamente para el Itemplan Madre su Solicitud de Creación de Orden de Compra ante SAP ERP en estado "PENDIENTE" conservando el monto "150000.00"
    Y despliega el pop-up modal de éxito "mdlExitoLiquidacion" con check verde mostrando el mensaje oficial "MSG-FIJ-676": "Se liquidó con éxito la solicitud"
    Cuando el usuario presiona el botón "btnOkPopup"
    Entonces el modal se cierra y la grilla principal se refresca exhibiendo la solicitud en estado "ATENDIDO" con su PEP1 asociada

  @negative @validation_pep_vacia
  Escenario: Bloqueo de liquidación por dejar el campo PEP1 vacío
    Dado que el usuario se encuentra en el modal "mdlLiquidarSolicitud" con el campo "txtPep1" en blanco
    Cuando presiona el botón "btnLiquidar"
    Entonces el sistema bloquea el avance al pop-up preventivo
    Y despliega la alerta de error oficial "MSG-FIJ-673": "Debe ingresar una PEP1 para liquidar la solicitud presupuestal."
    Y mantiene el foco en el campo "txtPep1"

  @negative @validation_pep_formato
  Escenario: Bloqueo de liquidación por formato erróneo en el código PEP1
    Dado que el usuario ingresa una cadena con formato inválido como "PEP-INVALIDA-123" en "txtPep1"
    Cuando presiona el botón "btnLiquidar"
    Entonces el componente reactivo detecta la inconsistencia de máscara
    Y despliega la notificación de error oficial "MSG-FIJ-674": "El formato de la PEP1 esta errado. Debe contener una estructura alfanumérica válida."

  @negative @solicitud_oc_existente
  Escenario: Bloqueo de liquidación por detección de Solicitud de OC previa en el Itemplan Madre
    Dado que el usuario confirma la liquidación con una PEP1 válida
    Cuando el microservicio backend verifica las premisas de estado y constata que el Itemplan Madre ya cuenta con una Solicitud de OC previa registrada
    Entonces interrumpe la transacción atómica
    Y emite el mensaje bloqueante oficial "MSG-FIJ-675": "No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."
    Y no altera el estado de la solicitud ni genera una nueva orden de compra

  @alternative @cancel_popup
  Escenario: Cancelación de la liquidación en el pop-up preventivo
    Dado que el usuario ingresó una PEP1 válida y visualiza el pop-up "mdlConfirmacionPreventiva"
    Cuando presiona el botón secundario "btnConfirmarNo" ("NO")
    Entonces el pop-up de confirmación se cierra sin persistir cambios en backend ni en SAP
    Y retorna el foco al modal "mdlLiquidarSolicitud" preservando el código ingresado en "txtPep1"

  @security @forbidden
  Escenario: Bloqueo de liquidación a usuarios de Empresa Colaboradora (EECC)
    Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta enviar una petición de liquidación presupuestal
    Cuando el microservicio intercepta la solicitud HTTP PUT
    Entonces deniega la operación retornando error HTTP 403 Forbidden
```

---

## Sección 5: Matriz de Trazabilidad, Dependencias y Control de Cambios

### 5.1 Matriz de Trazabilidad Funcional y Técnica

| Elemento Funcional | Componente UI | Contrato Técnico / BD | Regla de Negocio / Mensaje |
| :--- | :--- | :--- | :--- |
| Apertura modal liquidación | `icnLiquidar` | `fija:habilitacion_presupuestal:settle` | `RN-GLO-001`, `RN-FIJ-001` |
| Captura y validación PEP1 | `txtPep1` | DTO `pep1` / `@Pattern` | `RN-FIJ-018`, `MSG-FIJ-673`, `MSG-FIJ-674` |
| Confirmación preventiva | `mdlConfirmacionPreventiva` | Diálogo confirmación interactivo | `MSG-FIJ-678` |
| Transición atómica a ATENDIDO | Botón `btnConfirmarSi` | `PUT /.../{id}/liquidar` | `RN-FIJ-002`, `solicitud_habilitacion_presupuestal` |
| Imputación PEP1 a IP Madre | Proceso Backend ACID | `UPDATE itemplan_madre SET pep1 = :pep1` | `RN-FIJ-018` |
| Disparo de Solicitud de OC | Proceso Backend ACID | `INSERT INTO solicitud_orden_compra_madre` | `RN-FIJ-019`, `MSG-FIJ-675` |
| Pop-up modal de éxito | `mdlExitoLiquidacion` | Pop-up con check verde y `btnOkPopup` | `MSG-FIJ-676` |
| Publicación de evento | Productor Kafka MSK | Topic `fija.obras-publicas.habilitacion-presupuestal-liquidada.v1` | Arquitectura EDA / FastData |

### 5.2 Control de Versiones

| Versión | Fecha | Autor | Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI | Arquitecto de Software & Analista CoE | Especificación unificada oficial generada para aprobadores según estándar unificado Docs-as-Code. |
