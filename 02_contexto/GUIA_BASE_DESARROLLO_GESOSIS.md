# Propuesta Base de Desarrollo e Ingeniería — GESOSIS (Genesis 4.0.0 + AWS Escala 24x7)

> **Fecha:** 2026-12-09  
> **Versión:** 1.1 (Propuesta oficial consolidada de arranque técnico del equipo GESOSIS)  
> **Ubicación en el repositorio:** `02_contexto/` *(junto a [stack-tecnologico.md](stack-tecnologico.md), [target-springboot-aws-to-be.md](target-springboot-aws-to-be.md) y la guía operativa [GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md](GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md))*.  
> **Propósito:** Establecer la línea base única, prescriptiva y respaldada por la documentación oficial del repositorio para iniciar y escalar el desarrollo de **GESOSIS**, unificando:
> 1. La arquitectura Cloud AWS definida por **Escala 24x7** (`us-east-1`).
> 2. Los lineamientos oficiales del **CoE Genesis 4.0.0** (`02_contexto/lineamientos_coe/`).
> 3. El comportamiento real verificado de los arquetipos generados por **`@itp/itp-cli` (`1.5.0`)**.
> 4. El flujo operativo para construir software a partir de las Historias de Usuario de **`migracion-aws-specs`**.

---

## 0. Convención de Lectura

* **`CONFIRMADO`:** Respaldado por Escala 24x7, los lineamientos CoE (`02_contexto/lineamientos_coe/`) o verificación directa del arquetipo Genesis 4.0.0; es vinculante para todo el equipo.
* **`POR DEFINIR / POR COMPROBAR`:** Punto técnico, de nomenclatura o de infraestructura que requiere confirmación formal del Líder Técnico (LT), CoE Genesis, Integratel o Escala 24x7. Ningún desarrollador ni asistente de IA debe asumir una respuesta por su cuenta.

---

## 1. Organización Documental (`02_contexto/` vs `06_docs/`)

Conforme a [README.md](../README.md) y [AGENTS.md](../AGENTS.md), el repositorio separa estrictamente las responsabilidades por carpeta:

| Carpeta | Propósito Oficial | Qué corresponde alojar aquí |
|---|---|---|
| **`02_contexto/`** | **Arquitectura Cloud Target, Stack, Lineamientos CoE y Flujos de Negocio** | Toda la documentación de ingeniería de **GESOSIS**: [stack-tecnologico.md](stack-tecnologico.md), [target-springboot-aws-to-be.md](target-springboot-aws-to-be.md), [GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md](GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md), esta Propuesta Base, `lineamientos_coe/`, `flujos/` y `matrices/`. |
| **`06_docs/`** | **Documentación del Framework de Historias de Usuario** | Únicamente arquitectura y reportes ejecutivos del *Framework Hub Lean Docs-as-Code* (`ARQUITECTURA_SISTEMA_HISTORIAS_USUARIO.md`, tableros del framework). |

**Regla operativa:** Toda guía arquitectónica, de desarrollo y de levantamiento local del proyecto GESOSIS vive en **`02_contexto/`**, garantizando que tanto desarrolladores como agentes de IA lean una sola fuente técnica coherente al implementar o generar especificaciones técnicas en `05_historias/`.

---

## 2. Jerarquía de Fuentes y Equivalencias Azure $\rightarrow$ AWS

Ante cualquier diferencia entre documentos, se aplica este orden estricto de precedencia:

1. **Infraestructura Escala 24x7 (`us-east-1`):** rige red, cómputo EKS, clusters **Aurora PostgreSQL 16.13**, RDS Proxy, Cognito, S3, EventBridge/SQS y ambientes.
2. **Lineamientos CoE Genesis (`02_contexto/lineamientos_coe/`) y Arquetipos Reales (`itp-cli`):** rigen estándares de programación, API First, trazabilidad UNICA, seguridad, observabilidad, Liquibase y DevOps. En detalles donde el texto de un lineamiento CoE quede por detrás de la versión real que descarga `itp-cli`, se documenta explícitamente la diferencia en la **Sección 4**.
3. **Contratos y Documentos Técnicos Rectores (`02_contexto/`):** [stack-tecnologico.md](stack-tecnologico.md), [target-springboot-aws-to-be.md](target-springboot-aws-to-be.md) y esta propuesta.
4. **Catálogos Funcionales SSOT (`01_glosario/`, `02_contexto/flujos/` y `05_historias/`):** vocabulario ubicuo, roles RBAC, reglas de negocio `RN-*` / `MSG-*` y criterios BDD.

### Equivalencias Oficiales CoE (Azure $\rightarrow$ AWS en GESOSIS)

| Servicio mencionado en CoE (Azure) | Equivalente Oficial en GESOSIS (AWS Escala 24x7) | Respaldo / Fuente |
|---|---|---|
| AKS | **Amazon EKS 1.33 privado** (`ms-pool` y `add-ons-pool`, 1 namespace por dominio) | Escala 24x7 + [Integración 37](lineamientos_coe/Integraci%C3%B3n/37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md) |
| ACR / Artifactory Docker | **Amazon ECR** (`package=aws_ecr` en `cfg/devops.properties`) | [Integración 17](lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) |
| Azure Key Vault | **AWS Secrets Manager** (`genesis.configserver.secrets.provider=aws-secrets-manager`) | [Integración 13](lineamientos_coe/Integraci%C3%B3n/13_Contenido.md) · [Integración 47](lineamientos_coe/Integraci%C3%B3n/47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md) |
| Azure API Management (APIM) | **Amazon API Gateway** (detrás de Cloudflare WAF + CloudFront) | Escala 24x7 + [22_RESTful API](lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md) |
| Azure Blob Storage / Static Web Apps | **Amazon S3 privado + CloudFront con OAC** (2 distribuciones: Shell SPA y MFE CORS) | [CoE Devops 21](lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) · [CoE Devops 22](lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md) |
| Entra ID como emisor directo | **Microsoft Entra ID (Integratel) federado con Amazon Cognito** | Escala 24x7 |
| Azure Service Bus / Event Grid | **Amazon EventBridge + Amazon SQS (+ DLQ)** | Escala 24x7 |
| Azure Database for PostgreSQL | **Amazon Aurora PostgreSQL 16.13** (3 clusters: `core`, `soporte`, `seguridad` + **RDS Proxy**) | Escala 24x7 (`dev` confirmado) |
| Azure Table Storage (`Token On-Prem`) | **Amazon DynamoDB** (`genesis.oauth.onpremise.provider: aws`) | [Integración 50](lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md) |
| Azure Monitor | **Telemetría JSON Genesis + OTel Collector DaemonSet + CloudWatch / SNS** | [Observabilidad 04](lineamientos_coe/CoE%20Observabilidad/04_Lineamientos%20de%20Observabilidad.md) · [Observabilidad 05](lineamientos_coe/CoE%20Observabilidad/05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md) |

