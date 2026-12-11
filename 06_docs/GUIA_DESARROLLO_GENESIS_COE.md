# Guía de Desarrollo y Buenas Prácticas: Framework Genesis 4.0.0 + MicroFrontends Angular

> **Propósito:** Manual de referencia ordenado y didáctico para todo el equipo de desarrollo sobre **cómo diseñar, codificar, probar, asegurar y entregar** funcionalidades sobre los 3 componentes corporativos (**Microservicio Hexagonal**, **MFE Remote Angular** y **App Shell Angular**), traduciendo correctamente las **Historias de Usuario** y cumpliendo los lineamientos oficiales del CoE (`Integración`, `FrontEnd`, `Gobierno de API`, `CoE Seguridad`, `CoE Observabilidad` y `CoE Devops`).
>
> **Guías complementarias:** Si aún no tienes los componentes corriendo en tu PC con Docker y PostgreSQL 16 local, sigue primero la [Guía Práctica de Levantamiento Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md). Para la topología completa en AWS (Escala v1.2, dominios, Cognito, RDS y Liquibase), consulta la [Guía Arquitectónica GESOSIS sobre AWS](ARQUITECTURA_REFERENCIA_GESOSIS_GENESIS_AWS.md).

---

## 1. Mapa del Ciclo de Desarrollo (De la Historia de Usuario a Producción)

```mermaid
flowchart LR
    HU["1. Leer HU y Flujo<br/>05_historias + 02_contexto"] --> API["2. Contrato API First<br/>OpenAPI + Unica Headers"]
    API --> BE["3. Backend Hexagonal<br/>ms-genesis-modulo"]
    BE --> FE["4. MFE Remote + Shell<br/>ng-genesis-mf / shell"]
    FE --> QA["5. Quality Gates Locales<br/>mvn verify + pnpm test/lint"]
    QA --> PR["6. Peer Review + PR<br/>GitFlow 2.0 (SQUASH)"]
    PR --> CD["7. Pipeline Jenkins AWS<br/>ECR/EKS + S3/CloudFront"]
```

---

## 2. Cómo Trabajar con las Historias de Usuario (Docs-as-Code)

Antes de escribir una sola línea de código, consulta las fuentes del repositorio en este **orden estricto de precedencia**:

| Orden | Ubicación | Qué debes extraer antes de programar |
|:---:|---|---|
| **1** | `02_contexto/flujos/<dominio>/<flujo>.md` | Secuencia de estados, compuertas de decisión, actores y transiciones válidas del proceso. |
| **2** | `01_glosario/dominios/<dominio>.md` y `01_glosario/reglas_negocio/` | Vocabulario oficial del dominio, códigos de reglas de negocio (`RN-XXX`) y mensajes oficiales (`MSG-XXX`). |
| **3** | `05_historias/<HU>/<HU>-funcional.md` | Alcance funcional, validaciones de negocio y **escenarios BDD (Gherkin)** que deben convertirse en tus casos de prueba. |
| **4** | `05_historias/<HU>/<HU>-tecnica.md` | Contrato OpenAPI, DTOs `camelCase`, modelo de datos PostgreSQL (DDL), secuencia E2E y eventos de integración. |

### Reglas clave sobre las Historias de Usuario

- **Respeta la Frontera Funcional vs. Técnica:** las reglas de negocio y escenarios BDD definen *qué* debe ocurrir en el negocio; la especificación técnica define *cómo* se implementa (endpoints, tablas, DTOs, eventos).
- **Prohibido inventar contratos:** los endpoints, códigos `RN-XXX` / `MSG-XXX`, nombres de campos y estados deben coincidir exactamente con la especificación técnica aprobada. Si detectas una inconsistencia, repórtala antes de implementar.
- **Aislamiento de Dominios (DDD) y repositorios:** cada historia pertenece a un único `domain` (Bounded Context) y se implementa en su propio microservicio (`ms-genesis-<dominio>`) y MFE (`ng-genesis-mf-<dominio>`): `security`, `sites`, `pangea`, `ticketera`, `fija` o `despliegue`. **No crear repositorios monolíticos `ms-genesis-gesosis` ni `ng-genesis-mf-gesosis`**; únicamente la App Shell (`ng-genesis-gesosis-shell`) es única para toda la plataforma. Si tu historia declara `shared_dependencies` hacia otro dominio (por ejemplo `security`/RBAC), consume su contrato definido sin acoplarte a sus tablas internas.
- **Modelo Jerárquico y Estado:** se programan las **Historias Hijas** (`HU-[DOM]-XXX`), no la Épica completa en un solo bloque. Prioriza historias que ya hayan pasado el Quality Gate funcional (`status: Validado_Funcional` en `05_historias/_validadas_funcional/`).

