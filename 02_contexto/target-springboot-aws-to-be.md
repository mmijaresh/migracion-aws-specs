# Lineamientos del Arquetipo Backend y Frontend en AWS (Punto B - To-Be)

> **Propósito:** Guía técnica vinculante para la autogeneración de especificaciones técnicas en `05_historias/` y la implementación de microservicios **Genesis 4.0.0** (Java 25 / Spring Boot 4.1.1 WebFlux Hexagonal) y MicroFrontends **Angular 22 / Native Federation** sobre AWS.  
> **Documento complementario:** [stack-tecnologico.md](stack-tecnologico.md) y [PROPUESTA_BASE_DESARROLLO_GESOSIS.md](PROPUESTA_BASE_DESARROLLO_GESOSIS.md).

---

## 1. Estándar de Microservicios Genesis 4.0.0 (Hexagonal + WebFlux)

Todo microservicio GESOSIS (`ms-genesis-<dominio>`) nace de la maqueta oficial `cli-genesis-hexagonal` (`itp microservice` $\rightarrow$ Cloud $\rightarrow$ Hexagonal), usando `parent-spring` **4.0.0** y paquete base corporativo **`com.tdp.ms`** ([Integración 17](lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md)).

### 1.1 Estructura del Arquetipo Hexagonal (Validada por ArchUnit)

```text
com.tdp.ms/
│
├── domain/                                       # 100% PURO (cero imports Spring, JPA, Web, AWS SDK)
│   ├── model/                                    # Entidades de dominio inmutables con fábrica X.of(...)
│   ├── exception/                                # Excepciones puras de negocio (*NotFoundException, etc.)
│   └── port/                                     # Puertos de salida (*Repository, *EventPublisherPort, *StoragePort)
│
├── application/                                  # Orquestación pura (depende solo de domain y @Service)
│   ├── port/                                     # Puertos de entrada (*UseCase)
│   └── service/                                  # Implementaciones (*UseCaseImpl) — sin DTOs ni *Entity
│
└── infrastructure/                               # Adaptadores tecnológicos, configuración y Spring Boot
    ├── <Dominio>Application.java                 # @SpringBootApplication(scanBasePackages = "com.tdp.ms")
    ├── config/                                   # Configuración de seguridad JWT, WebClient, AWS SDK v2, HikariCP
    └── adapter/
        ├── in/
        │   ├── rest/
        │   │   ├── controller/                   # WebFlux @RestController + @Valid (delega en *UseCase)
        │   │   ├── dto/request/                  # Records inmutables con jakarta.validation y trim()
        │   │   ├── dto/response/                 # Records públicos del contrato (nunca exponer *Entity)
        │   │   ├── mapper/                       # *HttpMapper (Request <-> Domain <-> Response)
        │   │   └── exception/                    # GlobalExceptionHandler -> ApiError + status HTTP
        │   └── messaging/                        # Consumidores SQS idempotentes (si aplica)
        └── out/
            ├── persistence/
            │   └── jpa/                          # *Entity, *JpaRepository, *PersistenceMapper, *PersistenceAdapter
            ├── messaging/                        # Publicadores EventBridgeAsyncClient (Mono.fromFuture)
            ├── storage/                          # Adaptadores S3AsyncClient / S3Presigner (Presigned URLs)
            └── client/                           # WebClient reactivo (hacia dominio security o legacy On-Premise)
```

### 1.2 Reglas de Oro del Hexágono (Bloqueantes en Build)

* **Frontera ArchUnit (`HexagonalArchitectureTest`):**
  1. `domain` y `application` **no importan** `org.springframework.web`, `jakarta.persistence`, `software.amazon.awssdk`, `*Request`, `*Response`, `*Entity` ni `GenesisException`.
  2. `*Controller` solo llama al puerto `*UseCase` y al `*HttpMapper`; nunca a `*UseCaseImpl` ni `*JpaRepository`.
  3. Todo `@RequestBody` exige `@Valid`.
  4. Todo método de lectura/escritura bloqueante sobre Hibernate/JPA 7 bajo carga concurrente en WebFlux debe aislarse en `Schedulers.boundedElastic()`.