---

## 3. Arquitectura Target en AWS (Escala 24x7) y Reglas DDD

```mermaid
flowchart TB
    USR(["🟢 Usuario Integratel / EECC"])
    RPA(["🟢 Robot RPA Selenium"])
    SAP(["🟢 SAP / Legacy On-Premise"])

    subgraph EDGE ["Perímetro y Entrega (Escala 24x7)"]
        CFWAF["Cloudflare WAF"]
        CDNFE["CloudFront Frontend: Shell SPA + MFE CORS"]
        S3FE["S3 Privado OAC: Shell y 6 MFEs"]
        CDNAPI["CloudFront APIs"]
        APIGW["API Gateway: Valida JWT Cognito"]
    end

    subgraph ID ["Identidad Federada"]
        AAD["Azure AD / Entra ID Integratel"]
        COG["Amazon Cognito: AuthN + JWT Ligero"]
    end

    subgraph VPC ["VPC Privada us-east-1"]
        NLB["NLB Interno"]
        subgraph EKS ["Amazon EKS 1.33 (ms-pool)"]
            SEC["ns: security"]
            SIT["ns: sites-inventory"]
            PAN["ns: pangea"]
            TIC["ns: ticketera"]
            FIJ["ns: fija"]
            DES["ns: despliegue"]
            CFGS["Config Server 4.0.0 (aws-secrets-manager)"]
        end
        PROXY["RDS Proxy"]
        RDS1[("Aurora PG 16.13 core: escritor + lector -ro")]
        RDS2[("Aurora PG 16.13 soporte: sites_inventory, pangea, ticketera")]
        RDS3[("Aurora PG 16.13 seguridad: security")]
    end

    subgraph AWS ["Servicios Gestionados AWS"]
        SM["Secrets Manager + KMS CMK"]
        DDB["DynamoDB: Token On-Prem SMART/SIROPE"]
        EB["EventBridge: bus interdominio"]
        SQS["SQS + DLQ por dominio"]
        S3DOC["S3 Documentos (Presigned URLs) y S3 Landing SAP/RPA"]
        OTEL["OTel Collector DaemonSet + CloudWatch"]
    end

    USR --> CFWAF
    CFWAF --> CDNFE --> S3FE
    CFWAF --> CDNAPI --> APIGW --> NLB
    USR -.->|"OIDC / SAML 2.0"| COG
    COG -.->|"Valida usuario activo"| AAD
    NLB --> SEC & SIT & PAN & TIC & FIJ & DES
    FIJ & DES --> RDS1
    SIT & PAN & TIC --> PROXY --> RDS2
    SEC --> PROXY --> RDS3
    SEC & SIT & PAN & TIC & FIJ & DES -.-> CFGS -.-> SM
    FIJ & DES -.-> DDB
    SEC & SIT & PAN & TIC & FIJ & DES -.-> EB -.-> SQS
    SEC & SIT & PAN & TIC & FIJ & DES --> S3DOC
    RPA -->|"IAM Roles Anywhere X.509"| S3DOC
    SAP --> S3DOC
    EKS --> OTEL
```

### 3.1 Reglas Arquitectónicas Inmutables

1. **Aislamiento estricto por Dominio (DDD):** Cada uno de los 6 dominios tiene su propio namespace EKS, microservicio (`ms-<org>-<dominio>`), MFE remoto y base/esquema en Aurora PostgreSQL. **Prohibido crear monolitos** (`ms-genesis-gesosis` o `ng-genesis-mf-gesosis`); únicamente la App Shell es única para toda la plataforma.
2. **Cero acceso cruzado entre bases de datos:** Ningún microservicio lee ni escribe en tablas o esquemas de otro dominio aunque compartan cluster (`core` o `soporte`). Toda integración ocurre vía API REST o **EventBridge + SQS**.
3. **Identidad vs Autorización:** Integratel gestiona el ciclo de vida del usuario en **Entra ID**; Cognito solo autentica y emite un JWT ligero; el dominio **`security`** gobierna los ~200 roles, 14 `ROLE_*`, 11 scopes, 17 Jefaturas Territoriales y `EECC Unitaria` catalogados en [usuarios.md](../01_glosario/dominios/usuarios.md).

### 3.2 Mapa Oficial de Dominios, Infraestructura y Nomenclatura de Repositorios

Siguiendo `itp microservice` (`ms-<organización>-<nombre>`, solo letras minúsculas `^[a-z][a-z]+$`, [15_ITP CLI](lineamientos_coe/Integraci%C3%B3n/15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md)) y [11_Nomenclatura repositorio (Bitbucket)](lineamientos_coe/CoE%20Devops/11_Nomenclatura%20repositorio%20%28Bitbucket%29.md) (`ng-<nombre_proyecto>-<nombre_repositorio>` con `<nombre_proyecto> = gesosis`), los repositorios oficiales del proyecto quedan definidos así:

| Orden Salida | Dominio | Namespace EKS | Cluster Aurora PG 16.13 / Acceso | Esquema / BD | Repositorio Backend (`ms-genesis-*`) | Repositorio Frontend (`ng-gesosis-*`) |
|:-:|:---|:---|:---|:---|:---|:---|
| Transversal | **App Shell (Host Único)** | S3 + CloudFront | N/A | N/A | N/A | **`ng-gesosis-shell`** |
| **1** | **Security / AuthZ** | `security` | `seguridad` (**solo vía RDS Proxy**) | `security` | **`ms-genesis-security`** | **`ng-gesosis-mf-security`** |
| **2** | **Sites Inventory** | `sites-inventory` | `soporte` (**vía RDS Proxy**) | `sites_inventory` | **`ms-genesis-sitesinventory`** | **`ng-gesosis-mf-sitesinventory`** |
| **3** | **PangeaCo** | `pangea` | `soporte` (**vía RDS Proxy**) | `hist_pangeaco` | **`ms-genesis-pangea`** | **`ng-gesosis-mf-pangea`** |
| **4** | **Ticketera** | `ticketera` | `soporte` (**vía RDS Proxy**) | `ticketera` | **`ms-genesis-ticketera`** | **`ng-gesosis-mf-ticketera`** |
| **5** | **Red Fija** | `fija` | `core` (**escritor + lector `-ro`**) | `fija` | **`ms-genesis-fija`** | **`ng-gesosis-mf-fija`** |
| **5** | **+Despliegue** | `despliegue` | `core` (**escritor + lector `-ro`**) | `despliegue` | **`ms-genesis-masdespliegue`** | **`ng-gesosis-mf-masdespliegue`** |
| Plataforma | **Config Server + Configs** | EKS (`ms-pool`) | N/A | N/A | **`ms-genesis-configserver`** + **`cfg-gesosis-{dev,cert,prod}`** | N/A |
| Plataforma | **Migraciones Liquibase** | Pipeline Jenkins | Todos los clusters | Todos | `db-gesosis-<dominio>-postgresql` *(6 repositorios, 1 por dominio)* | N/A |