---

## 3. Gobierno de API y Trazabilidad (API First)

*Fuentes: [RESTful API](../02_contexto/lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md) · [Versionamiento de API](../02_contexto/lineamientos_coe/Gobierno%20de%20API/25_Versionamiento%20de%20API.md) · [Trazabilidad en las Aplicaciones](../02_contexto/lineamientos_coe/FrontEnd/06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)*

### 3.1. Principio API First y Diseño de URIs

1. **API First obligatorio:** el contrato OpenAPI debe quedar definido **antes** de codificar el microservicio. En Genesis 4.0.0 se retiró `genesis-spring-openapi-starter` justamente para reforzar este enfoque.
2. **URIs con sustantivos en plural (nunca verbos) y prefijo de dominio:**
   - Correcto: `GET /fija/v1/orders`, `GET /fija/v1/orders/{id}`, `POST /fija/v1/customers/{id}/orders`
   - Incorrecto: `POST /fija/v1/order/create`, `GET /fija/v1/orders/2026/desc`
3. **Profundidad máxima:** no superar 2 niveles de recurso (`/recurso/{id}/subrecurso/{id}`).
4. **Query parameters:** usarlos únicamente para filtros, ordenamiento, paginación y selección de campos (`?fields=id,name`).
5. **Formato JSON y fechas:** atributos estrictamente en `camelCase` y fechas en **ISO-8601 UTC** (`YYYY-MM-DDTHH:mm:ssZ`).
6. **Códigos HTTP estándar:** `200` (consulta/actualización), `201` (creación), `204` (eliminación sin cuerpo), `400` (validación/datos inválidos), `404` (no encontrado), `409` (conflicto/duplicado o regla de negocio), `500` (error interno no controlado).

### 3.2. Versionamiento Semántico de APIs

Debes incrementar la **versión mayor** (`v1` $\rightarrow$ `v2`) siempre que introduzcas un cambio incompatible:
- Renombrar una propiedad o endpoint.
- Convertir un parámetro opcional en obligatorio.
- Cambiar el tipo o formato de un dato existente.
- Alterar un comportamiento incompatible con consumidores actuales.

### 3.3. Los 4 Headers Unica Obligatorios (Trazabilidad E2E)

Toda llamada HTTP entre Frontend y Backend debe incluir y propagar estos 4 encabezados:

| Header | Regla de generación | Uso |
|---|---|---|
| `UNICA-ServiceId` | **Nuevo UUID v4 por cada petición HTTP** (nunca se reutiliza entre llamadas). | Correlaciona una petición individual con su respuesta. |
| `UNICA-PID` | **Un único UUID v4 por flujo o proceso de negocio** (se mantiene igual entre varias llamadas del mismo proceso). | Traza extremo a extremo todas las invocaciones de una misma operación. |
| `UNICA-Application` | Identificador de la aplicación consumidora (ej. `genesis` o código del canal). | Identifica el sistema origen. |
| `UNICA-User` | Identificador del usuario autenticado (o valor de configuración si no hay login). | Auditoría de actor responsable. |

---

## 4. Componente 1: Microservicio Backend Hexagonal (`ms-genesis-<dominio>`)

*Fuentes: [Genesis Framework 4.0.0](../02_contexto/lineamientos_coe/Integraci%C3%B3n/13_Contenido.md) · [Microservicio Hexagonal](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) · [Target Spring Boot AWS](../02_contexto/target-springboot-aws-to-be.md)*

### 4.1. Stack Baseline Obligatorio (Genesis 4.0.0)

- **Java 25** · **Maven 3.9.9** · **Spring Boot 4.1.1 (WebFlux / Reactor Netty, sin servlet ni Tomcat)** · **Spring Cloud 2025.1.4** · **Jackson 3 (`tools.jackson`)** · **JUnit 6**.
- **Parent y BOM:** usar `parent-spring` **4.0.0** y `genesis-bom`. **Nunca** sobrescribas manualmente versiones de Spring Boot, Spring Cloud, Lombok o Mockito, ni mezcles artefactos de Genesis 3.x con 4.0.0.
- **Nota sobre JPA y WebFlux:** JPA (Hibernate 7) es bloqueante; para cargas altas, delega las llamadas bloqueantes en `Schedulers.boundedElastic()` o evalúa driver reactivo según la arquitectura de tu mesa.

