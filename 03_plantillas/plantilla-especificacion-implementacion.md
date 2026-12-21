---
id: HU-DOM-000
title: "Especificación de Implementación: <nombre de la historia>"
type: especificacion_implementacion
template_version: 1.0.0
domain: <fija | mas_despliegue | sites_inventory | pangeaco | ticketera | usuarios>
functional_spec: 05_historias/_validadas_funcional/HU-DOM-000/HU-DOM-000-funcional.md
technical_spec: 05_historias/HU-DOM-000/HU-DOM-000-tecnica.md
status: Disenado_Tecnico
# Ciclo de vida en Repo 1 (Docs-as-Code): Disenado_Tecnico -> Aprobado_Tecnico (Compuerta G1).
# A partir de G1 el paquete se exporta a <repo-codigo>/docs/specs/<HU>/ y se construye con gesosis-agy-dev-plugin.
architecture_guide: 02_contexto/GUIA_BASE_DESARROLLO_GESOSIS.md
archetype_backend: genesis-hexagonal-4.0.0
archetype_frontend: ng-gesosis-native-federation-22
cloud: aws
backend_repo: <ms-genesis-fija | ms-genesis-masdespliegue | ms-genesis-sitesinventory | ms-genesis-pangea | ms-genesis-ticketera | ms-genesis-security>
frontend_repo: <ng-gesosis-mf-fija | ng-gesosis-mf-masdespliegue | ng-gesosis-mf-sitesinventory | ng-gesosis-mf-pangea | ng-gesosis-mf-ticketera | ng-gesosis-mf-security | no_aplica>
liquibase_repo: <db-gesosis-fija-postgresql | db-gesosis-masdespliegue-postgresql | db-gesosis-sitesinventory-postgresql | db-gesosis-pangea-postgresql | db-gesosis-ticketera-postgresql | db-gesosis-security-postgresql | no_aplica>
aurora_cluster: <core | soporte | seguridad>
schema: <fija | despliegue | sites_inventory | hist_pangeaco | ticketera | security>
depends_on: []
shared_dependencies: [usuarios]
last_updated: AAAA-MM-DD
---

# Especificación de Implementación: HU-DOM-000 — <Nombre>

> **Propósito:** Definir con precisión de ingeniería **qué construir, en qué capa hexagonal, con qué validaciones, contratos y casos Gherkin** para que la implementación en **Repo 2 (`gesosis-agy-dev-plugin`)** sea determinística y sin alucinaciones.
> **Insumos únicos:** Historia validada en `05_historias/_validadas_funcional/<HU>/`, flujo en `02_contexto/flujos/<dominio>/` y línea base técnica en `02_contexto/GUIA_BASE_DESARROLLO_GESOSIS.md` (Genesis 4.0.0 + Aurora PostgreSQL 16.13 + EventBridge/SQS + Cognito).
> **Reglas de redacción:**
> - **Cero código legado:** No citar controladores, tablas ni campos del sistema PHP anterior.
> - **Cero repetición de stack:** Las reglas de Java 25, Boot 4.1.1, Jackson 3, Angular 22.2.6, UNICA y A12 ya viven en `GUIA_BASE_DESARROLLO_GESOSIS.md` y en `gesosis-agy-dev-plugin`.
> - **Bloqueo en G1:** Esta especificación **no pasa a `Aprobado_Tecnico`** ni se exporta mientras tenga decisiones con `Bloqueante = Sí` y `Estado = Abierta` en la Sección 7.

---

## 1. Trazabilidad con la Historia Validada y Flujo

| Aspecto | Referencia |
| :--- | :--- |
| Historia funcional validada | `05_historias/_validadas_funcional/HU-DOM-000/HU-DOM-000-funcional.md` |
| Historia técnica asociada | `05_historias/HU-DOM-000/HU-DOM-000-tecnica.md` |
| Flujo de proceso oficial | `02_contexto/flujos/<dominio>/<flujo>.md` |
| Reglas de negocio cubiertas | `RN-XXX-001`, `RN-GLO-002` |
| Mensajes funcionales cubiertos | `MSG-XXX-001` |
| Roles / permisos (`security`) | `ROLE_*`, scopes aplicables |
| Historias previas en el mismo MS/MFE | Ninguna / `HU-DOM-...` (respetar código existente sin regresión) |