---

## 4. Lineamientos CoE vs Realidad Empírica de `itp-cli` (`1.5.0`)

Para evitar sorpresas o alucinaciones al crear proyectos, esta sección contrasta **lo que documenta el CoE** frente a **lo que realmente generan los arquetipos oficiales de `@itp/itp-cli@1.5.0` hoy**, indicando la acción obligatoria del equipo.

### 4.1 Backend (`itp microservice` $\rightarrow$ `cli-genesis-hexagonal`)

| Aspecto | Qué dicen los lineamientos CoE | Qué genera realmente `itp microservice` hoy | Acción obligatoria en GESOSIS |
|---|---|---|---|
| **Baseline Maven & Java** | Java 25, Maven 3.9.9, Boot 4.1.1 WebFlux, Cloud 2025.1.4, Jackson 3, `parent-spring 4.0.0`, SpotBugs activo, `maven-dependency-plugin 3.10.0` ([Integración 13](lineamientos_coe/Integraci%C3%B3n/13_Contenido.md) y [17](lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md)). | Coincide al 100%: `parent-spring 4.0.0`, `jacoco-maven-plugin 0.8.15` ($\ge 90\%$ en `INSTRUCTION`/`LINE`/`BRANCH`), `maven-checkstyle-plugin 3.6.0` (Checkstyle `10.23.1`), `spotbugs-maven-plugin 4.9.8.5`, `maven-enforcer-plugin 3.5.0`, `maven-dependency-plugin 3.10.0` (`analyze-only`), hook `.githooks/pre-push`. | Ejecutar `./mvnw clean verify` antes de cada push y declarar drivers JDBC/starters SPI en `<ignoredUnusedDeclaredDependencies>`. |
| **PMD (`maven-pmd-plugin`)** | [Integración 04](lineamientos_coe/Integraci%C3%B3n/04_Framework%20Genesis.md) lista PMD como herramienta de análisis estático del framework. | `parent-spring 4.0.0` gestiona `maven-pmd-plugin 3.28.0` y la plantilla lo incluye **solo en `<reporting>`** (`mvn site`), **no en `<build><plugins>`**. Por tanto `mvn clean verify` **no corre PMD**. | Ejecutar explícitamente `./mvnw pmd:check` como verificación complementaria o definir con el LT si se vincula al `<build>`. |
| **Despliegue Cloud en `cfg/devops.properties`** | [Integración 17](lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) indica que el arquetipo viene configurado para AWS (`aws_ecr` y `aws_eks`). | La maqueta generada hoy trae **`maven_docker` y `azure_aks` activos**, y **`aws_ecr` / `aws_eks` comentados** en `dev`, `cert` y `prod`. | **Obligatorio** editar `cfg/devops.properties` en todo `ms-genesis-*` para activar `aws_ecr` y `aws_eks` (comentando Azure) antes de crear jobs Jenkins. |
| **SonarQube en `cfg/sonar.properties`** | `CodeQuality` obligatorio en `cert` ([CoE Devops 17](lineamientos_coe/CoE%20Devops/17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md)). | El archivo generado incluye `maven.test.skip=true` y `sonar.host.url=http://tdpsonarqubeadprod.eastus2.cloudapp.azure.com:9000`. | Confirmar con DevOps en el primer pipeline si Jenkins sobreescribe `sonar.host.url` hacia `https://sonarqube.genesiswebapps.net` o si debe actualizarse en `/cfg`. |
| **Configuración inicial de BD (`application.yml`)** | [Integración 20](lineamientos_coe/Integraci%C3%B3n/20_LINEAMIENTOS.md) exige HikariCP parametrizado, credenciales fuera de Git y cero `ddl-auto`. | La plantilla trae H2 en `runtime`, `driver-class-name: org.h2.Driver` fijo, `sql.init.mode: always`, `h2.console.enabled: true` y `spring.config.import` comentado. | Mover H2 a `<scope>test</scope>`, añadir `org.postgresql:postgresql` en `runtime`, quitar `driver-class-name` fijo, configurar bloque `hikari`, fijar `ddl-auto: none` y `SQL_INIT_MODE:never`, y activar `spring.config.import: optional:configserver:...`. |
| **Ejemplos `curl` UNICA** | [22_RESTful API](lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md) exige `UNICA-ServiceId` único por petición y distinto de `UNICA-PID`. | El ejemplo `curl` de [Integración 17](lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) repite por error el mismo UUID en ambos headers. | Usar **siempre UUIDs v4 distintos** entre `UNICA-ServiceId` (por request) y `UNICA-PID` (por flujo/sesión). |
| **Escaneo de secretos y supresiones (`gitleaks`)** | DevSecOps exige prevenir fuga de secretos desde pre-commit y gestionar supresiones OWASP. | `cli-genesis-generico` (MVC) trae `.pre-commit-config.yaml` (`gitleaks`) y `dependency-check-suppression.xml`, pero **`cli-genesis-hexagonal` no los incluye**. | Añadir `.pre-commit-config.yaml` (`gitleaks`) y `dependency-check-suppression.xml` al inicializar cada `ms-genesis-*` hexagonal. |

### 4.2 Frontend (`itp webapp` $\rightarrow$ App Shell y MFE Angular)

