---
id: HU-FIJ-233
title: "Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-231
  - HU-FIJ-232
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatDialog / Angular Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-233 — Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-233` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Orquestador de Cierre de Validación y Solicitudes de Orden de Compra (`/banIMadreVali`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADREVALI` ([bandeja_validacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP), Gestor de Ingeniería, Jefe de Ingeniería TDP |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE` (ID `299`) |
| **Scope OAuth2** | `fija:validacion_itemplan_madre:evaluate` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Que al emitir el dictamen aprobatorio sobre el último frente técnico pendiente que completa el 100% de aprobación bipartita (check verde en Diseño y en Operación para la totalidad de hijos vinculados), el sistema ejecute de forma automática el cierre de validación técnica, retire el ItemPlan Madre de `/banIMadreVali`, promueva los hijos a estado `Validado`, y orqueste de manera dual y desatendida la creación de dos Solicitudes de Orden de Compra ante SAP ERP (`EDICION OC` en estado `PENDIENTE` y `CERTIFICACION OC` en estado `EN ESPERA ACTA`), desplegando el pop-up modal con check verde de éxito (`MSG-FIJ-688`),
* **Para:** Concluir fehacientemente la fase de certificación técnica de ingeniería y gatillar sin demoras operativas ni errores manuales los requerimientos contractuales ante SAP ERP para la ejecución de la obra pública.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles autorizados (`130`, `145`, `132`, `151`, `126`, `106`, `149`). De lo contrario, emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `299`. Las contratas colaboradoras (EECC, ID `127`) tienen prohibido terminantemente el acceso al cierre técnico o emisión de órdenes de compra internas bajo política SoD. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría Transaccional:** El cierre registra de forma inmutable en bitácora el usuario validador, estampa de tiempo UTC y los IDs oficiales de las solicitudes de OC generadas. | N/A |
| `RN-FIJ-018` | Cierre Técnico / Estado | **Condición de Cierre de Validación y Desaparición de Grilla:** El ItemPlan Madre desaparece de `/banIMadreVali` únicamente cuando el 100% de sus Itemplan hijos cuentan con dictamen favorable (`APROBAR` con check verde) tanto en Diseño como en Operación. En ese instante, los hijos pasan a estado `Validado`. | `MSG-FIJ-688` |
| `RN-FIJ-019` | Automatización / Transaccional | **Disparo Automático Dual de Solicitudes OC ante SAP ERP:** Al completarse la validación total del ItemPlan Madre, el sistema genera de forma atómica y obligatoria dos solicitudes de Órdenes de Compra vinculadas: (1) Solicitud de `EDICION OC` en estado `PENDIENTE`, y (2) Solicitud de `CERTIFICACION OC` en estado `EN ESPERA ACTA`. | `MSG-FIJ-688` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-684` [Éxito Individual]: *"Se valido correctamente"* (Emitido cuando aún restan frentes por aprobar).
* `MSG-FIJ-688` [Éxito Cierre Total]: *"Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"* (Desplegado en pop-up modal con check verde).
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Requerido:** `fija:validacion_itemplan_madre:evaluate`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:evaluate')")` en el controlador Spring Boot 3.

### 3.2 Contrato REST OpenAPI 3.0 (Cierre y Disparo Dual de OC)

```http
POST /api/v1/obras-publicas/validacion-itemplan-madre/evaluar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Request Body DTO (Java 21 Record):
```java
public record EvaluarFrenteHijoRequestDTO(
    @NotBlank String itemplanMadre,
    @NotBlank String itemplanHijo,
    @NotNull FrenteEvaluacion frente,
    @NotNull AccionDictamen accion,
    @NotBlank(message = "MSG-FIJ-682")
    @Size(min = 5, max = 1000)
    String comentario
) {}
```

#### Response Body DTO con Cierre de Validación (Java 21 Record):
```java
public record DictamenEvaluacionResponseDTO(
    String itemplanMadre,
    String itemplanHijo,
    String frente,
    String accion,
    String estadoDiseno,
    String estadoOperacion,
    boolean derivadoObservacion,
    boolean flgValidacionCompleta,
    Long idSolicitudEdicionOc,
    Long idSolicitudCertificacionOc,
    String mensaje
) {}
```

### 3.3 Transaccionalidad ACID en PostgreSQL Aurora Serverless v2

```sql
-- 1. Verificación del estado de aprobación del 100% de hijos de la obra madre
SELECT 
    COUNT(*) AS total_hijos,
    COUNT(CASE WHEN estado_validacion_diseno = 'APROBADO' AND estado_validacion_operacion = 'APROBADO' THEN 1 END) AS hijos_aprobados
FROM itemplan_hijo
WHERE itemplan_madre = :itemplanMadre;

-- 2. Si total_hijos == hijos_aprobados: Promoción de los tramos hijos a 'Validado'
UPDATE itemplan_hijo
SET estado = 'Validado',
    updated_at = NOW()
WHERE itemplan_madre = :itemplanMadre;

-- 3. Actualización de la obra madre cerrando la etapa de validación técnica
UPDATE itemplan_madre
SET estado_validacion_tecnica = 'VALIDADO',
    fecha_cierre_validacion = NOW(),
    usuario_cierre_validacion = :usuario,
    updated_at = NOW()
WHERE itemplan_madre = :itemplanMadre;

-- 4. Inserción atómica dual de Solicitudes de Orden de Compra ante SAP ERP (RN-FIJ-019)
-- 4.1 Solicitud de EDICION OC en estado PENDIENTE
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
    :montoPresupuestal,
    'PEN',
    'EDICION_OC',
    'VALIDACION_TECNICA',
    'PENDIENTE',
    :usuario,
    NOW()
);