---

## 2. Diseño Hexagonal Backend (`com.tdp.ms`)

### 2.1 Piezas por capa (alineadas a `HexagonalArchitectureTest`)

| Capa | Paquete (`com.tdp.ms.*`) | Clase / Interfaz | Responsabilidad | Acción |
| :--- | :--- | :--- | :--- | :---: |
| Dominio: modelo | `domain.model` | `<Recurso>` | Invariantes de negocio y fábrica estática | Nueva / Mod. |
| Dominio: excepción | `domain.exception` | `<Regla>Exception` | Violación explícita de `RN-*` | Nueva |
| Dominio: puerto salida | `domain.port` | `<Recurso>Repository` | Contrato de persistencia/integración | Nueva / Mod. |
| Aplicación: puerto entrada | `application.port` | `<Recurso>UseCase` | Contrato de casos de uso | Nueva / Mod. |
| Aplicación: servicio | `application` | `<Recurso>UseCaseImpl` | `@Service` — orquesta reglas y puertos | Nueva / Mod. |
| Entrada REST | `infrastructure.adapter.in.rest.controller` | `<Recurso>Controller` | `@RestController`, `@Valid`, HTTP status | Nueva / Mod. |
| DTO Request / Response | `infrastructure.adapter.in.rest.dto.{request,response}` | `Create<Recurso>Request`, `<Recurso>Response` | Contratos JSON `camelCase` | Nueva |
| Mapper HTTP | `infrastructure.adapter.in.rest.mapper` | `<Recurso>HttpMapper` | Request ↔ Domain ↔ Response | Nueva |
| Salida Persistencia | `infrastructure.adapter.out.persistence` | `<Recurso>PersistenceAdapter`, `mapper`, `jpa.*` | Implementación JPA (aislada con `Schedulers.boundedElastic()` si se expone reactiva) | Nueva / Mod. |
| Otros adaptadores salida | `infrastructure.adapter.out.<tipo>` | `<Nombre>Adapter` | AWS SDK v2 (`Mono.fromFuture`): S3 presigned, EventBridge/SQS, `WebClient` | Según aplique |

### 2.2 Alineación campo por campo (DTO ↔ Dominio ↔ SQL)

| Campo JSON (`camelCase`) | Etiqueta funcional | Request (Bean Validation) | Invariante de Dominio | Columna PostgreSQL (`schema.tabla`) |
| :--- | :--- | :--- | :--- | :--- |
| `<campo>` | `<etiqueta en HU>` | `@NotBlank @Size(max = N)` | `trim`, no vacío | `columna VARCHAR(N) NOT NULL` |

### 2.3 Concurrencia, idempotencia, transacciones y auditoría

| Dimensión | Especificación |
| :--- | :--- |
| **Idempotencia / doble clic** | Ej.: header `Idempotency-Key` / restricción única / no aplica |
| **Recursos compartidos / bloqueos** | Ej.: `SELECT ... FOR UPDATE`, secuencia correlativa, bloqueo optimista `@Version` |
| **Transaccionalidad y outbox** | Alcance `@Transactional`; si emite evento EventBridge/SQS, patrón Outbox |
| **Segregación y auditoría (`RN-GLO-002`)** | Validación `eeccId` desde contexto `security` + registro de usuario, fecha UTC ISO-8601 y entidad afectada |

---

## 3. Contratos Congelados en G1

| Artefacto | Ruta en Repo 1 (`05_historias/HU-DOM-000/`) | Ruta exportada en Repo Código (`docs/specs/HU-DOM-000/`) | Aplica |
| :--- | :--- | :--- | :---: |
| Contrato OpenAPI 3.0.1 | `contratos/openapi.yaml` | `HU-DOM-000-openapi.yaml` | Sí / No |
| Migración Liquibase (A12) | `contratos/HU-DOM-000-liquibase.sql` | `HU-DOM-000-liquibase.sql` | Sí / No |
| Eventos EventBridge / SQS | Detallado en sección 3.2 (o `contratos/eventos/*.json`) | Incluido en `-implementacion.md` | Sí / No |

### 3.1 Resumen de Endpoints REST