* **Calidad y Compilación (`mvn clean verify`):**
  * **Checkstyle (`3.6.0` / `10.23.1`):** Google Java Style, línea $\le 120$ caracteres, sin star-imports, Javadoc en métodos `public` (excepto `@Override`/`@Test`).
  * **SpotBugs (`4.9.8.5`):** activo en `<build>` con **0 defectos permitidos** (`spotbugs-exclude.xml`).
  * **JaCoCo (`0.8.15`):** cobertura mínima obligatoria **$\ge 90\%$** (`INSTRUCTION`, `LINE` y `BRANCH`, más resumen bloqueante vía `antrun` en `test`), con pruebas espejo en `domain`, `application`, `controller`, `@DataJpaTest`, `contract` y `HexagonalArchitectureTest`.
  * **PMD (`maven-pmd-plugin 3.28.0`):** definido en `parent-spring 4.0.0` y en `<reporting>`, pero **no** vinculado en `<build><plugins>`; ejecutar explícitamente `./mvnw pmd:check` o agregarlo al `<build>` si el equipo lo requiere como gate local.
  * **Dependencias (`maven-dependency-plugin 3.10.0`):** `analyze-only` con `failOnWarning=true`; declarar `org.postgresql:postgresql` en `<scope>runtime</scope>` e incluirlo en `<ignoredUnusedDeclaredDependencies>`.
  * **Configuración `/cfg` (`cfg/devops.properties`):** verificar que `package=aws_ecr` y `delivery=aws_eks` queden activos en `dev`, `cert` y `prod` (el arquetipo generado hoy deja activos `maven_docker`/`azure_aks` por defecto).

---

## 2. Convenciones de APIs REST, Trazabilidad y Seguridad

1. **Rutas y Versionamiento:**
   * Formato de recursos en plural y `kebab-case`, máximo 2 niveles (`/v1/<recurso>/{id}/<subrecurso>`), sin verbos en la URI.
   * Incrementar versión mayor (`v1` $\rightarrow$ `v2`) ante cambios incompatibles ([25_Versionamiento de API](lineamientos_coe/Gobierno%20de%20API/25_Versionamiento%20de%20API.md)).
2. **Contratos JSON y Validación:**
   * Atributos estrictamente en `camelCase` y fechas en UTC ISO-8601 (`Z`).
   * Validación en records `*Request` mediante `jakarta.validation` (`@NotBlank`, `@NotNull`, `@Size`, `@DecimalMin`).
3. **Headers UNICA y JWT en Toda Petición:**
   * **Entrada obligatoria:** `Authorization: Bearer <JWT Cognito>`, `UNICA-ServiceId` (UUID v4 único por llamada), `UNICA-PID` (UUID v4 único por flujo/sesión), `UNICA-Application` y `UNICA-User`.
   * **Salida obligatoria:** Todo microservicio **debe retornar** `UNICA-ServiceId` y `UNICA-PID` en las cabeceras de respuesta HTTP (incluso en errores `4xx`) y exponerlos en `Access-Control-Expose-Headers`.
   * **Propagación saliente:** En llamadas backend $\rightarrow$ backend (`WebClient`), mantener el mismo `UNICA-PID` y generar un nuevo `UNICA-ServiceId`.
4. **Seguridad de Bordes y Errores:**
   * Cada microservicio valida firma JWKS de Cognito, emisor, audiencia y expiración aunque API Gateway ya lo haya validado (`SecurityWebFilterChain`).
   * **Segregación EECC (`RN-GLO-002`):** Los casos de uso aplican el filtro de empresa colaboradora tomando `eeccId` del contexto autenticado (`security`), ignorando cualquier parámetro manipulable desde el cliente.
   * **Manejo de Errores:** Centralizado en `GlobalExceptionHandler` devolviendo `ApiError` tipificado mientras se resuelve la portabilidad AWS de `ms-genesis-catalogerror` ([Integración 43](lineamientos_coe/Integraci%C3%B3n/43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md)).

---

## 3. Persistencia Amazon Aurora PostgreSQL 16.13 y Migraciones Liquibase

* **Topología de Datos en AWS (Confirmado Escala 24x7):**
  * **Cluster `core` (`Aurora PostgreSQL 16.13`):** aloja `fija` y `despliegue` (endpoint escritor + lector `-ro` para separación de lecturas).
  * **Cluster `soporte` (`Aurora PostgreSQL 16.13` + RDS Proxy):** aloja `sites_inventory`, `pangea` y `ticketera`.
  * **Cluster `seguridad` (`Aurora PostgreSQL 16.13` + RDS Proxy):** aloja exclusivamente `security` (acceso exclusivo vía RDS Proxy).
  * Conexión obligatoria con **TLS** en AWS; en desarrollo local se utiliza **PostgreSQL 16** en Docker y H2 únicamente en `<scope>test</scope>`.
* **Reglas de Esquema y Entidades:**
  * Aislamiento estricto por base de datos/esquema y usuario de mínimos privilegios: **prohibido** hacer JOINs o accesos directos a tablas de otro dominio.
  * Tablas y columnas en `snake_case` (tablas en plural) con columnas de auditoría estándar (`fecha_creacion`, `usuario_creacion`, `fecha_modificacion`, `estado_registro`).
  * `spring.jpa.hibernate.ddl-auto: none` y `spring.sql.init.mode: ${SQL_INIT_MODE:never}` en `application.yml`; sin `driver-class-name` fijo ni credenciales hardcodeadas.
  * Pool **HikariCP** parametrizado (`maximum-pool-size`, `minimum-idle`, `connection-timeout`, `idle-timeout`, `max-lifetime`) acorde a [Integración 20](lineamientos_coe/Integraci%C3%B3n/20_LINEAMIENTOS.md) y al uso de RDS Proxy.
