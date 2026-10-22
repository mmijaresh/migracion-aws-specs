---
id: HU-FIJ-222
title: "Consulta y Filtrado de ItemPlan Madre Observados"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-015
  - RN-FIJ-016
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / Angular Material)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  object_storage: "AWS S3"
last_updated: 2026-10-20
---

# HU-FIJ-222 — Consulta y Filtrado de ItemPlan Madre Observados

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-222` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Bandeja de Observación de ItemPlan Madre (`/banIMadreObs`) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADREOBS` ([bandeja_observacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md)) |
| **Actores Principales** | Empresa Colaboradora (EECC) / Gestor de Integratel (TDP) |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE` (ID `300`) |
| **Scope OAuth2** | `fija:observacion_itemplan_madre:read` |

### Declaración de la Historia de Usuario
* **Como:** Empresa Colaboradora (EECC) / Gestor de Integratel (TDP) con perfil autorizado en Obras Públicas,
* **Quiero:** Consultar y filtrar el listado de expedientes de ItemPlan Madre derivados por observaciones técnicas de rechazo en validación, visualizando sus 14 columnas oficiales y accediendo a la inspección de obras hijas exclusivamente mediante el ícono de flecha circular,
* **Para:** Identificar de forma oportuna las obras macro que requieren subsanación técnica y coordinar el levantamiento de observaciones sin permitir ediciones indebidas desde la vista consolidada.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** El usuario debe poseer sesión válida con un perfil autorizado (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). De lo contrario, se bloquea el acceso con HTTP 403. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe adjuntar en cabecera `Authorization: Bearer <JWT>` firmado, vigente y con claims institucionales `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante | **Control de Acceso por Módulo:** El usuario debe tener asignado el permiso DB `300` (`ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE`). Si el usuario es contrata (`ID 127`), el backend aplica un filtro obligatorio por su identificador de contrata (`custom:eecc_id`). | `MSG-FIJ-692` |
| `RN-FIJ-015` | Transición / Filtro | **Condición de Ingreso por Derivación desde Validación:** La bandeja lista única y exclusivamente aquellos ItemPlan Madre que tengan al menos una obra hija con dictamen formal de `RECHAZAR` en Diseño, en Operación o en ambos frentes procedente de la Bandeja de Validación (`/banIMadreVali`). Si no existen rechazos coincidentes, la grilla retorna vacía. | `MSG-FIJ-653` |
| `RN-FIJ-016` | Integridad UI | **Navegación Exclusiva por Flecha Circular en Grilla Principal:** La primera columna de la grilla de 14 columnas muestra exclusivamente el ícono de retorno con flecha circular (`icnVerHijos` - "Ver hijo de Itemplan Madre"). Queda terminantemente prohibido renderizar botones de edición o lápiz en la tabla principal. | N/A |

### Mensajería Oficial Vinculada
* `MSG-FIJ-651` [Advertencia]: *"Debe ingresar un código de ItemPlan Madre válido para consultar."*
* `MSG-FIJ-653` [Informativo]: *"No se encontraron ItemPlan Madre con observaciones para los criterios seleccionados."*
* `MSG-FIJ-681` [Error]: *"Hubo problemas al mostrar datos solicitados"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Roles y Scopes OAuth2
* **Scope Requerido:** `fija:observacion_itemplan_madre:read`
* **Políticas SoD y ABAC:**
  * Si `user.role == 'TERRITORIO_INGENIERIA_CONTRATAS'`, el microservicio restringe la consulta agregando la cláusula `WHERE m.eecc_id = :jwtEeccId`.
  * Si `user.role` es Gestor TDP o Soporte, la consulta abarca la totalidad de contratas a nivel nacional o filtrado zonal.

### 3.2 Contrato REST OpenAPI (Spring Boot 3)

```http
GET /api/v1/obras-publicas/itemplan-madre/observados?itemplanMadre={codigo}&page={page}&size={size}&sort={prop,dir}
Authorization: Bearer <JWT>
Accept: application/json
```

#### Parámetros de Consulta (Query Params)
* `itemplanMadre` *(opcional)*: Código canónico con patrón `^M-[0-9]{2}-[0-9]{2}-[0-9]{3}$` (ej: `M-26-10-016`).
* `page` *(opcional, defecto: 0)*: Índice de página base 0.
* `size` *(opcional, defecto: 15)*: Tamaño de página (15, 25, 50, 100).
* `sort` *(opcional, defecto: "fechaRecepcion,desc")*: Criterio de ordenamiento.

