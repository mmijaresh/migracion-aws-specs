---
id: HU-FIJ-235
title: "Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-234
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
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

# HU-FIJ-235 — Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`) y Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS` en modalidad solo lectura).
* **Quiero:** Disponer de modales especializados de auditoría e inspección técnica accesibles desde la columna de acciones de la bandeja `/getConsultaItemMadre` (Detalle de Itemplan Hijos con sumatoria de costos y acceso al Análisis Económico, Log de Solicitudes OC con detalle de quiebres, y Log de Movimientos con trazabilidad de transiciones y las 4 firmas digitales de certificación), así como ejecutar la cancelación controlada de un ItemPlan Madre sujeta a un doble candado operativo (100% de hijos cancelados y sin órdenes de compra activas fuera de quiebre), registrando obligatoriamente motivo y comentario de sustento.
* **Para:** Garantizar la transparencia 360° en la ejecución financiera y técnica de las obras macro, previniendo cancelaciones indebidas que generen descuadres contables o compromisos contractuales desatendidos ante SAP ERP.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANIMADRECON` ([consulta_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md)), Capacidad 2: Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada.
* **Dentro del Alcance:**
  * Modal `mdlDetalleItemplanHijos`: Grilla de 8 columnas de obras hijas, fila de totales acumulados (`RN-FIJ-015`) y botón de acceso a Análisis Económico (`$`, Permiso DB 449).
  * Modal `mdlLogSolicitudOc`: Auditoría de órdenes de compra con tipos 1 (Creación), 2 (Edición), 3 (Certificación), 4 (Anulación) y desglose de causales de quiebre.
  * Modal `mdlLogMovimientos`: Auditoría de cambios de estado (`tabLogOp`) y matriz universal de 4 firmas digitales (`tabLogFirmas`).
  * Modal `mdlReportesItemplanHijo`: Carga de archivos Excel (.xls, .xlsx) con límite de 40 MB (`RN-FIJ-019`) y descarga de desglose de montos.
  * Validación preventiva de doble candado de cancelación (`RN-FIJ-020`): bloqueo si hay hijos activos (`MSG-FIJ-694`) o solicitudes OC en trámite (`MSG-FIJ-693`).
  * Modal `mdlCancelarItemplanMadre`: Captura de motivo del catálogo maestro y comentario obligatorio (`MSG-FIJ-695`).
  * Persistencia atómica de la cancelación, emisión de anulación Tipo 4 a SAP ERP si correspondía, publicación de evento Kafka y actualización reactiva de la fila a estado `CANCELADO` (mostrando solo 4 botones).
* **Fuera del Alcance:**
  * Búsqueda masiva y renderizado de la grilla principal (cubierto en `HU-FIJ-234`).
  * Sub-Módulo de convenios y facturación `/getGestionObraPublica` (cubierto en `HU-FIJ-236`).
  * Ejecución de las firmas digitales de certificación en campo.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Toda apertura de modales de auditoría o ejecución de cancelación requiere token JWT válido. La cancelación exige scope `fija:consulta_itemplan_madre:cancel`. La navegación a Análisis Económico exige scope `fija:analisis_economico:read` (Permiso 449). | Seguridad | `MSG-FIJ-691` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda cancelación genera un registro inmutable en bitácora de auditoría con `user_id`, marca temporal `UTC-5`, IP, motivo y comentario. | Auditoría | — |
| `RN-FIJ-001` | Control de Acceso RBAC y Segregación SoD | La Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS`) tiene prohibida la cancelación de obras y carece de acceso a Análisis Económico. | Gobernanza / SoD | `MSG-FIJ-692` |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Las bitácoras `Log OP`, `Log Firmas` y `Log OC` son de solo lectura y preservan la secuencia histórica sin sobreescritura. | Trazabilidad | — |
| `RN-FIJ-015` | Validación Atómica de Itemplan Hijos en Grilla | La grilla del modal de hijos calcula la sumatoria acumulada de costos de materiales y mano de obra a partir de las partidas ejecutadas. | Integridad Financiera | — |
| `RN-FIJ-019` | Integridad Documental de Archivos en 40 MB | Todo archivo Excel de reporte cargado en `fupReporteExcelHijos` debe tener un tamaño inferior o igual a **40 MB**. Si se supera, se bloquea la carga. | Control Documental | `MSG-FIJ-699` |
| `RN-FIJ-020` | Doble Candado de Cancelación de Obra Madre | No se permite la cancelación de un ItemPlan Madre si: (a) existen obras hijas en estado diferente a `Cancelado`, o (b) existen solicitudes de Orden de Compra activas en SAP que no estén en estado de quiebre. | Control Bloqueante | `MSG-FIJ-693` / `MSG-FIJ-694` |

### Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-693`: *"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."*
* `MSG-FIJ-694`: *"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"*
* `MSG-FIJ-695`: *"Debe seleccionar un motivo e ingresar un comentario para cancelar el ItemPlan Madre."*
* `MSG-FIJ-696`: *"El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."*
* `MSG-FIJ-699`: *"El archivo adjunto excede el límite máximo permitido de 40 MB."*

---

## 3. Especificación Técnica

### 3.1 Seguridad, Roles y Scopes JWT
* **Scope Cancelación:** `fija:consulta_itemplan_madre:cancel` (Permiso DB Base 292).
* **Scope Análisis Económico:** `fija:analisis_economico:read` (Permiso DB 449).
* **Perfiles con Cancelación Autorizada:** `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID 130), `TERRITORIO_INGENIERIA_GESTOR` (ID 145), `TERRITORIO_INGENIERIA_SOPORTE` (ID 126), `DESPLIEGUE_SOPORTE` (ID 106), `TI_SOPORTE` (ID 149).
* **Perfil Restringido (SoD):** `TERRITORIO_INGENIERIA_CONTRATAS` (ID 127, solo lectura sobre sus obras asignadas).

### 3.2 Contratos de Servicio OpenAPI (Spring Boot 3 / Java 21)

#### A. Validación Previa de Cancelación (Pre-Flight Check)
* **Endpoint:** `GET /api/v1/obras-publicas/itemplan-madre/{id}/validar-cancelacion`
* **PreAuthorize:** `hasAuthority('fija:consulta_itemplan_madre:cancel')`
* **Response 200 OK (Elegible):**
```json
{
  "itemplanMadre": "M-26-08-067",
  "elegibleCancelacion": true,
  "hijosTotal": 3,
  "hijosCancelados": 3,
  "solicitudesOcActivas": 0,
  "requiereAnulacionSap": true
}
```
* **Response 409 Conflict (Hijos Activos - `RN-FIJ-020`):**
```json
{
  "code": "MSG-FIJ-694",
  "message": "No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!",
  "detalles": { "hijosActivos": ["26-00123-01"] }
}
```
* **Response 409 Conflict (OC Activa - `RN-FIJ-020`):**
```json
{
  "code": "MSG-FIJ-693",
  "message": "No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención.",
  "detalles": { "solicitudOcId": "SOL-2026-00451", "estado": "PENDIENTE" }
}
```

#### B. Cancelación Transaccional
* **Endpoint:** `POST /api/v1/obras-publicas/itemplan-madre/{id}/cancelar`
* **PreAuthorize:** `hasAuthority('fija:consulta_itemplan_madre:cancel')`
* **Request Body:**
```json
{
  "idMotivo": 12,
  "comentario": "Se cancela obra por modificación de traza municipal y desistimiento de la entidad"
}
```
* **Response 200 OK:**
```json
{
  "itemplanMadre": "M-26-08-067",
  "estado": "CANCELADO",
  "anulacionOcGenerada": true,
  "codigoSolicitudAnulacion": "SOL-ANUL-2026-0089",
  "code": "MSG-FIJ-696",
  "message": "El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."
}
```

#### C. Endpoints de Consulta de Auditoría
* `GET /api/v1/obras-publicas/itemplan-madre/{id}/hijos`: Lista de obras hijas con cálculo de partidas MO/MAT.
* `GET /api/v1/obras-publicas/itemplan-madre/{id}/log-oc`: Historial de solicitudes OC y causales de quiebre.
* `GET /api/v1/obras-publicas/itemplan-madre/{id}/log-movimientos`: Trazabilidad de estados y matriz de 4 firmas digitales.

### 3.3 Evento Asíncrono Kafka MSK
* **Topic:** `fija.obras-publicas.itemplan-madre-cancelado.v1`
* **Key:** `itemplanMadre`
* **Payload:**
```json
{
  "eventId": "evt-b8f2c3a1-2026-1019-001",
  "eventType": "ITEMPLAN_MADRE_CANCELADO",
  "timestamp": "2026-10-19T23:25:00Z",
  "itemplanMadre": "M-26-08-067",
  "usuario": "JP_GESTOR",
  "idMotivo": 12,
  "motivo": "Desistimiento de Entidad Pública",
  "comentario": "Se cancela obra por modificación de traza municipal",
  "solicitudAnulacionOc": "SOL-ANUL-2026-0089"
}
```

---

## 4. Criterios de Aceptación (BDD Gherkin)

```gherkin
@HU-FIJ-235 @smoke @happy_path
Escenario: Cancelación exitosa de ItemPlan Madre con hijos cancelados y sin OC activa
  Dado que el usuario "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" con scope "fija:consulta_itemplan_madre:cancel" visualiza una obra en estado "Registrado"
  Y la totalidad de sus Itemplans hijos asociados se encuentran en estado "Cancelado"
  Y no registra solicitudes de Orden de Compra activas fuera de quiebre
  Cuando hace clic en el ícono de cancelar y se abre el modal "mdlCancelarItemplanMadre"
  Y selecciona el motivo "Desistimiento de Entidad Pública" en "cboMotivoCancelacion"
  Y redacta "Se cancela obra por cambio de traza municipal" en "txtComentarioCancelacion"
  Y confirma presionando "btnConfirmarCancelacion"
  Entonces el sistema actualiza el estado de la obra madre a "CANCELADO"
  Y tramita la anulación de la OC en SAP ERP si existía orden aprobada
  Y muestra la notificación oficial "MSG-FIJ-696": "El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."
  Y la grilla conmuta la fila a estado CANCELADO mostrando ÚNICAMENTE 4 botones de auditoría