| Aspecto | Qué dicen los lineamientos CoE | Qué genera realmente `itp webapp` hoy | Acción obligatoria en GESOSIS |
|---|---|---|---|
| **Versiones Angular, Node y pnpm** | [FrontEnd 03](lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md) y [13](lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md) documentan Angular 21; [15_ITP CLI](lineamientos_coe/Integraci%C3%B3n/15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md) valida `@itp/itp-cli@1.5.0` en Node 22. | Los `package.json` reales generados por `itp webapp` usan **Angular `^22.2.6`**, `@angular-architects/native-federation ^22.2.5`, **`packageManager: pnpm@12.14.0`**, **TypeScript `~6.0`**, **Vitest `4.0.18`** (`coverage-v8` + `vitest-sonar-reporter`) y **`.nvmrc = 24`** (`node >= 24.0.0`). | Usar **`nvm`** para operar **`@itp/itp-cli@1.5.0` en Node 22 LTS** (estándar `15_ITP CLI`) y **Node 24 LTS + `pnpm 12.x`** para todo desarrollo/build Frontend. |
| **Estructura Hexagonal y ESLint** | [FrontEnd 03](lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md) describe `src/app/features/<feature>/ui/` con bloqueo ESLint `no-restricted-imports`. | El arquetipo real (`ng-genesis-mf-archetype`) genera **`src/app/domains/<dominio>/`** con **`domain/`**, **`application/`**, **`infrastructure/`** y **`presentation/`**; además, **`eslint.config.mjs` NO trae reglas `no-restricted-imports`** configuradas. | Adoptar la estructura real `src/app/domains/<dominio>/{domain,application,infrastructure,presentation}/` y añadir reglas `no-restricted-imports` en `eslint.config.mjs` para proteger el corte hexagonal en `pnpm run lint`. |
| **Librerías `@tdp/*`** | Se suelen citar `@tdp/st-design-components`, `@tdp/va-core` y `@tdp/ng-commons`. | El arquetipo real incluye **`@tdp/st-design-components ^2.2.11`** y **`@tdp/va-core ^1.3.7`**, pero **no incluye `@tdp/ng-commons`**. | Usar `@tdp/st-design-components` y `@tdp/va-core`; instalar `@tdp/ng-commons` solo si un requerimiento concreto lo demanda. |
| **Gestión de `.npmrc`** | [15_ITP CLI](lineamientos_coe/Integraci%C3%B3n/15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md) y [16](lineamientos_coe/Integraci%C3%B3n/16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md) exigen `@itp:registry=.../genesis-npm-dev/` y no subir tokens a Git; [FrontEnd 13](lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md) lista `.npmrc` en la raíz del repo. | `itp webapp` crea un **`.npmrc` dentro del repo SIN credenciales** (con `@tdp:registry=.../genesis-npm-dev/` y flags de `pnpm`/`esbuild`: `auto-install-peers`, `only-built-dependencies[]=esbuild`). Las credenciales `_auth` van en `~/.npmrc` del desarrollador apuntando a `genesis-npm-dev` y al registro de mesa (`gesosis-npm-dev` o `genesis-npm-prod`). | **Conservar** el `.npmrc` sin tokens dentro del repo (necesario para `pnpm`/`esbuild`) y **prohibir** guardar `_auth` o emails dentro de él; los tokens viven únicamente en el `.npmrc` personal del desarrollador. |
| **SonarQube y `cfg/devops.properties`** | [FrontEnd 13](lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md) cita `cfg/sonar-project.properties` (cobertura $\ge 80\%$); [CoE Devops 21](lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) cita `cfg/sonar.properties`. | El arquetipo genera **ambos**: `sonar-project.properties` en raíz (para `pnpm run sonar:scan`) y `cfg/sonar.properties` en `/cfg`, pero con **`sonar.projectKey` sin renombrar** (`ng-genesis-mf-archetype`) y **`cfg/devops.properties`** con placeholders en `cert`/`prod` (`mimovistarsuperapp-npm-*`, `dist/webview`, bucket `ng-genesis-mf-demo`). | Actualizar `sonar.projectKey` en ambos archivos de Sonar y sanear `cfg/devops.properties` (`bucket`, `sourcePaths`, `destinationPrefix`, comandos `cert`/`prod` y `KEY=web` en GenCLI) antes de configurar Jenkins. |

---

## 5. Estándar Técnico de Desarrollo en GESOSIS

### 5.1 API First, Seguridad JWT/AuthZ y Trazabilidad UNICA

1. **API First (`Gobierno de API 03`, `22`, `25`):** Todo endpoint se especifica primero en **OpenAPI 3.0.1** (en Genesis 4.0.0 se retiró `genesis-spring-openapi-starter`). URIs con sustantivos en plural, máximo 2 niveles, atributos JSON en `camelCase` y fechas siempre en **UTC ISO-8601 (`Z`)**.
2. **Límite de cuerpo en WebFlux (`Integración 13`):** `spring.http.codecs.max-in-memory-size` es **256 KB** por defecto (superarlo puede lanzar `SVR1000`). Todo archivo o sustento pesado se sube/descarga directamente contra **Amazon S3 mediante Presigned URLs** temporales (evita también el timeout de 29 s de API Gateway).
3. **Patrón de Identidad y Autorización (*Lightweight JWT + AuthZ en `security`*):**
   * **Cognito** emite JWT ligero validando la identidad activa contra Azure AD (sin incrustar los ~200 roles ni 17 jefaturas en el token para no superar el límite de ~8 KB de cabeceras HTTP en CloudFront/API Gateway/Netty).
   * La **App Shell** consulta al dominio `security` para obtener el perfil completo de sesión (roles, scopes, empresa colaboradora, atributos de firma/presupuesto y menú autorizado).
   * Todo microservicio valida firma JWKS, emisor y expiración del JWT (`SecurityWebFilterChain`) aunque API Gateway lo haya validado, y aplica las reglas de segregación de datos (ej. `RN-GLO-002` por `eeccId`) directamente en capa `application` desde el contexto autenticado.
4. **Los 4 Headers UNICA en Request y Response (`22_RESTful API` + `FrontEnd 06`):**
   * Toda llamada HTTP desde Frontend incluye `Authorization: Bearer <JWT>` + `UNICA-ServiceId` (UUID v4 nuevo por petición), `UNICA-PID` (UUID v4 persistido durante la sesión/flujo de negocio), `UNICA-Application` y `UNICA-User`.
   * **Eco obligatorio en Response:** Todo microservicio devuelve en la respuesta HTTP **`UNICA-ServiceId`** y **`UNICA-PID`** con el mismo valor recibido (incluidas respuestas de error `4xx`) y los expone en CORS mediante `Access-Control-Expose-Headers`.
   * **Propagación Backend $\rightarrow$ Backend:** Al invocar otro microservicio (p. ej. hacia `security`), mantener el mismo `UNICA-PID` y generar un nuevo `UNICA-ServiceId`.
5. **Security Headers y Catálogo de Errores:** Aplicar las cabeceras de [CoE Seguridad 09](lineamientos_coe/CoE%20Seguridad/09_Security%20Headers.md) y centralizar el mapeo de excepciones de dominio a `ApiError` en `GlobalExceptionHandler` sin acoplar `domain`/`application` mientras se define en **P-17** la operación AWS del servicio gRPC `ms-genesis-catalogerror` ([Integración 43](lineamientos_coe/Integraci%C3%B3n/43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md)).

### 5.2 Backend Hexagonal, AWS SDK v2 y Config Server

* **Paquete y corte hexagonal:** `com.tdp.ms` con capas `domain/` (100% puro), `application/` (`*UseCase`, `*UseCaseImpl @Service`) e `infrastructure/adapter/{in,out}/` validadas por `HexagonalArchitectureTest` (ArchUnit) y detalle completo en [target-springboot-aws-to-be.md](target-springboot-aws-to-be.md).
* **Concurrencia JPA en WebFlux (`Integración 17`):** Aislar lecturas/escrituras JDBC/Hibernate 7 bajo alta concurrencia mediante `Schedulers.boundedElastic()`.
* **Integración AWS en Java 25 / Spring Boot 4.1.1:**
  * **Prohibido** usar `io.awspring.cloud:spring-cloud-aws-starter-*` **3.x** (compilado para Spring Boot 3 / Jackson 2; incompatible con Boot 4.1.1 / Jackson 3).
  * Usar directamente **`software.amazon.awssdk` v2 asíncrono** (`s3`, `sqs`, `eventbridge`, `netty-nio-client`) encapsulado en `infrastructure/adapter/out/` con `Mono.fromFuture(...)` e **IRSA** en EKS.