* **Migraciones Liquibase (`CoE Devops A09 / A10 / A12`):**
  * Todo DDL/DML versionado se gestiona como scripts **`.sql`** en repositorios independientes `db-[team]-[bd]-[motor]` bajo `src/scripts/<version>/` con cabecera obligatoria `--liquibase formatted sql` + `--changeset autor:id` (sin ella el validador dispara `R-INJ-001`), `cfg/db.changelog-root.xml` (`$VERSION` intacto) y `secret:LIQUIBASE-*` en `cfg/liquibase.properties`, validados por el **Query Safety Validator**.
  * Creación de bases, esquemas, roles y `GRANT`/`CREATE USER` corresponden a aprovisionamiento de infraestructura/DBA (no a scripts Liquibase, pues `R-SEC-001`/`R-SEC-002` bloquean el pipeline).
  * No fijar `driver-class-name: org.postgresql.Driver` en el `application.yml` base cuando se ejecuten pruebas con H2. Liquibase es el estándar único del proyecto.

---

## 4. Servicios Cloud AWS y Config Server en Genesis 4.0.0

* **Config Server y Secretos (`Integración 47 v2.0`):** En EKS (`dev`, `cert`, `prod`), `ms-genesis-configserver` resuelve los archivos `<app>.yml` (sin sufijo `-env`, rama `main` de `cfg-gesosis-<env>`) activando `genesis.configserver.secrets.provider=aws-secrets-manager` con rol IRSA y placeholders `{secret}gesosis/<dominio>/database#<campo>`.
* **AWS SDK v2 Asíncrono (Integración S3, EventBridge, SQS):**
  * **Prohibido** usar `spring-cloud-aws-starter-*` 3.x por conflicto con Spring Boot 4.1.1 / Jackson 3.
  * Usar `software.amazon.awssdk` v2 (`s3`, `sqs`, `eventbridge`, `netty-nio-client`) encapsulado en adaptadores de salida con `Mono.fromFuture(...)` y credenciales automáticas vía **IRSA** en EKS (sin llaves estáticas ni acoplamiento obligatorio a un entorno local específico).
* **Evidencias y Archivos Pesados:** Presigned URLs temporales de S3 con límite de tamaño y tipo MIME; nunca transferir archivos binarios pesados por API Gateway o memoria Netty (`> 256 KB`).
* **APIs Legacy On-Premise:** `WebClient` reactivo + `genesis-spring-tokenonpremise-starter` (`provider: aws` sobre DynamoDB + Secrets Manager + `allowed-hosts`) según [Integración 50](lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md).

---

## 5. Estándar Frontend: App Shell + MicroFrontends Angular

* **Composición:** **1 App Shell Host único** (`ng-gesosis-shell`) + **6 MFEs remotos independientes** (`ng-gesosis-mf-{security,sitesinventory,pangea,ticketera,fija,masdespliegue}`) con **Native Federation** (`esbuild` / ESM) y `pnpm 12.x` (`--frozen-lockfile`).
* **Arquitectura Interna Hexagonal por Dominio/Feature:** El arquetipo Angular 22 real (`ng-genesis-mf-archetype`) organiza los módulos bajo **`src/app/domains/<dominio>/`** con capas **`domain/`** (`models/`, `ports/` sin Angular/HTTP), **`application/`** (`use-cases/`), **`infrastructure/`** (`adapters/`) y **`presentation/`** (`pages/`, `<dominio>.routes.ts`), además de `core/` y `shared/`. *(Nota: `eslint.config.mjs` del arquetipo no incluye `no-restricted-imports` de fábrica; agregar las reglas de frontera si se desea bloqueo automático en `pnpm run lint`).*
* **SonarQube y DevOps Frontend:** El arquetipo genera `sonar-project.properties` en raíz (para `sonar-scanner-npm`) y `cfg/sonar.properties` en `/cfg` (requerido limpiar `sonar.projectKey` y los placeholders de `cfg/devops.properties` antes de `dev`/`cert`/`prod`).
* **Comunicación y Trazabilidad:**
  * **Shell $\leftrightarrow$ MFE:** `props` y callbacks; **MFE $\leftrightarrow$ MFE:** exclusivamente **`VaEventBus`** (`@tdp/va-core`) o `CustomEvent` tipado (**prohibido** `localStorage`/`sessionStorage` como bus de eventos).
  * Interceptor HTTP centralizado inyectando `Authorization: Bearer <JWT>` y los 4 headers `UNICA-*`.
  * Pruebas con **Vitest `4.0.18`** emitiendo **`coverage/lcov.info`** y `coverage/sonar-reporter.xml` para SonarQube.