### 4.2. Arquitectura Hexagonal (Regla de Oro)

> **Regla de oro:** Ningún dato HTTP crudo (`*Request`, `ServerWebExchange`) entra al dominio/caso de uso, y ningún tipo interno (`*Entity`, modelo interno sin mapear) sale por HTTP.

```mermaid
flowchart LR
    HTTP(["🟢 Request HTTP"]) --> CTRL["adapter/in/rest<br/>Controller + @Valid + HttpMapper"]
    CTRL --> UC["application<br/>UseCase (Puerto) + UseCaseImpl (@Service)"]
    UC --> DOM["domain<br/>Modelos X.of() + Excepciones + Repository (Puerto)"]
    DOM --> ADAP["adapter/out/persistence<br/>PersistenceAdapter (@Repository) + Entity + JPA"]
    ADAP --> DB[("Aurora PostgreSQL 16.13 / H2 test")]
```

### 4.3. Responsabilidades por Capa (Qué SÍ y Qué NO Hacer)

| Pieza | Paquete | Qué SÍ hace | Qué NO debe hacer |
|---|---|---|---|
| `*Controller` | `infrastructure/adapter/in/rest` | Recibe HTTP, valida con `@Valid`, llama al mapper y al **puerto** `*UseCase`, retorna status y `*Response`. | SQL, lógica de negocio, llamar a `*UseCaseImpl` o `*JpaRepository`. |
| `*Request` (record) | `infrastructure/adapter/in/rest` | Contrato de entrada, anotaciones Bean Validation (`@NotBlank`, `@Size`, `@NotNull`, `@DecimalMin`), `trim()` en compact constructor. | Reglas de negocio o acceso a BD. |
| `*Response` (record) | `infrastructure/adapter/in/rest` | Expone únicamente los campos públicos del contrato. | Exponer `*Entity`, passwords, campos internos o stacktraces. |
| `*HttpMapper` | `infrastructure/adapter/in/rest` | Convierte `Request -> Domain` y `Domain -> Response`. | Persistencia o reglas de negocio. |
| `*UseCase` / `*UseCaseImpl` | `application` | Orquesta el caso de uso (`@Service`), depende solo de puertos de `domain`. | Importar DTOs HTTP, `MediaType`, status HTTP o `*Entity` JPA. |
| Modelo + Excepciones + `*Repository` | `domain` | Entidades de negocio con fábrica `X.of(...)`, invariantes y contratos de persistencia. | Dependencias de Spring Web, JSON o JPA. |
| `*PersistenceAdapter` + `*Entity` + `*JpaRepository` | `infrastructure/adapter/out/persistence` | Implementa el puerto `*Repository` (`@Repository`), mapea `Domain <-> Entity`, ejecuta JPA o SQL nativo con bind `:param`. | Conocer HTTP o DTOs REST. |
| `GlobalExceptionHandler` | `infrastructure/adapter/in/rest` | Traduce excepciones de validación y dominio a `ApiError` + HTTP status (`400`, `404`, `409`). | Lógica de negocio. |

### 4.4. Receta de 10 Pasos para Agregar un Nuevo Recurso (Copiando `Product`)

No borres el CRUD `Product` al inicio: úsalo como molde (y revisa el `AGENTS.md` + `docs/architecture/hexagonal-endpoint-flow/` que vienen dentro de tu repositorio `ms-genesis-*`):

1. Definir el **contrato HTTP** (verbos, rutas, JSON entrada/salida, errores `400`/`404`/`409`).
2. Crear `CreateXRequest` / `UpdateXRequest` (records con Bean Validation y `trim()`).
3. Crear el modelo de **dominio** `X.of(...)` con invariantes y excepciones de dominio (`XNotFoundException`, `DuplicateXException`).
4. Declarar puertos: `XUseCase` (en `application/port`) y `XRepository` (en `domain/port`).
5. Implementar `XUseCaseImpl` anotado con `@Service`.
6. Crear `XResponse`, `XHttpMapper` y `XController` (`@Valid @RequestBody`).
7. Implementar persistencia: script SQL, `XEntity`, `XJpaRepository`, `XPersistenceMapper` y `XPersistenceAdapter` (`@Repository`), ubicando Entity y JpaRepository bajo el paquete escaneado por `@EntityScan` / `@EnableJpaRepositories`.
8. Registrar cualquier nueva excepción de dominio en `GlobalExceptionHandler`.
9. Escribir **tests espejo** en todas las capas (`domain`, `application`, `controller`, `persistence` con `@DataJpaTest`, `contract` HTTP y `HexagonalArchitectureTest`).
10. Validar con **`mvn clean verify`**.