* **Config Server y Secretos (`Integración 47 v2.0`):** `ms-genesis-configserver` con `genesis.configserver.secrets.provider=aws-secrets-manager` leyendo `cfg-gesosis-{dev,cert,prod}` (rama `main`, archivo `<spring.application.name>.yml` sin sufijo `-env`, valores `{secret}ruta#campo`). Prohibido versionar credenciales en código o `application.yml`.
* **APIs Legacy On-Premise (`Integración 50`):** `WebClient` reactivo + `genesis-spring-tokenonpremise-starter` (`provider: aws` sobre **Amazon DynamoDB** + Secrets Manager + `allowed-hosts`).

### 5.3 Frontend: App Shell Única + 6 MFEs Angular

* **Composición (`FrontEnd 13`):** 1 **App Shell** que orquesta de forma perezosa (`loadRemoteModule`) los **6 MFEs remotos** mediante `federation.manifest.json` (modelo *Page* y *Fragment*), sin acoplamiento de código interno y con fallback amigable si un remoto no está disponible.
* **UI System y Comunicación:** 100% `@tdp/st-design-components` (`CUSTOM_ELEMENTS_SCHEMA`, eventos `tdpOnInput`, tokens `--tdp-color-*`), prohibidas librerías UI externas. Comunicación MFE $\leftrightarrow$ MFE exclusivamente mediante **`VaEventBus`** (`@tdp/va-core`) o `CustomEvent` tipado; **prohibido** usar `localStorage`/`sessionStorage` como bus reactivo.
* **Calidad Frontend:** `pnpm install --frozen-lockfile` (`npm install` prohibido) y `pnpm run validate` (`typecheck + lint + test + build:fast`), generando `coverage/lcov.info` y `coverage/sonar-reporter.xml` con **Vitest**.

#### Estrategia Desacoplada de Autenticación en `ng-gesosis-shell` (`authMode`)

Para permitir que todos los equipos desarrollen en local **sin depender de Escala 24x7**, mientras se deja listo el camino hacia **Amazon Cognito Managed Login (Authorization Code Flow + PKCE + federación SAML 2.0 / OIDC con Microsoft Entra ID)**, `ng-gesosis-shell` separa estrictamente la **obtención del token (Fase A)** de la **hidratación de sesión y autorización (Fase B)**:

1. **Bandera de configuración externa (`public/config/auth.config.json` / `environment.*.ts`):**
   * **`authMode: "local"` (Desarrollo local sin Entra ID):**
     * Muestra la vista `/login` local (`LoginComponent`) y autentica contra `POST /security/v1/auth/login` en `ms-genesis-security`.
     * En perfil `local`, `ms-genesis-security` emite y valida el JWT ligero localmente contra `gesosis_rds3_security`, manteniendo el mismo formato de claims y flujo de sesión sin requerir conectividad con Cognito ni Entra ID.
   * **`authMode: "cognito-pkce"` (Ambientes AWS `dev` / `cert` / `prod`):**
     * Deshabilita la captura local de credenciales y redirige al navegador hacia el **Managed Login de Cognito** (`/oauth2/authorize` con `response_type=code` y `code_challenge` PKCE), delegando a **Microsoft Entra ID** (o flujos nativos de recuperación/MFA para externos si aplica).
     * Procesa el retorno en la ruta dedicada **`/auth/callback`** para canjear el `code` en `/oauth2/token` por `id_token`, `access_token` y `refresh_token`.
2. **Contrato mínimo de configuración por ambiente (`public/config/auth.config.json`):**
   * `authMode`: `"local"` | `"cognito-pkce"`.
   * `cognito` (activo cuando `authMode === "cognito-pkce"`): `authority` (issuer del User Pool), `managedLoginDomain`, `clientId` (cliente público SPA sin `client_secret`), `redirectUri` (ej. `https://<cloudfront>/auth/callback` o `http://localhost:4200/auth/callback`), `postLogoutRedirectUri` y `scopes` (`"openid profile email"`).
3. **Invariantes de Fase B (idénticos en ambos modos — cero impacto en MFEs y Backend):**
   * Una vez obtenido el JWT por cualquiera de las dos estrategias, `AuthService` ejecuta exactamente el mismo flujo: invoca `GET /security/v1/me/session` (con `UnicaPidService` + `unicaAndJwtInterceptor`), evalúa Alta JIT (`roles.length === 0` $\rightarrow$ `/sin-permisos`), publica `GESOSIS:SESSION_READY` en `VaEventBus` y habilita `/welcome` y los 6 MFEs.
   * Los 6 MFEs (`ng-gesosis-mf-*`) y los microservicios de negocio (`ms-genesis-*`) permanecen completamente agnósticos al `authMode` elegido.

### 5.4 Base de Datos Aurora PostgreSQL 16.13 y Migraciones Liquibase

* **Motor y Entorno Local:** En AWS operan los **3 clusters Aurora PostgreSQL 16.13** (`core`, `soporte`, `seguridad`) con **RDS Proxy** en `soporte` y `seguridad`. En desarrollo local se trabaja contra **PostgreSQL 16** en Docker replicando los esquemas de negocio, dejando **H2 exclusivamente en `<scope>test</scope>`** para `@DataJpaTest`.
* **Pool HikariCP (`Integración 20`):** Declarar explícitamente `spring.datasource.hikari` (`maximum-pool-size`, `minimum-idle`, `connection-timeout`, `idle-timeout`, `max-lifetime`) junto a `ddl-auto: none` y `spring.sql.init.mode: ${SQL_INIT_MODE:never}`.
* **Estándar Único de Migraciones — Liquibase (`CoE Devops A09 / A10 / A12`):**
  * **Se descarta Flyway y `SQL_INIT_MODE=always` en ambientes:** todo DDL y DML versionado vive en repositorios Liquibase dedicados (`db-[team]-[bd]-[motor]`).
  * Estructura obligatoria ([A10](lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md)): `cfg/db.changelog-root.xml` (sin modificar `$VERSION`), `cfg/devops.properties` (`version`, `dev/cert/prod.flow=update,rollback`), `cfg/liquibase.properties` (`secret:LIQUIBASE-...`) y scripts `.sql` en `src/scripts/<version>/` con cabeceras obligatorias `--liquibase formatted sql` y `--changeset autor:id`.
  * **Query Safety Validator (`A12`):** Todo `.sql` pasa por el validador automático del pipeline, que bloquea (`BLOCK`) operaciones críticas/altas (`DELETE/UPDATE` sin `WHERE` o `1=1`, `DROP TABLE`, `TRUNCATE TABLE`, `ALTER TABLE DROP COLUMN`, `NOT NULL` sin `DEFAULT`, `GRANT`, `CREATE USER`, múltiples sentencias sin formato Liquibase, `INTO OUTFILE`/`COPY TO`, `SELECT` sobre tablas `pii_`/`sec_`/`credentials`, `COMMIT` explícito en changeset). El aprovisionamiento inicial de bases, usuarios y permisos corresponde a infraestructura/DBA, nunca a scripts de aplicación Liquibase.