#### Códigos de Respuesta HTTP
* `200 OK`: Retorna `PageResponseDTO<ItemplanMadreObsResumenDTO>`.
* `400 Bad Request`: Formato no válido en `itemplanMadre` emitiendo `MSG-FIJ-651`.
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-691`).
* `403 Forbidden`: Carece de scope o permiso DB 300 (`MSG-FIJ-692`).
* `500 Internal Server Error`: Fallo interno no controlado emitiendo `MSG-FIJ-681`.

### 3.3 Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Vista materializada / consulta indexada para alto rendimiento en bandeja
CREATE TABLE IF NOT EXISTS itemplan_madre (
    id BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL UNIQUE,
    nombre VARCHAR(255) NOT NULL,
    proyecto VARCHAR(50) NOT NULL DEFAULT 'OBRAS PUBLICAS',
    subproyecto_id BIGINT NOT NULL,
    prioridad VARCHAR(2) NOT NULL DEFAULT 'NO' CHECK (prioridad IN ('SI', 'NO')),
    monto NUMERIC(14,2) NOT NULL DEFAULT 0.00,
    codigo_solicitud VARCHAR(50),
    orden_compra VARCHAR(50),
    eecc_id BIGINT NOT NULL,
    supervisor_tdp_id BIGINT,
    numero_carta VARCHAR(100),
    fecha_recepcion DATE NOT NULL,
    estado VARCHAR(30) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_ip_madre_codigo ON itemplan_madre(itemplan_madre);
CREATE INDEX idx_ip_madre_eecc ON itemplan_madre(eecc_id);
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-222 @smoke @happy_path
Escenario: Carga inicial y despliegue de las 14 columnas de la bandeja
  Dado que el usuario autenticado cuenta con el perfil "TERRITORIO_INGENIERIA_CONTRATAS" o "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" y scope "fija:observacion_itemplan_madre:read"
  Cuando accede a la ruta de la bandeja "/banIMadreObs"
  Entonces el sistema renderiza la grilla de datos con sus 14 columnas oficiales
  Y la primera columna "Acción" expone únicamente el ícono de retorno con flecha circular
  Y ninguna fila de la grilla principal muestra botón ni ícono de lápiz de edición
  Y la tabla inicializa con una densidad predeterminada de 15 registros por página

@HU-FIJ-222 @happy_path @filter
Escenario: Filtrado puntual por código canónico de ItemPlan Madre
  Dado que el operador se encuentra en la consola "/banIMadreObs"
  Cuando ingresa el código canónico "M-26-10-016" en el control "txtItemplanMadre" y presiona "btnConsultar"
  Entonces el sistema ejecuta la consulta asíncrona hacia el backend
  Y renderiza únicamente los registros cuyo código coincide exactamente con "M-26-10-016"
  Y visualiza el total de Itemplan hijos vinculados y el estado general de la obra macro

@HU-FIJ-222 @negative @validation
Escenario: Rechazo de búsqueda por formato inválido de código
  Dado que el usuario ingresa un texto no canónico "MADRE-999" en "txtItemplanMadre"
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema interrumpe la petición antes de enviarla a la base de datos
  Y despliega la notificación de advertencia "MSG-FIJ-651": "Debe ingresar un código de ItemPlan Madre válido para consultar."
  Y mantiene los datos vigentes en la grilla sin alteración

@HU-FIJ-222 @negative @not_found
Escenario: Búsqueda sin coincidencias de expedientes observados
  Dado que el usuario ingresa un código canónico válido "M-26-10-999" que no registra observaciones activas
  Cuando presiona el botón "btnConsultar"
  Entonces el backend responde con un dataset vacío de 0 registros
  Y el sistema despliega el mensaje informativo "MSG-FIJ-653": "No se encontraron ItemPlan Madre con observaciones para los criterios seleccionados."

@HU-FIJ-222 @security @access_denied
Escenario: Bloqueo de acceso por carecer de permiso DB 300 o scope OAuth2
  Dado que un usuario sin el scope "fija:observacion_itemplan_madre:read" intenta invocar "/banIMadreObs"
  Cuando el navegador solicita la ruta o el endpoint REST
  Entonces el sistema responde con estado HTTP 403 Forbidden
  Y despliega la alerta "MSG-FIJ-692": "Acceso denegado: No cuenta con el permiso requerido para esta acción."
  Y redirige la navegación a la página de inicio
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de respuesta del endpoint `GET /observados` menor a 350 ms en percentil 95 ($p95$) para datasets de hasta 10,000 registros históricos.
* **Escalabilidad y Concurrencia:** Soporte de al menos 120 peticiones concurrentes mediante Amazon Aurora Serverless v2 con auto-scaling.
* **Resiliencia UI:** Paginación del lado servidor (Server-side Pagination) para evitar sobrecarga de memoria en el navegador cliente Angular.
* **Seguridad y Trazabilidad:** Auditoría centralizada en CloudWatch Logs registrando identificador de usuario, timestamp UTC, IP origen y parámetros de filtro aplicados.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Reglas de negocio catalogadas y validadas con el SSOT (`RN-FIJ-015`, `RN-FIJ-016`).
- [x] Contrato REST OpenAPI y modelo PostgreSQL DDL definidos sin ambigüedad.
- [x] Permisos RBAC (`300`), roles oficiales y scopes OAuth2 plenamente mapeados.
- [x] Criterios BDD Gherkin aprobados para cobertura automatizada en QA.

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de frontend (Karma/Jasmine) y backend (JUnit 5, Mockito) ejecutadas con cobertura $\ge 85\%$.
- [ ] Pruebas de integración E2E automatizadas para los 5 escenarios BDD en verde.
- [ ] Quality Gate en SonarQube aprobado: 0 vulnerabilidades, 0 code smells bloqueantes y deuda técnica $< 5\%$.
- [ ] Despliegue validado en ambiente de Staging y aprobación formal del Product Owner.