### 4.5. Controles Automáticos y Persistencia (BD + Liquibase)

- **ArchUnit (`HexagonalArchitectureTest`):** lee el bytecode; si el `UseCase` importa un DTO o el `Controller` llama a JPA o falta `@Valid`, **rompe el build**.
- **Estilo (Checkstyle):** Google Java Style, línea $\le 120$ caracteres, sin star-imports (`import java.util.*`), Javadoc obligatorio en métodos `public` (excepto `@Override` y `@Test`).
- **SpotBugs y JaCoCo:** SpotBugs está activo (0 errores permitidos) y **JaCoCo exige cobertura $\ge 90\%$**. El hook `.githooks/pre-push` (instalado automáticamente al correr Maven) ejecuta `mvn clean verify` y bloquea el `git push` si algo falla.
- **Base de Datos (Aurora PostgreSQL 16.13 + Liquibase):**
  - Tablas en `snake_case` plural y columnas de auditoría (`fecha_creacion`, `usuario_creacion`, `fecha_modificacion`, `estado_registro`). En local se usa PostgreSQL 16 Docker (`postgres-local`) con H2 únicamente en `<scope>test</scope>`, `ddl-auto: none` y HikariCP; en AWS se separa usuario de aplicación (**DML**) y usuario de migraciones (**DDL**) con **TLS obligatorio**.
  - Los cambios de esquema/datos se versionan como scripts **`.sql`** en repositorios de **Liquibase** con nomenclatura `db-[team]-[bd]-[motor]` (ej. `db-gesosis-security-postgresql`, ver [Pipelines de Base de Datos con Liquibase](../02_contexto/lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)), donde pasan por el validador automático de seguridad (*Query Safety Validator*).

---

## 5. Componente 2: Microfrontend Remoto Angular (`ng-genesis-mf-<dominio>`)

*Fuentes: [Lineamiento de Arquitectura: MicroFrontends Corporativos](../02_contexto/lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md) · [Arquetipo Angular Hexagonal](../02_contexto/lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md) · [Buenas Prácticas Pruebas Unitarias](../02_contexto/lineamientos_coe/FrontEnd/08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md)*

### 5.1. Stack y Reglas de Entorno

- **Node.js 24 LTS** + **pnpm** obligatorio (queda **prohibido** ejecutar `npm install` en repositorios federados; `pnpm-lock.yaml` siempre debe estar commiteado y sincronizado).
- **Angular moderno (Standalone + Signals):** sin `NgModule` de aplicación; usar `bootstrapApplication`, `provideRouter`, `provideHttpClient` y Signals para el estado de UI.
- **Compilación y federación:** Native Federation (`@angular-architects/native-federation`) sobre ESM nativo y `esbuild` (sin Webpack).

### 5.2. Arquitectura Hexagonal por Feature (`Vertical Slicing`)

Cada funcionalidad de negocio vive aislada dentro de su propio feature/dominio con dirección estricta de dependencias hacia el núcleo `domain`:

```text
src/app/
├── app.config.ts              # Composition root: providers, interceptores, binding de puertos
├── app.routes.ts              # Orquestador de rutas (lazy loadChildren)
├── domains/ (o features/)
│   └── <modulo>/
│       ├── <modulo>.routes.ts
│       ├── domain/            # Modelos, DTOs y puertos (abstract class *Port) — SIN Angular/HTTP
│       ├── application/       # Casos de uso (*.usecase.ts) — inyectan solo el *Port
│       ├── infrastructure/    # Adapters (http-*.repository.ts) — implementan *Port con HttpClient
│       └── presentation/ (ui) # Componentes Standalone, guards y vistas — inyectan solo UseCases
└── shared/                    # Utilidades, interceptores (Unica) y UI transversal
```

