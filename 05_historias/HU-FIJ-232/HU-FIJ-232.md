---
id: HU-FIJ-232
title: "Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-231
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-017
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

# HU-FIJ-232 — Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-232` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Modales de Inspección de Hijos (`#modalItemplanHijos`) y Dictamen Evaluativo (`#modalVali`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADREVALI` ([bandeja_validacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_validacion_itemplan_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP), Gestor de Ingeniería, Jefe de Ingeniería TDP, Operaciones PEX/HFC |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE` (ID `299`) |
| **Scopes OAuth2** | `fija:validacion_itemplan_madre:evaluate`, `fija:analisis_economico:read` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Desplegar el modal `#modalItemplanHijos` para inspeccionar el listado de obras hijas en estado "Diseño Ejecutado", evaluar de manera independiente y atómica cada frente técnico (**Diseño** y **Operación**) mediante modales interactivos de dictamen con comentario obligatorio y selector de acción (`APROBAR` / `RECHAZAR`), acceder a la auditoría económica mediante el botón `$`, renderizar reactivamente check verde o aspa roja, y en caso de rechazo, mantener visible la obra en `/banIMadreVali`, derivarla a `banIMadreObs` y reactivar automáticamente el lápiz tras la subsanación de la EECC,
* **Para:** Certificar con rigor la ingeniería de detalle y la factibilidad operativa de cada tramo constructivo, gestionar de manera trazable las observaciones técnicas sin desviar la supervisión de la obra macro, y habilitar el circuito de reevaluación tras la subsanación de la contratista.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles autorizados (`130`, `145`, `132`, `151`, `126`, `106`, `149`). De lo contrario, emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `299`. Las contratas colaboradoras (EECC, ID `127`) tienen prohibido terminantemente el acceso a la evaluación técnica o modificación de dictámenes bajo política SoD. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría Transaccional:** Todo dictamen emitido (Aprobar o Rechazar) registra de forma inmutable: usuario evaluador, estampa temporal UTC, frente técnico evaluado, acción y justificación técnica en bitácora de auditoría. | N/A |
| `RN-FIJ-015` | Transición / Bloqueante | **Validación Atómica y Bipartita por Frente Técnico:** Todo Itemplan hijo debe ser evaluado y aprobado de forma independiente en dos frentes obligatorios: **Diseño** y **Operación**. Ambos deben lucir check verde para considerar apto al hijo. En el modal de dictamen es mandatorio ingresar comentario (`MSG-FIJ-682`) y seleccionar acción (`MSG-FIJ-683`). | `MSG-FIJ-682`, `MSG-FIJ-683`, `MSG-FIJ-684` |
| `RN-FIJ-016` | Lógica de Negocio / Derivación | **Persistencia en Bandeja ante Rechazos y Derivación a Observación:** El dictamen de `RECHAZAR` en Diseño, en Operación o en ambos frentes no retira el ItemPlan Madre de `/banIMadreVali`; renderiza aspa roja (X) en el modal y deriva automáticamente el expediente a `banIMadreObs` (`MSG-FIJ-687`). | `MSG-FIJ-687` |
| `RN-FIJ-017` | Ciclo de Vida / Reactivación | **Reactivación de Lápiz tras Subsanación de la EECC:** Cuando la EECC registra la subsanación de las observaciones en `banIMadreObs`, el sistema rehabilita automáticamente el ícono de lápiz en `/banIMadreVali` para que el Gestor TDP ejecute la reevaluación técnica. | N/A |
| `RN-FIJ-020` | Permiso / Consulta | **Acceso Restringido a la Auditoría Económica:** La funcionalidad del botón `$` en el modal de hijos está condicionada a la posesión del permiso *"Analisis Economico"`, permitiendo auditar partidas MO/MAT por estación en `/getAnalisisEconomico`. | `MSG-FIJ-692` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-682` [Bloqueante]: *"Ingrese comentario"*
* `MSG-FIJ-683` [Bloqueante]: *"Selecione accion"*
* `MSG-FIJ-684` [Éxito]: *"Se valido correctamente"*
* `MSG-FIJ-687` [Informativo]: *"ItemPlan derivado a Bandeja de Observación por rechazo técnico"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Evaluación:** `fija:validacion_itemplan_madre:evaluate`
* **Scope Análisis Económico:** `fija:analisis_economico:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:validacion_itemplan_madre:evaluate')")` en el controlador REST.

### 3.2 Contratos REST OpenAPI 3.0

#### 1. Endpoint para Listar Hijos del Itemplan Madre (GET):
```http
GET /api/v1/obras-publicas/validacion-itemplan-madre/{itemplanMadre}/hijos
Authorization: Bearer <JWT>
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Response Body DTO (Java 21 Record):
```java
public record ItemplanHijoDetalleDTO(
    String itemplanHijo,
    String proyecto,
    String subProyecto,
    String eecc,
    String estado,
    BigDecimal costoMateriales,
    BigDecimal costoManoObra,
    EstadoFrente estadoDiseno,     // PENDIENTE, APROBADO, RECHAZADO
    EstadoFrente estadoOperacion   // PENDIENTE, APROBADO, RECHAZADO
) {}