-- 4.2 Solicitud de CERTIFICACION OC en estado EN ESPERA ACTA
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
    :montoPresupuestal,
    'PEN',
    'CERTIFICACION_OC',
    'VALIDACION_TECNICA',
    'EN ESPERA ACTA',
    :usuario,
    NOW()
);

-- 5. Registro inmutable en bitácora de auditoría
INSERT INTO itemplan_madre_validacion_log (
    itemplan_madre,
    accion,
    usuario,
    comentario,
    fecha
) VALUES (
    :itemplanMadre,
    'CIERRE_VALIDACION_TECNICA_DUAL_OC',
    :usuario,
    CONCAT('Validación técnica completada al 100%. Generadas solicitudes de Edición OC y Certificación OC.'),
    NOW()
);
```

### 3.4 Eventos de Dominio en Apache Kafka (AWS MSK)
* **Topic de Cierre:** `fija.obras-publicas.validacion-itemplan-madre-completada.v1`
* **Topic de Integración SAP:** `fija.obras-publicas.solicitud-orden-compra-emitida.v1`
* **Partition Key:** `itemplanMadre`
* **Payload JSON:**
```json
{
  "eventId": "f1a2b3c4-5678-90ab-cdef-1234567890ab",
  "eventType": "ValidacionItemplanMadreCompletadaEvent",
  "timestamp": "2026-10-19T22:50:00Z",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "totalHijosValidados": 3,
    "solicitudEdicionOcId": 7001,
    "estadoEdicionOc": "PENDIENTE",
    "solicitudCertificacionOcId": 7002,
    "estadoCertificacionOc": "EN ESPERA ACTA",
    "usuarioCierre": "JESUS.SALAZAR",
    "fechaCierre": "2026-10-19T22:50:00Z"
  }
}
```

---

## Sección 4: Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-233 @smoke @happy_path @cierre_total
Característica: Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC

  Escenario: Cierre técnico exitoso del ItemPlan Madre con generación dual de solicitudes OC ante SAP ERP
    Dado que todos los Itemplan hijos vinculados al ItemPlan Madre "M-26-10-016" cuentan con check verde en DISEÑO y en OPERACIÓN salvo el frente de Operación del último hijo
    Cuando el Gestor de Integratel emite el dictamen "APROBAR" con comentario válido sobre el último frente pendiente
    Y presiona el botón "btnAceptarDictamen"
    Entonces el microservicio backend valida atómicamente el cumplimiento del 100% de aprobación bipartita
    Y promueve el estado de diseño de todos los Itemplan hijos a "Validado"
    Y genera automáticamente para el ItemPlan Madre la Solicitud de EDICION OC en estado "PENDIENTE" ante SAP ERP
    Y genera automáticamente para el ItemPlan Madre la Solicitud de CERTIFICACION OC en estado "EN ESPERA ACTA" ante SAP ERP
    Y despliega el pop-up modal interactivo "mdlExitoCierreValidacion" con check verde mostrando el mensaje oficial "MSG-FIJ-688": "Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"
    Cuando el usuario presiona el botón "btnOkCierre"
    Entonces se cierran todos los modales y el ItemPlan Madre "M-26-10-016" desaparece automáticamente de la grilla principal "/banIMadreVali"

  @happy_path @aprobacion_parcial
  Escenario: Aprobación parcial sin cierre cuando restan frentes pendientes
    Dado que un ItemPlan Madre posee 3 hijos y solo se aprueban los frentes del primer hijo
    Cuando el Gestor confirma el dictamen aprobatorio
    Entonces el sistema emite la notificación "MSG-FIJ-684": "Se valido correctamente"
    Y la columna evaluada muestra el check verde
    Y el ItemPlan Madre permanece listado y visible en la bandeja "/banIMadreVali" a la espera de la evaluación de los restantes frentes

  @security @forbidden
  Escenario: Bloqueo de acceso y cierre a perfiles no autorizados
    Dado que un usuario sin el scope "fija:validacion_itemplan_madre:evaluate" intenta enviar una confirmación de evaluación
    Cuando el microservicio backend intercepta la solicitud
    Entonces deniega la operación con error HTTP 403 Forbidden y no altera los estados de validación ni genera solicitudes de OC
```

