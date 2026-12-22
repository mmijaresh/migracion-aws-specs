# Stack Tecnológico Corporativo — GESOSIS (Genesis 4.0.0 + AWS To-Be)

> **Propósito:** Define las tecnologías, frameworks, versiones y estándares oficiales aprobados para la plataforma **GESOSIS (HubLean)** en **Amazon Web Services (AWS)**, alineando los lineamientos del CoE Genesis (`02_contexto/lineamientos_coe/`) con la arquitectura de infraestructura **Escala v1.2** y las convenciones del equipo de desarrollo.  
> **Uso:** Guía vinculante para desarrolladores Backend, Frontend, DevOps, Líder Técnico y para la autogeneración de especificaciones técnicas por la IA en `05_historias/`.

---

## 1. Matriz de Tecnologías y Estándares Oficiales

| Capa / Componente | Tecnología Seleccionada | Versión Oficial | Rol, Fuente y Notas Operativas |
| :--- | :--- | :---: | :--- |
| **Lenguaje Backend** | **Java (Eclipse Temurin)** | **25** | Baseline Genesis 4.0.0 ([Integración 13](lineamientos_coe/Integraci%C3%B3n/13_Contenido.md)); build con Maven Wrapper `3.9.9`. |
| **Framework Backend** | **Spring Boot WebFlux + Spring Cloud** | **4.1.1 / 2025.1.4** | Reactor Netty reactivo (**sin servlet ni Tomcat**), Spring Framework `7.0.x`, `parent-spring` / `genesis-bom` `4.0.0` (prohibido mezclar `3.x`), Jackson `3.x` (`tools.jackson`), JUnit `6`. |
| **Frontend Web (MFE + Shell)** | **Angular + Native Federation** | **22.2.6** *(comprobado)* | Standalone + Signals (sin `NgModule`), `esbuild`/ESM, TypeScript `~6.0.0–6.0.3`, **Node.js `>= 24 LTS`** para FE/build (**Node `22 LTS`** para `@itp/itp-cli` v1.5.0), **`pnpm@12.14.0`** (`--frozen-lockfile`, `npm install` prohibido), **Vitest `4.0.18`** (`lcov.info`). *Nota:* Verificado en `package.json` real generado por `itp webapp` (prevalece sobre [FrontEnd 03](lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md) Angular 21). |
| **UI System & Core Corporativo** | **Design System TDP + Core Genesis** | `2.x / 1.x` | `@tdp/st-design-components` (`^2.2.11`, Stencil Web Components con `CUSTOM_ELEMENTS_SCHEMA`), `@tdp/va-core` (`^1.3.7`, `VaEventBus`), `@tdp/ng-commons` *(opcional si se agrega al `package.json`, no viene en la plantilla base)*. Prohibidas librerías UI externas (Material, PrimeNG, Bootstrap). |
| **Base de Datos Relacional (AWS)** | **Amazon Aurora PostgreSQL** | **16.13** *(CONFIRMADO)* | 3 clusters/bases en `dev` según Escala 24x7: `core` (`fija`, `despliegue`, endpoints escritor + lector `-ro`), `soporte` (`sites_inventory`, `pangea`, `ticketera`, vía **RDS Proxy**) y `seguridad` (`security`, **solo vía RDS Proxy**). TLS obligatorio. En local: **PostgreSQL 16** (`postgres:16-alpine`) + H2 exclusivo en `<scope>test</scope>`. |
| **Pool de Conexiones y JPA** | **HikariCP + Hibernate 7 (JPA)** | `BOM 4.0.0` | `spring.jpa.hibernate.ddl-auto: none` obligatorio. Consultas JPA bloqueantes aisladas en `Schedulers.boundedElastic()` bajo carga concurrente en WebFlux ([Integración 17](lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md)). |
| **Migraciones de Base de Datos** | **Liquibase** | Pipeline CoE | Estándar obligatorio CoE DevOps ([A09](lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md), [A10](lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md), [A12](lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)): repos `db-[team]-[bd]-[motor]`, scripts `.sql`, `cfg/db.changelog-root.xml` (`$VERSION`) y *Query Safety Validator*. |
| **Mensajería / Eventos Asíncronos** | **Amazon EventBridge + Amazon SQS (+ DLQ)** | N/A | Bus de eventos interdominio y colas desacopladas por dominio consumidor con DLQ (reemplaza MSK/Kafka según Escala v1.2). Patrón **Transactional Outbox** e idempotencia en consumidor. |
| **SDK AWS en Microservicios** | **AWS SDK for Java v2 (Async)** | `2.29.x+` | Clientes no bloqueantes (`S3AsyncClient`, `S3Presigner`, `SqsAsyncClient`, `EventBridgeAsyncClient` + `netty-nio-client` + `Mono.fromFuture(...)`) en `infrastructure/adapter/out/`. **Prohibido** `spring-cloud-aws-starter-*` 3.x (incompatible con Boot 4.1.1 / Jackson 3). |
| **Almacenamiento de Objetos** | **Amazon S3 (Privado + OAC / Presigned URLs)** | N/A | Bucket SPA/MFEs (CloudFront + OAC), bucket documentos/sustentos (Presigned URLs, cifrado SSE-S3/KMS) y bucket landing SAP/RPA. |
| **Autenticación e Identidad (AuthN)** | **Microsoft Entra ID $\rightarrow$ Amazon Cognito** | OIDC / SAML 2.0 / JWT | Cognito federa identidad con Azure AD de Integratel y emite JWT ligero sin roles de negocio (evita desbordar headers). Soporta `client_credentials` para M2M. |
| **Autorización Aplicativa (AuthZ)** | **Dominio `security` (RDS3 + RBAC)** | N/A | Roles (`ROLE_*`), scopes OAuth2, EECC Unitaria y 17 Jefaturas Territoriales basados en [usuarios.md](../01_glosario/dominios/usuarios.md). |
| **Tokens Legacy On-Premise** | **Genesis Token On-Premise + DynamoDB** | `4.0.0` | `genesis-spring-tokenonpremise-starter` con `provider: aws` (Amazon DynamoDB + AWS Secrets Manager + allowlist de hosts) para SMART/SIROPE ([Integración 50](lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)). |
| **Configuración y Secretos** | **Genesis Config Server + AWS Secrets Manager** | `4.0.0` | Adaptador `aws-secrets-manager` ([Integración 47](lineamientos_coe/Integraci%C3%B3n/47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)), repos `cfg-gesosis-{dev,cert,prod}` (rama `main`), `<app>.yml` sin sufijo `-env`, sintaxis `{secret}ruta#campo`. |
| **Observabilidad y Trazabilidad** | **OTel Collector + Micrometer + JSON Logs** | CoE 04 / 05 | Logs JSON estructurados sin PII ni JWT, fechas UTC ISO-8601 (`Z`), `DEBUG` prohibido en `prod`, stacktrace truncado a 2 KB, correlación con **4 headers UNICA**. |
| **Contenedores y Orquestación** | **Docker + Amazon EKS privado** | **K8s 1.33** | Imagen runtime oficial `eclipse-temurin:25-jre-alpine` (`cfg/Dockerfile`, usuario `10001:20001`, `America/Lima`). Pods en `ms-pool` con IRSA, 1 namespace por dominio, probes `/actuator/health/{liveness,readiness}`. |
| **Calidad y CI/CD** | **Jenkins (GenCLI) + Bitbucket + SonarQube** | CoE DevOps | Backend (`mvn clean verify`): ArchUnit, Checkstyle (`10.23.1`), SpotBugs (`4.9.8.5`) = 0, JaCoCo (`0.8.15`) $\ge 90\%$, `maven-dependency-plugin:3.10.0` (`analyze-only`); **PMD (`3.28.0`)** solo viene en `<reporting>` (ejecutar `./mvnw pmd:check` aparte o agregar a `<build>`). Frontend: ESLint, Vitest (`lcov.info` $\ge 80\%$ MFE / $90\%$ arquetipo). GitFlow 2.0 (`SQUASH`). |