@HU-FIJ-235 @negative @business_rule
Escenario: Bloqueo de cancelación por presencia de Itemplan hijos activos
  Dado que el usuario intenta cancelar un ItemPlan Madre en estado "Registrado"
  Y la obra madre registra al menos un Itemplan hijo en estado "En Obra" o diferente a "Cancelado"
  Cuando hace clic en el ícono de cancelación
  Entonces el sistema bloquea inmediatamente la apertura del modal de cancelación
  Y despliega la alerta bloqueante "MSG-FIJ-694": "No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"
  Y mantiene la obra madre en su estado operativo actual

@HU-FIJ-235 @negative @business_rule
Escenario: Bloqueo de cancelación por solicitudes de OC pendientes de atención
  Dado que el usuario intenta cancelar un ItemPlan Madre cuyos hijos están cancelados
  Pero registra una solicitud de Orden de Compra activa en estado de trámite fuera de quiebre
  Cuando intenta ejecutar la acción de cancelación
  Entonces el sistema rechaza la operación de forma bloqueante
  Y emite el mensaje oficial "MSG-FIJ-693": "No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."
  Y no modifica los registros en base de datos

@HU-FIJ-235 @alternative @inspection
Escenario: Inspección de Itemplans Hijos y acceso a Análisis Económico
  Dado que el usuario presiona el ícono "icnVerHijos" en una obra consultada
  Cuando se despliega el modal "mdlDetalleItemplanHijos"
  Entonces el sistema renderiza la grilla de obras hijas con costos de materiales, mano de obra y fila de totales acumulados
  Y si el usuario posee el permiso "449" y hace clic en el botón con ícono "$", navega exitosamente a la vista "/getAnalisisEconomico"
  Y si carece de dicho permiso, el sistema bloquea la acción emitiendo "MSG-FIJ-692"
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Atomicidad Transaccional:** La actualización del estado de la obra a `CANCELADO`, el registro de auditoría y la generación de la solicitud de anulación de OC en SAP se ejecutan bajo `@Transactional` de Spring.
* **Seguridad y SoD:** Bloqueo absoluto de cancelación para personal de contratistas externas (`TERRITORIO_INGENIERIA_CONTRATAS`).
* **Integridad Documental:** Validación estricta del peso de archivos adjuntos ($\le 40\text{ MB}$, `RN-FIJ-019`).
* **Rendimiento:** Validación de doble candado de cancelación resuelta en menos de 250 ms.

### 5.2 Definition of Ready (DoR)
- [x] Flujo de negocio homologado en `02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md`.
- [x] Reglas de negocio identificadas y catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-019`, `RN-FIJ-020`).
- [x] Contratos REST OpenAPI y DTOs definidos sin endpoints legacy `php`.
- [x] Criterios BDD Gherkin estructurados en escenarios positivos, negativos y de segregación.

### 5.3 Definition of Done (DoD)
- [ ] Modales Angular 18+ implementados con `MatDialog` y Reactive Forms.
- [ ] Endpoints Spring Boot 3 probados con cobertura unitaria $\ge 85\%$.
- [ ] Verificación de doble candado probada con casos de hijos activos y solicitudes OC pendientes.
- [ ] Generación de evento Kafka MSK y solicitud de anulación SAP validada en ambiente integrado.
- [ ] Aprobación de QA y Product Owner en entorno Staging.