**Reglas validadas automáticamente por ESLint (`no-restricted-imports`):**
- **Prohibido** importar `infrastructure/` desde `ui`/`presentation` o `application/`.
- **Prohibido** importar `application/`, `infrastructure/` o `ui/` desde `domain/`.
- **Prohibido** importar entre features distintos (`feature-a` $\rightarrow$ `feature-b`); lo reutilizable va en `shared/`.
- **Prohibido** instanciar repositorios con `new` en componentes; registra el binding en `app.config.ts`:
  ```ts
  { provide: MiEntidadRepositoryPort, useClass: HttpMiEntidadRepository }
  ```

### 5.3. Interfaz de Usuario: Design System TDP Obligatorio

- Construye toda la UI con **`@tdp/st-design-components`** (`<tdp-button>`, `<tdp-card>`, `<tdp-modal>`, `<tdp-table>`, `<tdp-textfield>`, `<tdp-tabs>`, etc.). **Está prohibido** añadir librerías UI de terceros (Bootstrap, Angular Material, PrimeNG, etc.).
- Como son **Web Components de Stencil**:
  - Agrega `schemas: [CUSTOM_ELEMENTS_SCHEMA]` en tus componentes Standalone que usen `<tdp-*>`.
  - No se enlazan directo con `formControlName`; escucha sus eventos (`tdpOnInput` / blur) para actualizar tu `FormControl` y maneja `Enter` explícitamente.
  - Usa el grid corporativo de 12 columnas (`.tdp-container`, `.tdp-row`, `.tdp-col-*`) y las variables CSS `--tdp-color-*` (sin colores hardcodeados).
- Reutiliza las capacidades transversales de **`@tdp/ng-commons`** (logger, storage, timer de sesión) y el interceptor funcional `unicaHeadersInterceptor` para adjuntar los 4 headers Unica automáticamente en cada llamada al Backend.

### 5.4. Contrato de Federación (`federation.config.js`)

Expone tus rutas (`./Routes`) o widgets (`./SummaryFragment`) y mantén alineadas las dependencias compartidas como `singleton: true`:
- `@tdp/va-core`
- `@tdp/ng-commons`
- `@tdp/st-design-components`
- Dependencias core de Angular (`shareAll(...)`).

### 5.5. Pruebas Unitarias y Calidad Frontend (Vitest + SonarQube)

- **Qué testear por capa:**
  - **Adapters HTTP:** validar URL exacta, verbo HTTP, **headers Unica**, respuesta exitosa (`2xx`) y manejo de errores (`4xx`/`5xx`) con `HttpTestingController`.
  - **UseCases:** mockear el `...RepositoryPort` y verificar las reglas/transformaciones.
  - **Componentes UI:** mockear los `UseCase` y verificar el renderizado y estado de Signals ante eventos del DOM.
- **Reporte LCOV obligatorio:** configurar `vitest` para emitir `lcov.info` (sin LCOV, SonarQube reporta `0%`).
- **Comandos obligatorios antes de subir cambios:**
  ```bash
  pnpm run lint    # Valida reglas de estilo y fronteras hexagonales
  pnpm test        # Pruebas unitarias Vitest + cobertura (>= 80% MFE / >= 90% arquetipo)
  pnpm run build   # Compilación de producción
  ```

---

## 6. Componente 3: App Shell Angular (`ng-genesis-gesosis-shell` — Host Único)

*Fuente: [Lineamiento de Arquitectura: MicroFrontends Corporativos](../02_contexto/lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)*

La **App Shell** es la aplicación anfitriona (*Host*) que orquesta los Microfrontends sin acoplarse a su código interno:

### 6.1. Modelos de Composición

1. **Modelo Page (Página completa por ruta):**
   - La Shell enruta hacia el MFE remoto mediante `loadRemoteModule('mfe-angular', './Routes')` dentro de `loadChildren` en `app.routes.ts`. El MFE gobierna sus subrutas internas.
2. **Modelo Fragment (Widget incrustado en un Dashboard):**
   - Varios MFEs conviven en una misma pantalla sin controlar la URL; la Shell los instancia dinámicamente con `loadRemoteModule` + `ViewContainerRef.createComponent(...)`.

### 6.2. Manifiesto Dinámico (Sin Recompilar la Shell)

- **Entorno Local (`environment.development.ts`):** `src/main.ts` invoca `initFederation('config/federation.manifest.json')` apuntando a los puertos locales (`http://localhost:4201/remoteEntry.json`).
- **Entornos Cloud (QA / Prod):** `environment.ts` apunta al manifiesto alojado en CDN (CloudFront), permitiendo despliegues independientes y pruebas **Canary / Beta** por perfil de usuario sin recompilar la Shell.