* **Infraestructura de Desarrollo Local:** La infraestructura cloud compartida (`dev`, `cert`, `prod`) será aprovisionada por **Escala 24x7**. El procedimiento completo de instalación, puertos fijos (`4200–4206` Frontend y `18081–18086` Backend, `18888` Config Server), PostgreSQL 16 (`:5432`) y ejecución de migraciones Liquibase está detallado en [GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md](GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md) *(opcionalmente cada desarrollador puede apoyarse de forma individual en mocks OpenAPI o herramientas locales sin imponerlo al equipo)*.

### 5.5 Observabilidad, Operación EKS y CI/CD en AWS

* **Observabilidad:** Logs JSON estructurados UTC (`Z`) con `traceId`, `spanId`, `category`, `statusCode`, sin PII/JWT ni `DEBUG` en `prod`, stacktrace truncado a 2 KB ([Observabilidad 05](lineamientos_coe/CoE%20Observabilidad/05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)); probes `/actuator/health/{liveness,readiness}`, `requests`/`limits` + HPA ([Integración 37](lineamientos_coe/Integraci%C3%B3n/37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)) y etiquetas **FinOps** (`proyecto=gesosis`, `dominio`, `ambiente`, `centro-costo`).
* **GitFlow 2.0 y Peer Review:** Ramas `feature/TIOLIM-XYZ-<desc>` desde `develop`; PR con título `[TIOLIM-XYZ]- <descripción>` (o `[CRQ...]`), Peer Review método Fagan ([CoE Seguridad 10](lineamientos_coe/CoE%20Seguridad/10_Peer-review.md)) y merge **`SQUASH`** por LT ([CoE Devops 09](lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md), [14](lineamientos_coe/CoE%20Devops/14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)).
* **Pipelines Jenkins Diferenciados (Backend vs Frontend vs BD):**
  * **Backend:** Compila con JDK 25 (`X.X.X-SNAPSHOT` en `dev`; `X.X.X` en `cert`/`prod`), `aws_ecr` + `aws_eks` (`configServerEnabled=true`), `CodeQuality` + `SecretsSearch` obligatorios en `cert` y promoción de artefacto certificado hacia `prod`.
  * **Frontend AWS ([CoE Devops 21](lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) y [22](lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)):** Job `TIPO=Frontend`, `TECNOLOGIA=NODE24`, `PERFIL=Web AWS`, **`KEY=web`**, `aws_s3` (sin cuenta/región/rol/CloudFront ID en `cfg/devops.properties`; sin `publishConfig.registry` en `package.json`), 2 CloudFront + 1 S3 privado OAC; **en MFE AWS no se promueve artefacto entre ambientes: cada ambiente reconstruye (`ng build`) y sincroniza en S3 con invalidación CloudFront**.
  * **Base de Datos:** Pipeline Liquibase independiente ([A09](lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md) / [A12](lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)) ejecutado **antes** del despliegue del microservicio dependiente.

---

## 6. Flujo de Trabajo Usando el Framework `migracion-aws-specs`

Todo desarrollo funcional en GESOSIS parte de las especificaciones gobernadas en este repositorio (**Docs-as-Code**), evitando programar desde supuestos o inventar campos, estados o reglas de negocio.

```mermaid
flowchart LR
    S1["1. Ubicar HU Hija Validada\n05_historias/_validadas_funcional/"] --> S2["2. Leer Flujo y SSOT\n02_contexto/flujos + 01_glosario"]
    S2 --> S3["3. Extraer Funcional y BDD\nHU-funcional.md"]
    S3 --> S4["4. Contrastar Ficha Técnica\nHU-tecnica.md vs Stack 4.0.0"]
    S4 --> S5["5. Contrato OpenAPI + Liquibase\nOAS 3.0.1 + db-gesosis-*.sql"]
    S5 --> S6["6. Implementar Backend Hexagonal\nms-genesis-dominio + mvn verify"]
    S6 --> S7["7. Implementar MFE + Shell\nng-mf + pnpm validate"]
    S7 --> S8["8. PR GitFlow 2.0 + Fagan\nTIOLIM-XYZ a develop (SQUASH)"]
```

### Guía Paso a Paso por Historia de Usuario (`HU-[DOM]-XXX`)

1. **Seleccionar la Historia Hija elegible (`05_historias/_validadas_funcional/` o `05_historias/`):**
   * Se desarrolla por **Historia Hija** (`HU-FIJ-XXX`, `HU-MAS-XXX`, `HU-SIT-XXX`, `HU-PAN-XXX`, `HU-USR-XXX`, `HU-TIC-XXX`), nunca una Épica completa de golpe.
   * Priorizar las historias que ya superaron el *Quality Gate* funcional en `05_historias/_validadas_funcional/<HU>/` (`status: Validado_Funcional`). Si un dominio (por ejemplo `HU-PAN-*`) aún se encuentra solo en `04_borradores/<HU>/`, primero se genera su suite completa en `05_historias/` siguiendo el pipeline de [AGENTS.md](../AGENTS.md).
2. **Consultar Proceso y Lenguaje Ubicuo en orden estricto (`02_contexto/flujos/` + `01_glosario/`):**
   * Leer el flujo del subproceso en `02_contexto/flujos/<dominio>/<flujo>.md` para confirmar **actores (swimlanes), máquina de estados y compuertas de transición**.
   * Consultar `01_glosario/dominios/<dominio>.md`, `01_glosario/reglas_negocio/<dominio>.md` + `globales.md` y [usuarios.md](../01_glosario/dominios/usuarios.md) para validar los códigos exactos `RN-*`, `MSG-*`, roles `ROLE_*`, scopes y reglas transversales (ej. segregación `EECC Unitaria` `RN-GLO-002`).
3. **Leer la Especificación Funcional (`<HU>-funcional.md` / `.html`):**
   * Extraer criterios de aceptación, validaciones de UI/negocio y **escenarios BDD (Gherkin)**, los cuales se traducen directamente en los casos de prueba unitarios/contrato de Backend y Frontend.