---

## 2. Estándares de Integración y Comunicación

### 2.1 APIs RESTful Sincrónicas (HTTP/S + API First)

* **Principio API First:** Todo contrato OpenAPI (`OAS 3.0.1`) debe definirse **antes** de implementar el controlador ([03_OpenAPI Specification](lineamientos_coe/Gobierno%20de%20API/03_OpenAPI%20Specification.md)). En Genesis 4.0.0 se retiró `genesis-spring-openapi-starter` para reforzar este flujo.
* **Protocolo y Seguridad:** HTTPS / TLS 1.3 en borde (Cloudflare WAF $\rightarrow$ CloudFront / API Gateway $\rightarrow$ NLB interno $\rightarrow$ EKS) y Security Headers obligatorios ([CoE Seguridad 09](lineamientos_coe/CoE%20Seguridad/09_Security%20Headers.md)).
* **Formato de Carga y Fechas:** JSON UTF-8 (`application/json`) en `camelCase` estricto; fechas siempre en **ISO-8601 UTC (`YYYY-MM-DDTHH:mm:ssZ`)**.
* **Límite de payload WebFlux:** `spring.http.codecs.max-in-memory-size` es **256 KB** por defecto ([Integración 13](lineamientos_coe/Integraci%C3%B3n/13_Contenido.md); excederlo puede disparar error `SVR1000`). Todo adjunto o sustento pesado **debe** transferirse directo a S3 vía **Presigned URL**, nunca por JSON ni atravesando API Gateway (timeout máx. 29 s).
* **Nomenclatura de URIs:**
  * Estándar oficial GESOSIS (`A-2` cerrado, alineado a `itp microservice` / `Integración 17` y `CoE DevOps 33`): `/<dominio>/v1/<recurso>` (`security`, `sitesinventory`, `pangea`, `ticketera`, `fija`, `masdespliegue`), sustantivos en plural, `kebab-case` y máximo 2 niveles de profundidad (`/recurso/{id}/subrecurso`). Cualquier prefijo externo de borde queda encapsulado en API Gateway (`P-12`).