### 6.3. Patrones de Comunicación Inter-MFE (Reglas Estrictas)

| Dirección | Mecanismo permitido | Ejemplo |
|---|---|---|
| **Shell $\rightarrow$ MFE** | Propiedades iniciales (`props` / bindings) | Pasar token JWT, perfil de usuario, permisos o configuración de canal. |
| **MFE $\rightarrow$ Shell** | Callbacks delegados por la Shell | `onNavigateTo('/home')`, `onSessionExpired()`. |
| **MFE $\leftrightarrow$ MFE** | **`VaEventBus`** (`@tdp/va-core`) o `window.CustomEvent` fuertemente tipado | `VaEventBus.getInstance().emit('OBRA_ACTUALIZADA', { itemplan })` |

> [!CAUTION]
> **Prohibido** utilizar `localStorage`, `sessionStorage` o `IndexedDB` como canal de mensajería reactiva entre Microfrontends.

---

## 7. Seguridad, Observabilidad y Peer Review (Transversal)

*Fuentes: [Seguridad en Java](../02_contexto/lineamientos_coe/Integraci%C3%B3n/29_Seguridad%20en%20Java.md) · [Security Headers](../02_contexto/lineamientos_coe/CoE%20Seguridad/09_Security%20Headers.md) · [Peer-review](../02_contexto/lineamientos_coe/CoE%20Seguridad/10_Peer-review.md) · [Lineamiento de Logging](../02_contexto/lineamientos_coe/CoE%20Observabilidad/05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)*

### 7.1. Codificación Segura

- **Cero secretos en repositorios:** jamás subas `.npmrc`, `settings.xml`, contraseñas, API keys ni tokens (si se expone uno, borrarlo de Git **no** lo invalida: se debe rotar).
- **Validación y anti-inyección:** valida todas las entradas externas (`INPUT-1`), evita SQL dinámico/concatenado (`INJECT-2`) y limita recursos ante posibles ataques DoS (`DOS-1/2`: libera siempre streams/conexiones).
- **Inmutabilidad y encapsulamiento:** prefiere `record` / objetos inmutables (`MUTABLE-1`), no expongas colecciones mutables ni campos sensibles en excepciones (`CONFIDENTIAL-1/2`).
- **Security Headers en APIs y Web:** garantizar `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: sameorigin`, `Referrer-Policy: no-referrer`, `Permissions-Policy` y `Rate Limit`.
- **Autenticación con servicios externos (Genesis 4.0.0 en AWS):**
  - Consumo M2M hacia 3Scale / Keycloak: usar starter `token-machine-to-machine` con federación Kubernetes EKS (sin secretos estáticos).
  - Consumo hacia APIs legacy On-Premise: usar `genesis-spring-tokenonpremise-starter` (almacena tokens en **Amazon DynamoDB** y secretos en **AWS Secrets Manager**).
- **SonarLint en el IDE:** instala y activa SonarLint en tu IDE para detectar vulnerabilidades y *code smells* mientras programas.

### 7.2. Observabilidad y Logging Estructurado

- **Formato obligatorio:** logs en **JSON estructurado** (no texto libre concatenado).
- **Campos mínimos obligatorios:** `timestamp` (UTC ISO-8601), `level` (`DEBUG` **solo en DEV**, nunca en `prod`), `service`, `version`, `environment`, `traceId`, `spanId`, `message`, `category` (`security`, `business`, `system`, `performance`, `audit`) y `statusCode`.
- **Datos sensibles prohibidos en logs:** nunca imprimas contraseñas, tokens JWT, tarjetas ni PII en claro; ofusca o anonimiza identificadores (`userId`).
- **Errores estructurados:** incluir código estándar, tipo, mensaje, causa raíz y stacktrace truncado a 2 KB.
- **Salud y APM:** mantener operativo `/actuator/health` para los *Health Probes* de Kubernetes y activar **New Relic** mediante `cfg/devops.properties` cuando corresponda al ambiente.

### 7.3. Revisión por Pares (Peer Review — Método Fagan)

Todo Pull Request debe pasar revisión entre pares con foco técnico (**se revisa el código, no a la persona**):
1. **Planificación:** definir alcance del PR y revisor (desarrollador Senior / LT).
2. **Inspección:** revisar lógica, cumplimiento hexagonal, seguridad, cobertura y contratos con checklist.
3. **Corrección:** resolver observaciones sin introducir regresiones.
4. **Verificación:** confirmar correcciones y aprobar merge.