4. **Contrastar la Especificación Técnica (`<HU>-tecnica.md` / `.html`) contra el Stack Vigente:**
   * Extraer endpoints, DTOs `camelCase`, modelo de tablas PostgreSQL, secuencias E2E y eventos.
   * **Regla crítica de transición:** Las historias técnicas generadas antes de la actualización de [stack-tecnologico.md](stack-tecnologico.md) y [target-springboot-aws-to-be.md](target-springboot-aws-to-be.md) pueden citar tecnologías anteriores (Java 21, Spring Boot 3, Kafka MSK o Flyway). En esos casos, **prevalece siempre el estándar vigente de `02_contexto/`** (Genesis 4.0.0 WebFlux, Aurora PostgreSQL 16.13, Liquibase, EventBridge + SQS) o se regenera incrementalmente la ficha técnica antes de codificar.
5. **Cerrar Paquete Técnico G1 (`<HU>-implementacion.md`, OpenAPI `OAS 3.0.1`, Gherkin `.feature` y Liquibase):**
   * Completar `<HU>-implementacion.md` usando [plantilla-especificacion-implementacion.md](../03_plantillas/plantilla-especificacion-implementacion.md) y el catálogo [dominios-gesosis.json](dominios-gesosis.json) (diseño hexagonal por capa, tabla de alineación campo/dominio/SQL, requisitos EARS, mapa `MSG-*` ↔ HTTP y decisiones `DEC-NN`).
   * Confirmar `contratos/openapi.yaml` antes de programar el controlador ([Gobierno de API 03](lineamientos_coe/Gobierno%20de%20API/03_OpenAPI%20Specification.md)) y redactar los escenarios ejecutables `pruebas/<HU>-api.feature` / `<HU>-ui.feature` (`# language: es`, tags CoE DevOps A23/A27).
   * Si la historia requiere tablas, columnas o catálogos, incluir `contratos/<HU>-liquibase.sql` con formato `--liquibase formatted sql` cumpliendo `A12` (para `db-gesosis-<dominio>-postgresql`).
   * Ejecutar `python scripts/paquete_desarrollo.py verificar <HU>` (0 legado, 0 bloqueantes `DEC-NN`), aprobar Compuerta G1 (`status: Aprobado_Tecnico`) y exportar al repositorio destino (`docs/specs/<HU>/`) con `python scripts/paquete_desarrollo.py exportar <HU> --destino <repo-codigo>`. Ver detalle en [GUIA_PAQUETE_TECNICO_G1.md](../06_docs/GUIA_PAQUETE_TECNICO_G1.md).
6. **Implementar Backend (`ms-genesis-<dominio>`) — Repo 2 (`gesosis-agy-dev-plugin`):**
   * Copiar el molde hexagonal (`Product`: `*Request` $\rightarrow$ `*HttpMapper` $\rightarrow$ `domain` $\rightarrow$ `*UseCase` / `*UseCaseImpl` $\rightarrow$ `*PersistenceAdapter` $\rightarrow$ `GlobalExceptionHandler`) empezando en TDD rojo-primero desde `docs/specs/<HU>/pruebas/*.feature`.
   * Garantizar 4 headers UNICA (validación + eco en response), JWT Cognito + permisos `security`, los 7 tests espejo, cobertura **JaCoCo $\ge 90\%$**, `HexagonalArchitectureTest`, Checkstyle, SpotBugs = 0, `./mvnw clean verify` y `./mvnw pmd:check`.
7. **Implementar Frontend (`ng-gesosis-mf-<dominio>` y `ng-gesosis-shell`):**
   * Crear el módulo en `src/app/domains/<feature>/{domain,application,infrastructure,presentation}/` usando exclusivamente `@tdp/st-design-components`, interceptor UNICA + JWT, `VaEventBus` para eventos inter-MFE y pruebas Vitest cubriendo los escenarios BDD (`coverage/lcov.info`). Ejecutar `pnpm run validate`.
8. **Entregar vía GitFlow 2.0 y Peer Review:**
   * Abrir PR desde `feature/TIOLIM-XYZ-<desc>` hacia `develop` con título `[TIOLIM-XYZ]- <descripción>`, completar Peer Review (Fagan) y esperar merge **`SQUASH`** del LT.

---

## 7. Matriz Única de Definiciones Pendientes (`POR DEFINIR / POR COMPROBAR`)

Puntos concretos que deben cerrarse formalmente para completar el arranque operativo sin supuestos:

### 7.1 Propuesta Técnica Interna (Línea Base GESOSIS — Abierta a Sugerencias del Equipo)

> **Nota:** Cualquier sugerencia o ajuste del equipo se evalúa tomando este documento como referencia.

| ID | Definición / Propuesta | Decisión o Alternativas | Propuesto por |
|---|---|---|---|
| **A-2** | Convención única de prefijo base URI REST. | **`/<dominio>/v1/<recurso>`** alineado a `itp microservice` (`Integración 17`) y `CoE DevOps 33` (`security`, `sitesinventory`, `pangea`, `ticketera`, `fija`, `masdespliegue`), sustantivos en plural, `kebab-case`, máximo 2 niveles. Cualquier prefijo externo de borde queda encapsulado en API Gateway (`P-12`). | LT + Arquitecto |
| **A-3** | Mapa fijo de puertos locales simultáneos para desarrollo multi-equipo. | Definido en [GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md](GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md) (`4200` Shell, `4201–4206` MFEs, `18081–18086` MS, `18888` Config Server, `5432` PostgreSQL 16); simetría 1:1 Frontend↔Backend sin colisiones locales. | Líder Técnico (Propuesta Base) |
| **A-4** (`P-8`) | Granularidad de repositorios Liquibase (`db-[team]-[bd]-[motor]`). | **1 repositorio por dominio/esquema** (6 repositorios: `db-gesosis-{security,sitesinventory,pangea,ticketera,fija,masdespliegue}-postgresql`), garantizando independencia de releases (`version`), aislamiento DDD y mínimos privilegios en secrets `LIQUIBASE-*`. | Líder Técnico (Propuesta Base) |
| **A-5** (`P-9`) | Umbral mínimo de cobertura Frontend en SonarQube y adopción de PMD en `<build>`. | Frontend MFE/Shell cobertura mínima **$\ge 80\%$** ([FrontEnd 13](lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)); Backend **$\ge 90\%$** (JaCoCo); vincular `maven-pmd-plugin` (`pmd:check`) al `<build>` (fase `verify`) en `ms-genesis-*`. | Líder Técnico (Propuesta Base) |
| **A-6** (`P-4`) | Mecanismo de consulta/caché de permisos hacia el dominio `security`. | **Consulta HTTP reactiva (`WebClient`)** hacia `ms-genesis-security` (`/security/v1/authz/...`, propagando `UNICA-PID` y nuevo `UNICA-ServiceId`) con **caché en memoria TTL corto (`60 s`, Caffeine)** e **invalidación por EventBridge/SQS** ante cambios de rol, `eeccId` o baja. | Líder Técnico (Propuesta Base) |
| **A-7** | Limpieza de archivos `/cfg` generados por `itp-cli` y host SonarQube. | Validar en Jenkins el reemplazo de `maven_docker`/`azure_aks` $\rightarrow$ `aws_ecr`/`aws_eks` (BE), placeholders en `cfg/devops.properties` (FE) y URL real en `cfg/sonar.properties`. | LT + DevOps Genesis |