> Todos los endpoints exigen JWT Cognito + autorización `ms-genesis-security` y los 4 headers UNICA (`UNICA-ServiceId`, `UNICA-Application`, `UNICA-PID`, `UNICA-User`) con eco obligatorio en 2xx, 4xx y 5xx.

| Método | Ruta (`/<dominio>/v1/<recurso>`) | Caso de uso | Códigos HTTP | Scope / Rol |
| :---: | :--- | :--- | :--- | :--- |
| `POST` | `/<dominio>/v1/<recurso>` | `<verbo><Recurso>` | `201`, `400`, `401`, `403`, `409` | `ROLE_*` |

### 3.2 Eventos y Storage (si aplica)

- **EventBridge / SQS:** `<dominio>.<entidad>.<evento>.v1` (o `No aplica`).
- **Amazon S3 (Presigned URLs):** Bucket lógico, MIME permitidos, tamaño máximo, TTL (o `No aplica`).

---

## 4. Requisitos Verificables (EARS), Reglas y Mapa de Errores

### 4.1 Requisitos EARS

| ID | Requisito (formato EARS) | Regla / Mensaje | Casos de prueba |
| :---: | :--- | :--- | :--- |
| `REQ-01` | CUANDO `<evento>`, EL SISTEMA DEBE `<respuesta verificable>`. | `RN-XXX-001` | `CP-001`, `CP-101` |
| `REQ-02` | SI `<condición inválida>`, ENTONCES EL SISTEMA DEBE `<respuesta verificable>`. | `MSG-XXX-001` | `CP-002` |

### 4.2 Reglas de negocio → ubicación en código

| Regla | Capa y clase donde se evalúa | Comportamiento exacto | Resultado / Excepción |
| :--- | :--- | :--- | :--- |
| `RN-XXX-001` | `domain.model` / `application` | `<condición verificable>` | `<Regla>Exception` |

### 4.3 Mapa de errores (`MSG-*` ↔ Excepción ↔ Catálogo Genesis ↔ HTTP)

| Código `MSG-*` | Texto oficial exacto | Excepción de dominio | Código catálogo Genesis | HTTP |
| :--- | :--- | :--- | :--- | :---: |
| `MSG-XXX-001` | `"<texto exacto de HU funcional>"` | `<Regla>Exception` | `<pendiente P-17 / código>` | `409` |

*(Convención estándar del arquetipo: Bean Validation / `IllegalArgumentException` → `400`, `*NotFoundException` → `404`, `Duplicate*Exception` / `DataIntegrityViolationException` → `409`.)*

---

## 5. Diseño Frontend (`ng-gesosis-mf-*` + `ng-gesosis-shell`)

*(Si la historia es exclusivamente Backend, indicar `No aplica — Historia solo Backend`.)*

| Aspecto | Definición |
| :--- | :--- |
| Remoto Native Federation | `ng-gesosis-mf-<dominio>` (Angular 22.2.6, `pnpm`, puerto local según `dominios-gesosis.json`) |
| Módulo / carpeta hexagonal | `src/app/domains/<feature>/{domain,application,infrastructure,presentation}/` |
| Ruta expuesta en Shell | `/<ruta>` (registrada en `ng-gesosis-shell` `federation.manifest.json`) |
| Design System | Exclusivamente `@tdp/st-design-components` (`CUSTOM_ELEMENTS_SCHEMA`, `tdpOnInput`) |
| Comunicación inter-MFE | `VaEventBus` (`@tdp/va-core`): eventos publicados/suscritos o `No aplica` |
| Seguridad UI | Permisos hidratados desde `GESOSIS:SESSION_READY` (`authMode` transparente) |

| Elemento funcional en HU | Componente Angular (Standalone + Signals) | Interacción / Validación / Mensaje `MSG-*` |
| :--- | :--- | :--- |
| `<pantalla / formulario>` | `<Nombre>Component` | `<acción, estado loading, diálogo y mensaje exacto>` |

---

## 6. Casos de Prueba (Gherkin CoE A23/A27 + Tests Espejo)

### 6.1 Archivos Gherkin generados (inmutables para la IA de desarrollo)