---

## Sección 5: Matriz de Trazabilidad, Dependencias y Control de Cambios

### 5.1 Matriz de Trazabilidad Funcional y Técnica

| Elemento Funcional | Componente UI | Contrato Técnico / BD | Regla de Negocio / Mensaje |
| :--- | :--- | :--- | :--- |
| Evaluación del último frente | `btnAceptarDictamen` | `POST /.../evaluar` | `RN-FIJ-015`, `MSG-FIJ-684` |
| Verificación del 100% bipartito | Proceso ACID en Backend | `COUNT(*) == hijos_aprobados` | `RN-FIJ-018` |
| Promoción a estado `Validado` | Entidad `itemplan_hijo` | `UPDATE itemplan_hijo SET estado = 'Validado'` | `RN-FIJ-018` |
| Solicitud EDICION OC | `solicitud_orden_compra_madre` | `tipo = 'EDICION_OC'`, `estado = 'PENDIENTE'` | `RN-FIJ-019` |
| Solicitud CERTIFICACION OC | `solicitud_orden_compra_madre` | `tipo = 'CERTIFICACION_OC'`, `estado = 'EN ESPERA ACTA'` | `RN-FIJ-019` |
| Pop-up modal de éxito | `mdlExitoCierreValidacion` | Pop-up modal con check verde | `MSG-FIJ-688` |
| Retiro de la obra en bandeja | Botón `btnOkCierre` | Refresco reactivo en `/banIMadreVali` | `RN-FIJ-018` |
| Publicación de eventos | Productor Kafka MSK | Topics de cierre y emisión dual OC | Arquitectura EDA / FastData |

### 5.2 Control de Versiones

| Versión | Fecha | Autor | Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI | Arquitecto de Software & Analista CoE | Especificación unificada oficial generada para aprobadores según estándar unificado Docs-as-Code. |