* **Headers de Trazabilidad UNICA Obligatorios (Request y Response):**
  * Todo request hacia microservicios Genesis exige `UNICA-ServiceId` (UUID v4 nuevo por petición), `UNICA-PID` (UUID v4 común al flujo/sesión), `UNICA-Application` y `UNICA-User`, además de `Authorization: Bearer <JWT>`.
  * Todo microservicio **debe devolver `UNICA-ServiceId` y `UNICA-PID` en los headers de Response** (incluidos errores `4xx`) y exponerlos en `Access-Control-Expose-Headers` ([22_RESTful API](lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md), [FrontEnd 06](lineamientos_coe/FrontEnd/06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)).
* **Códigos HTTP Oficiales:**
  * `200 OK`: Consulta o actualización exitosa con cuerpo.
  * `201 Created`: Recurso creado exitosamente.
  * `204 No Content`: Eliminación o operación sin cuerpo de respuesta.
  * `400 Bad Request`: Validación Bean Validation o falta de headers UNICA.
  * `401 Unauthorized` / `403 Forbidden`: Token inválido/expirado o falta de permisos RBAC / segregación EECC.
  * `404 Not Found`: Recurso inexistente.
  * `409 Conflict`: Violación de regla de negocio (`RN-*`) o duplicidad.
  * `500 Internal Server Error`: Error no controlado mapeado a `ApiError` estructurado.

### 2.2 Eventos Asíncronos (Amazon EventBridge + Amazon SQS)

* **Bus y Colas:** Bus central `gesosis-event-bus` en **Amazon EventBridge** con enrutamiento por `source` (`gesosis.<dominio>`) hacia colas **Amazon SQS + DLQ** dedicadas por dominio consumidor (con política `sqs:SendMessage` para `events.amazonaws.com`).
* **Convención de `DetailType`:** `<Agregado>.<EventoPasado>.v1` (eventos en tiempo pasado representando hechos ocurridos en el dominio productor).
* **Resiliencia e Idempotencia:**
  * Implementar patrón **Transactional Outbox** en transacciones críticas para garantizar consistencia entre RDS PostgreSQL y EventBridge.
  * Todo consumidor SQS debe ser **idempotente** y conservar la correlación propagando `unicaPid` en la metadata del evento.
  * Configurar reintentos con `RedrivePolicy` hacia la **DLQ** del dominio consumidor.

### 2.3 Integración Híbrida RPA y Sistemas Legacy

* **Robots RPA (Selenium) hacia S3:** Autenticación mediante certificados X.509 de CA corporativa contra **AWS IAM Roles Anywhere + STS**, viajando por **AWS Direct Connect / Site-to-Site VPN** para depositar o leer archivos en S3 landing sin credenciales estáticas.
* **Integración SAP / ETL:** Carga asíncrona vía S3 landing / EventBridge / AWS Lambda / AWS Glue según diseño Escala v1.2.

---

## 3. Almacenamiento de Archivos (Amazon S3)

* **Aislamiento de Buckets:**
  1. **Bucket SPA/MFE (privado con CloudFront OAC):** aloja los artefactos estáticos de `ng-gesosis-shell` y los 6 MFEs remotos (sin acceso público directo).
  2. **Bucket Documentos y Sustentos:** almacena actas, evidencias fotográficas y anexos de obra (`fija`, `despliegue`, `sites_inventory`, `pangea`, `ticketera`), accedidos exclusivamente mediante **S3 Presigned URLs** generadas por cada microservicio.
  3. **Bucket Landing RPA / SAP:** recepción controlada de archivos batch externos que notifican a EventBridge $\rightarrow$ SQS.
* **Estructura lógica de S3 Keys (Sustentos):** `/<dominio>/<tipo-documento>/<año>/<mes>/<codigo-solicitud>/<archivo>` (sin exponer PII en el nombre del objeto).
* **Seguridad:** *Block Public Access* activado en todos los buckets, TLS obligatorio en tránsito y cifrado en reposo **SSE-S3 / AWS KMS (CMK)**.