- `05_historias/HU-DOM-000/pruebas/HU-DOM-000-api.feature` — `# language: es`, tags `@HU-DOM-000 @CP-NNN @REQ-NN @api @smoke|@regresion`.
- `05_historias/HU-DOM-000/pruebas/HU-DOM-000-ui.feature` — `# language: es`, tags `@HU-DOM-000 @CP-NNN @REQ-NN @ui @smoke|@regresion` *(si aplica Frontend)*.

| CP | Escenario | Requisito | Capa | Prioridad | Origen BDD |
| :---: | :--- | :---: | :---: | :---: | :--- |
| `CP-001` | `<escenario happy path API>` | `REQ-01` | `api` | `smoke` | `@happy_path` |
| `CP-002` | `<escenario error API>` | `REQ-02` | `api` | `smoke` | `@negative` |
| `CP-101` | `<escenario principal UI>` | `REQ-01` | `ui` | `smoke` | `@happy_path` |

### 6.2 Tests espejo obligatorios (Backend y Frontend)

| Capa | Clase / Spec de prueba | Qué verifica |
| :--- | :--- | :--- |
| Dominio BE | `<Recurso>Test` | Invariantes de fábrica y reglas puras |
| Aplicación BE | `<Recurso>UseCaseImplTest` | Orquestación y excepciones con Mockito |
| Web BE | `<Recurso>ControllerTest` + `<Recurso>HttpContractTest` | Contrato `WebTestClient`, 4 headers UNICA (2xx/4xx), stub gRPC catálogo |
| Persistencia BE | `<Recurso>PersistenceAdapterTest` | `@DataJpaTest` (H2) y restricciones SQL |
| Errores y Arquitectura BE | `GlobalExceptionHandlerTest` + `HexagonalArchitectureTest` | Mapeo HTTP y fronteras ArchUnit |
| Frontend MFE | `<feature>.usecase.spec.ts`, `<feature>.api.spec.ts`, `<feature>.component.spec.ts` | Vitest (headers UNICA, `tdpOnInput`, estados, cobertura $\ge 80\%$) |

---

## 7. Plan de Tareas (TDD) y Decisiones Bloqueantes (`DEC-NN`)

### 7.1 Secuencia recomendada para `gesosis-agy-dev-plugin`

| Tarea | Alcance | Criterio de verificación | Depende de |
| :---: | :--- | :--- | :---: |
| `T0` | Verificar paquete G1 y crear tests derivados de `pruebas/*.feature` en rojo (TDD) | Escenarios `CP-*` identificados y en rojo | — |
| `T1` | Script Liquibase A12 en `db-gesosis-<dominio>-postgresql` (si aplica) | Validación A12 + prueba en PG 16 local | `T0` |
| `T2` | `domain/` (`model`, `exception`, `port`) + `<Recurso>Test` | Tests dominio en verde | `T0` |
| `T3` | `application/` (`UseCase`, `UseCaseImpl`) + `<Recurso>UseCaseImplTest` | Reglas `RN-*` en verde | `T2` |
| `T4` | `infrastructure/adapter/out/` (persistencia/AWS) + tests adaptador | `@DataJpaTest` / mocks AWS v2 en verde | `T1`, `T3` |
| `T5` | `infrastructure/adapter/in/rest/` (DTOs, mappers, controller) + contrato `WebTestClient` | `./mvnw clean verify` + `./mvnw pmd:check` + JaCoCo $\ge 90\%$ | `T4` |
| `T6` | Frontend MFE + registro Shell (si aplica) + Vitest | `pnpm run validate` + escenarios UI en verde | `T5` |

### 7.2 Decisiones y preguntas abiertas (Compuerta G1)

> **Regla de Compuerta G1:** Si existe al menos una fila con `Bloqueante = Sí` y `Estado = Abierta`, `scripts/paquete_desarrollo.py verificar` marcará la historia como **NO APTA** para pasar a `Aprobado_Tecnico` ni exportarse a Repo 2.

| ID | Pregunta o decisión pendiente | Bloqueante | Estado | Responsable |
| :---: | :--- | :---: | :---: | :--- |
| `DEC-01` | `<descripción concreta de la duda o "Ninguna — lista para G1">` | Sí / No | Abierta / Resuelta (AAAA-MM-DD, Quién) | Analista funcional / LT / Escala |