public record ItemplanHijosResumenDTO(
    String itemplanMadre,
    List<ItemplanHijoDetalleDTO> hijos,
    BigDecimal totalMateriales,
    BigDecimal totalManoObra
) {}
```

#### 2. Endpoint para Emitir Dictamen Técnico por Frente (POST):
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
    @NotNull FrenteEvaluacion frente, // DISENO, OPERACION
    @NotNull AccionDictamen accion,   // APROBAR, RECHAZAR
    @NotBlank(message = "MSG-FIJ-682")
    @Size(min = 5, max = 1000, message = "El comentario debe tener entre 5 y 1000 caracteres")
    String comentario
) {}
```

#### Response Body DTO (Java 21 Record):
```java
public record DictamenEvaluacionResponseDTO(
    String itemplanMadre,
    String itemplanHijo,
    String frente,
    String accion,
    String estadoDiseno,
    String estadoOperacion,
    boolean derivadoObservacion,
    String mensaje
) {}
```

### 3.3 Modelo de Datos PostgreSQL Aurora Serverless v2

```sql
-- Registro del dictamen técnico sobre el tramo hijo
INSERT INTO itemplan_hijo_validacion_frente (
    itemplan_madre,
    itemplan_hijo,
    frente,
    accion,
    comentario,
    usuario_evaluador,
    fecha_evaluacion
) VALUES (
    :itemplanMadre,
    :itemplanHijo,
    :frente,
    :accion,
    :comentario,
    :usuario,
    NOW()
);

-- Actualización del estado del frente en la entidad del hijo
UPDATE itemplan_hijo
SET estado_validacion_diseno = CASE WHEN :frente = 'DISENO' THEN :accion ELSE estado_validacion_diseno END,
    estado_validacion_operacion = CASE WHEN :frente = 'OPERACION' THEN :accion ELSE estado_validacion_operacion END,
    updated_at = NOW()
WHERE itemplan = :itemplanHijo;

-- Derivación automática a la bandeja de observaciones en caso de RECHAZAR (RN-FIJ-016)
INSERT INTO itemplan_observacion (
    itemplan_madre,
    itemplan_hijo,
    frente,
    motivo_rechazo,
    estado_observacion,
    usuario_creacion,
    fecha_creacion
) 
SELECT 
    :itemplanMadre,
    :itemplanHijo,
    :frente,
    :comentario,
    'PENDIENTE_SUBSANACION',
    :usuario,
    NOW()
WHERE :accion = 'RECHAZAR';
```

### 3.4 Eventos de Dominio en Apache Kafka (AWS MSK)
* **Topic de Dictamen:** `fija.obras-publicas.dictamen-evaluacion-hijo.v1`
* **Topic de Subsanación (Consumer para reactivar lápiz):** `fija.obras-publicas.observacion-subsanada.v1`
* **Partition Key:** `itemplanHijo`
* **Payload JSON:**
```json
{
  "eventId": "b8a9c0d1-1234-5678-9abc-def012345678",
  "eventType": "DictamenEvaluacionEmitidoEvent",
  "timestamp": "2026-10-19T22:45:00Z",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "itemplanHijo": "26-10016-001",
    "frente": "DISENO",
    "accion": "APROBAR",
    "comentario": "Ingeniería de detalle conforme",
    "usuarioEvaluador": "JESUS.SALAZAR",
    "derivadoObservacion": false
  }
}
```

---