---

## 8. Flujo Git, Repositorios y CI/CD en AWS (`CoE Devops`)

*Fuentes: [WorkFlow DevOps 2.0](../02_contexto/lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md) · [Branching Model](../02_contexto/lineamientos_coe/CoE%20Devops/14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md) · [Nomenclatura Bitbucket](../02_contexto/lineamientos_coe/CoE%20Devops/11_Nomenclatura%20repositorio%20%28Bitbucket%29.md) · [Configuración MFE AWS S3](../02_contexto/lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) · [Pipeline MFE AWS](../02_contexto/lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)*

### 8.1. Nomenclatura de Repositorios y Branching (GitFlow 2.0)

- **Creación de repositorios:** siempre mediante el pipeline Jenkins `[mesa]-dev/Bitbucket/repository_create`, usando prefijos estándar (`ms-` microservicio, `ng-` Angular, `cfg-` Config Server, `fr-` framework/librería).
- **Ramas protegidas:** nunca hagas push directo a `develop` ni a `main`/`master`.
  - Desarrollo normal: crea `feature/<descripcion>` desde `develop`.
  - Certificación: el pipeline genera automáticamente la rama `release/...`.
  - Urgencias en producción: crea `hotfix/<descripcion>` desde `main`/`master`.
- **Título obligatorio del Pull Request hacia `develop`:**
  - Proyecto: **`[TIOLIM-XYZ]- [descripción breve]`**
  - Incidencia/defecto: **`[CRQ000055555]- [descripción breve]`**
  - Mixto: **`[TIOLIM-XYZ]-[CRQ000055555]- [descripción breve]`**
- **Merge:** aprobado y ejecutado por el **Líder Técnico (LT)** usando estrictamente estrategia **SQUASH**.

### 8.2. Versionamiento Semántico (`SemVer`)

| Entorno | Formato `pom.xml` (Backend) | Regla `package.json` (Frontend) |
|---|---|---|
| **dev** | `X.X.X-SNAPSHOT` (ej. `0.2.0-SNAPSHOT`) | Versión distinta de `0.0.0` (si publica librería, subir versión antes del pipeline). |
| **cert / prod** | `X.X.X` (sin `-SNAPSHOT`) | **Nunca** declarar `publishConfig.registry` en `package.json`. |

### 8.3. Carpeta `/cfg` y Despliegue en AWS

Cada repositorio debe mantener limpios sus archivos de gobierno en `/cfg`:

- **`cfg/sonar.properties`** (o `cfg/sonar-project.properties`): obligatorio con `sonar.projectKey` antes de pasar a `cert`. En `cert`, los stages **`CodeQuality`** y **`SecretsSearch`** son siempre **mandatorios** (aunque estén en `false` en `dev`).
- **`cfg/devops.properties` — Microservicio Hexagonal (AWS):**
  - `package`: `aws_ecr` (imagen `eclipse-temurin:25-jre-alpine`, usuario no-root `app`, `America/Lima`).
  - `delivery`: `aws_eks` + `configServerEnabled=true`.
  - El job de Jenkins debe compilar con **JDK 25**.
- **`cfg/devops.properties` — MFE / Shell Angular (AWS S3 + CloudFront):**
  - `language=node`, `pckmgr=pnpm`, `dev.flow=prepare,build,delivery`.
  - `prepare`: `pnpm install --frozen-lockfile`.
  - `delivery`: `type=aws_s3`, `bucket=<bucket-s3>`, `sourcePaths=<carpeta exacta del build>`, `destinationPrefix=<prefijo>`.
  - **No escribas cuenta AWS, región, rol ni CloudFront ID en el archivo:** Jenkins los lee por convención desde `aws-cta-<celula>-<env>`, `aws-region-<celula>-<env>`, `aws-role-<celula>-<env>` y `aws-s3-<celula>-web-<env>`.
  - Job en `pipeline_gencli`: `TIPO=Frontend`, `TECNOLOGIA=NODE24`, `PERFIL=Web AWS`, `KEY=web`.
  - Arquitectura AWS target: **2 distribuciones CloudFront** (una para Shell con fallback `403/404 -> /index.html` y otra para MFEs con CORS habilitado) + **1 bucket S3 privado** con OAC (sin acceso público).

---

## 9. Checklist "Listo para Pull Request" (Definition of Done del Programador)