### 7.2 Definiciones Externas (Escala 24x7 / CoE Genesis / Integratel)

| ID | Pregunta abierta | Impacto | Responsable |
|---|---|---|---|
| **P-1** | Para llamadas M2M protegidas por Cognito, ¿se usa OAuth2 Client Credentials estándar en lugar de `token-m2m` ([Integración 51](lineamientos_coe/Integraci%C3%B3n/51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md), diseñado para Keycloak/3Scale)? | Validación JWT y llamadas M2M | Arquitectura / DevOps Genesis |
| **P-2** | ¿Qué claim estable del JWT de Cognito identifica al usuario (`sub`, correo u `objectId` de Azure AD)? | Llave primaria lógica en `seguridad` | Escala 24x7 |
| **P-3** | ¿El usuario se registra en GESOSIS automáticamente en su primer ingreso o lo registra previamente un administrador? | Flujo de primer acceso en `security` | Equipo GESOSIS / Integratel |
| **P-5** | ¿Cuál es el TTL del access token y refresh token en Cognito y cómo se rechaza la renovación tras baja en Entra ID? | Ventana máxima de acceso post-baja | Escala 24x7 |
| **P-6** | ¿Cómo se conecta la telemetría Genesis con el OTel Collector DaemonSet y el backend on-premise? | Observabilidad en producción | Escala / CoE Observabilidad |
| **P-7** | ¿La shared library de Jenkins permite usar una imagen base corporativa en `cfg/Dockerfile` o se mantiene siempre `eclipse-temurin:25-jre-alpine` del arquetipo? | Gobierno de imágenes Docker y parches OS | DevOps Genesis / Global R |
| **P-10** | Confirmar si Config Server (`aws-secrets-manager`) usará IRSA + Secrets Manager directamente y si habrá IAM DB Auth hacia Aurora PostgreSQL 16.13. | Configuración `cfg-gesosis-{dev,cert,prod}` | Escala 24x7 |
| **P-12** | Políticas exactas en Amazon API Gateway (cuotas, validación JWT Cognito, CORS y Security Headers). | Borde perimetral y contratos | Escala / Global R |
| **P-15** | ¿Cómo ingresan usuarios externos (EECC / Contratistas / Torreros de `usuarios.md`): invitados en Entra ID o User Pool nativo en Cognito? | Flujo de login y alta de externos | Integratel / Escala |
| **P-16** | Categoría oficial de criticidad de GESOSIS en [Observabilidad 04](lineamientos_coe/CoE%20Observabilidad/04_Lineamientos%20de%20Observabilidad.md) (`Crítica` vs `Importante`). | SLAs, retención de logs/trazas y tiempos P1–P3 | Integratel / CoE Observabilidad |
| **P-17** | Estrategia AWS EKS para `ms-genesis-catalogerror` gRPC ([Integración 43](lineamientos_coe/Integraci%C3%B3n/43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md)) y reemplazo oficial de auditoría Humio ([Integración 26](lineamientos_coe/Integraci%C3%B3n/26_Lineamientos%20para%20Auditor%C3%ADa.md)). | Manejo estándar de errores y auditoría | Arquitectura Genesis |
| **P-18** | Confirmación de las 2 distribuciones CloudFront separadas (Shell con fallback SPA `403/404 -> /index.html` vs MFEs con CORS y `404` real según [CoE Devops 22](lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)). | Estabilidad de carga Native Federation | Escala / Global R |

---

## 8. Referencias Oficiales del Repositorio

* [GUIA_BASE_DESARROLLO_GESOSIS.md](GUIA_BASE_DESARROLLO_GESOSIS.md) · [GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md](GUIA_LEVANTAMIENTO_LOCAL_GESOSIS.md) · [stack-tecnologico.md](stack-tecnologico.md) · [target-springboot-aws-to-be.md](target-springboot-aws-to-be.md) · [usuarios.md](../01_glosario/dominios/usuarios.md)
* **Backend Genesis 4.0.0:** [13_Contenido](lineamientos_coe/Integraci%C3%B3n/13_Contenido.md) · [15_ITP CLI](lineamientos_coe/Integraci%C3%B3n/15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md) · [17_Microservicio hexagonal](lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) · [20_LINEAMIENTOS](lineamientos_coe/Integraci%C3%B3n/20_LINEAMIENTOS.md) · [29_Seguridad en Java](lineamientos_coe/Integraci%C3%B3n/29_Seguridad%20en%20Java.md) · [37_Limite de recursos K8s](lineamientos_coe/Integraci%C3%B3n/37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md) · [43_Catálogo errores](lineamientos_coe/Integraci%C3%B3n/43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md) · [47_Config Server](lineamientos_coe/Integraci%C3%B3n/47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md) · [50_Token On-Premise](lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md) · [51_Token M2M](lineamientos_coe/Integraci%C3%B3n/51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md)
* **Frontend y Trazabilidad:** [03_Arquetipo Angular Hexagonal](lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md) · [06_Trazabilidad](lineamientos_coe/FrontEnd/06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md) · [08_Pruebas Unitarias](lineamientos_coe/FrontEnd/08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md) · [13_MicroFrontends Corporativos](lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)
* **Gobierno de API, Seguridad y Observabilidad:** [03_OpenAPI Specification](lineamientos_coe/Gobierno%20de%20API/03_OpenAPI%20Specification.md) · [22_RESTful API](lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md) · [25_Versionamiento](lineamientos_coe/Gobierno%20de%20API/25_Versionamiento%20de%20API.md) · [09_Security Headers](lineamientos_coe/CoE%20Seguridad/09_Security%20Headers.md) · [10_Peer-review](lineamientos_coe/CoE%20Seguridad/10_Peer-review.md) · [04_Observabilidad](lineamientos_coe/CoE%20Observabilidad/04_Lineamientos%20de%20Observabilidad.md) · [05_Logging](lineamientos_coe/CoE%20Observabilidad/05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md)
* **DevOps y Liquibase:** [09_WorkFlow DevOps 2.0](lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md) · [11_Nomenclatura Bitbucket](lineamientos_coe/CoE%20Devops/11_Nomenclatura%20repositorio%20%28Bitbucket%29.md) · [14_Branching Model](lineamientos_coe/CoE%20Devops/14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md) · [17_CodeQuality](lineamientos_coe/CoE%20Devops/17_Analisis%20de%20codigo%20estatico%20y%20pruebas%20unitarias%20con%20el%20stage%20CodeQuality.md) · [21_MFE AWS DevOps Properties](lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) · [22_Pipeline MFE AWS](lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md) · [A09_Liquibase](lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md) · [A10_Estructura Liquibase](lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md) · [A12_Query Safety Validator](lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)