## Sección 4: Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-232 @smoke @happy_path @aprobar
Característica: Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones

  Escenario: Dictamen aprobatorio exitoso en el frente de Diseño de un Itemplan hijo
    Dado que el Gestor de Integratel se encuentra en el modal "mdlItemplanHijos" visualizando un hijo en estado "Diseño Ejecutado"
    Cuando presiona el ícono de lápiz "icnEditarDiseno" en la columna "DISEÑO"
    Entonces se abre el diálogo modal "mdlDictamen" con el título "VALIDACIÓN DE DISEÑO"
    Cuando selecciona la acción "APROBAR" en "cboAccion" e ingresa el comentario "Ingeniería de detalle conforme con especificaciones técnicas" en "txtComentario"
    Y presiona el botón "btnAceptarDictamen"
    Entonces el microservicio backend persiste el dictamen aprobatorio en base de datos
    Y despliega la notificación toast oficial "MSG-FIJ-684": "Se valido correctamente"
    Y cierra el diálogo "mdlDictamen"
    Y la columna "DISEÑO" de ese hijo reemplaza el lápiz por un check de color verde ("icnCheckDiseno")

  @happy_path @rechazar
  Escenario: Dictamen de rechazo, derivación automática a observaciones y permanencia en bandeja
    Dado que el Gestor presiona el lápiz de "OPERACIÓN" de un Itemplan hijo
    Cuando selecciona la acción "RECHAZAR" en "cboAccion" e ingresa el sustento "No cumple con permisos de cruce de calzada en ATU"
    Y presiona el botón "btnAceptarDictamen"
    Entonces el sistema persiste el rechazo y deriva automáticamente el ItemPlan Madre a "banIMadreObs"
    Y despliega la notificación informativa oficial "MSG-FIJ-687": "ItemPlan derivado a Bandeja de Observación por rechazo técnico"
    Y la columna "OPERACIÓN" del modal reemplaza el lápiz por una marca de aspa roja X ("icnAspaOperacion")
    Y el ItemPlan Madre permanece listado y visible en la bandeja principal "/banIMadreVali"

  @happy_path @reactivacion_lapiz
  Escenario: Reactivación automática del lápiz tras subsanación de la EECC en observaciones
    Dado que un frente técnico de un Itemplan hijo registra un aspa roja X por rechazo previo
    Cuando la Empresa Colaboradora (EECC) completa y registra la subsanación técnica en "banIMadreObs"
    Entonces el sistema reactiva automáticamente el ícono de lápiz en el frente observado en "/banIMadreVali"
    Y el Gestor TDP puede hacer clic nuevamente sobre el lápiz para emitir una nueva reevaluación

  @negative @validation_comentario
  Escenario: Bloqueo de dictamen por omisión del comentario técnico obligatorio
    Dado que el Gestor se encuentra en el modal "mdlDictamen", selecciona "APROBAR" pero deja el campo "txtComentario" vacío
    Cuando presiona el botón "btnAceptarDictamen"
    Entonces el sistema bloquea el guardado
    Y despliega la alerta de advertencia oficial "MSG-FIJ-682": "Ingrese comentario"

  @negative @validation_accion
  Escenario: Bloqueo de dictamen por no seleccionar acción evaluativa
    Dado que el Gestor ingresó un comentario pero mantuvo el selector "cboAccion" sin opción elegida
    Cuando presiona el botón "btnAceptarDictamen"
    Entonces el sistema bloquea la transacción
    Y despliega la alerta de advertencia oficial "MSG-FIJ-683": "Selecione accion"

  @happy_path @analisis_economico
  Escenario: Acceso a la auditoría económica de partidas mediante el botón "$"
    Dado que el usuario posee el permiso "Analisis Economico" y visualiza la grilla de hijos
    Cuando presiona el botón "btnAnalisisEconomico" ("$") en la fila de un hijo
    Entonces el sistema captura el código del Itemplan hijo y abre la vista "/getAnalisisEconomico?itemplan=[codigo]" para auditar el desglose de partidas
```

---

## Sección 5: Matriz de Trazabilidad, Dependencias y Control de Cambios

### 5.1 Matriz de Trazabilidad Funcional y Técnica

| Elemento Funcional | Componente UI | Contrato Técnico / BD | Regla de Negocio / Mensaje |
| :--- | :--- | :--- | :--- |
| Apertura modal hijos | `icnVerHijos` | `GET /.../{itemplanMadre}/hijos` | `RN-GLO-001`, `RN-FIJ-001` |
| Apertura modal dictamen | Lápiz en Diseño / Operación | Apertura `#modalVali` | `RN-FIJ-015` |
| Captura de dictamen | `cboAccion` y `txtComentario` | DTO `EvaluarFrenteHijoRequestDTO` | `MSG-FIJ-682`, `MSG-FIJ-683` |
| Guardado de dictamen | `btnAceptarDictamen` | `POST /.../evaluar` | `RN-FIJ-002`, `MSG-FIJ-684` |
| Check verde (Aprobado) | `icnCheckDiseno` / `icnCheckOperacion` | `accion = 'APROBAR'` | `RN-FIJ-015` |
| Aspa roja (Rechazado) | `icnAspaDiseno` / `icnAspaOperacion` | `accion = 'RECHAZAR'` | `RN-FIJ-016`, `MSG-FIJ-687` |
| Derivación a observaciones | Backend / `itemplan_observacion` | `banIMadreObs` | `RN-FIJ-016` |
| Reactivación de lápiz | Evento Kafka / SSE | `fija.obras-publicas.observacion-subsanada.v1` | `RN-FIJ-017` |
| Auditoría económica `$` | `btnAnalisisEconomico` | Scope `fija:analisis_economico:read` | `RN-FIJ-020` |

### 5.2 Control de Versiones

| Versión | Fecha | Autor | Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI | Arquitecto de Software & Analista CoE | Especificación unificada oficial generada para aprobadores según estándar unificado Docs-as-Code. |