Antes de solicitar revisión al LT, verifica estos puntos:

### Backend (`ms-genesis-*`)
- [ ] El contrato coincide al 100% con la HU técnica y cumple API First + 4 headers Unica.
- [ ] Sin violaciones de capas hexagonales (`mvn test -Dtest=HexagonalArchitectureTest`).
- [ ] Tests espejo en todas las capas, **SpotBugs = 0** y **JaCoCo $\ge 90\%$** (`mvn clean verify` en verde).
- [ ] Logs en JSON sin datos sensibles y errores manejados en `GlobalExceptionHandler`.
- [ ] Versión del `pom.xml` en formato correcto (`X.X.X-SNAPSHOT` en `dev`).

### Frontend (`ng-genesis-mf-*` y `ng-genesis-*-shell`)
- [ ] Arquitectura hexagonal por feature respetada y `pnpm run lint` en verde.
- [ ] UI 100% construida con `@tdp/st-design-components` (sin librerías UI externas).
- [ ] Comunicación inter-MFE solo vía `VaEventBus` / `CustomEvent` (sin `localStorage` como bus).
- [ ] Pruebas unitarias Vitest + reporte LCOV en verde (`pnpm test` y `pnpm run build`).
- [ ] `pnpm-lock.yaml` actualizado y commiteado; `.npmrc` **NO** incluido en Git.

### Git y DevOps
- [ ] Rama creada como `feature/<descripcion>` desde `develop` actualizado.
- [ ] Cero secretos, tokens o rutas absolutas locales en el commit.
- [ ] `cfg/devops.properties` y `cfg/sonar.properties` completos y vigentes.
- [ ] PR hacia `develop` con título `[TIOLIM-XYZ]- [descripción]` y Peer Review completado.

---

## 10. Mapa de Referencias Oficiales CoE

| Área | Documento Oficial |
|---|---|
| **Arquitectura AWS GESOSIS** | [Guía Arquitectónica GESOSIS sobre AWS (Escala v1.2)](ARQUITECTURA_REFERENCIA_GESOSIS_GENESIS_AWS.md) |
| **Levantamiento Local** | [Guía Práctica de Levantamiento Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md) |
| **Genesis 4.0.0** | [Baseline y Cambios Genesis 4.0.0](../02_contexto/lineamientos_coe/Integraci%C3%B3n/13_Contenido.md) · [Índice Sesiones Genesis](../02_contexto/lineamientos_coe/INDICE_GENESIS_REUNIONES_COE.md) |
| **Backend Hexagonal** | [Microservicio Hexagonal](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) · [Seguridad en Java](../02_contexto/lineamientos_coe/Integraci%C3%B3n/29_Seguridad%20en%20Java.md) |
| **Tokens Cloud / Legacy** | [Token M2M con Kubernetes (AKS/EKS)](../02_contexto/lineamientos_coe/Integraci%C3%B3n/51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md) · [Token On-Premise](../02_contexto/lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md) |
| **Frontend y MFE** | [MicroFrontends Corporativos](../02_contexto/lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md) · [Arquetipo Angular Hexagonal](../02_contexto/lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md) · [Trazabilidad Unica](../02_contexto/lineamientos_coe/FrontEnd/06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md) · [Buenas Prácticas Pruebas Unitarias](../02_contexto/lineamientos_coe/FrontEnd/08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md) |
| **Gobierno de API** | [RESTful API](../02_contexto/lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md) · [Versionamiento de API](../02_contexto/lineamientos_coe/Gobierno%20de%20API/25_Versionamiento%20de%20API.md) |
| **Seguridad y Observabilidad** | [Security Headers](../02_contexto/lineamientos_coe/CoE%20Seguridad/09_Security%20Headers.md) · [Peer-review](../02_contexto/lineamientos_coe/CoE%20Seguridad/10_Peer-review.md) · [Logging para Observabilidad](../02_contexto/lineamientos_coe/CoE%20Observabilidad/05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md) |
| **DevOps y CI/CD** | [WorkFlow DevOps 2.0](../02_contexto/lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md) · [Branching Model](../02_contexto/lineamientos_coe/CoE%20Devops/14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md) · [CodeQuality](../02_contexto/lineamientos_coe/CoE%20Devops/17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md) · [MFE AWS S3](../02_contexto/lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) · [Pipeline MFE AWS](../02_contexto/lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md) · [Liquibase](../02_contexto/lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md) |
