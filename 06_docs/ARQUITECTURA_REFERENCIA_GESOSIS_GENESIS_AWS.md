# Guía Arquitectónica GESOSIS: Genesis 4.0.0 sobre AWS (Escala v1.2)

> **Fecha:** 2026-12-10
> **Versión del documento:** 1.2 (actualizada con confirmaciones de Escala: Aurora PostgreSQL 16.13, RDS Proxy, Secrets Manager y entorno local E2E validado)
> **Tipo:** guía arquitectónica de referencia que el equipo debe seguir. Complementa, sin reemplazarlas, la [Guía de Desarrollo Genesis + CoE](GUIA_DESARROLLO_GENESIS_COE.md) (cómo programar) y la [Guía de Levantamiento Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md) (cómo levantar Docker, PostgreSQL 16 local y los 3 proyectos base).
> **Fuentes:** propuesta de infraestructura Escala v1.2 (documento rector), lineamientos CoE Genesis (`02_contexto/lineamientos_coe/`), arquetipos Genesis 4.0.0 (`cli-genesis-hexagonal` y MFE Angular), catálogo SSOT de dominios (`01_glosario/dominios/`) y el `package.json` del arquetipo MFE Angular 22.
> **Destinatario:** desarrolladores del equipo y sus asistentes de IA. La sección 13 contiene reglas operativas explícitas para cualquier IA que trabaje con este documento.

---

## 0. Cómo leer este documento

- **"DEBE"** indica una regla obligatoria de la guía.
- **"RECOMENDADO"** indica una buena práctica que se sigue salvo justificación.
- **"POR DEFINIR"** indica una decisión aún no tomada; no se debe asumir una respuesta.
- **"SUGERIDO"** indica una propuesta abierta para discutir (por ejemplo, el catálogo de eventos).
- Los nombres de recursos, rutas y valores marcados como **ilustrativos** son ejemplos; no son contratos.
- **GESOSIS** es el sistema; **Integratel** es el cliente y dueño del Azure Active Directory; **Escala** es el proveedor de infraestructura AWS; **Global R** es el equipo que desarrolla y mantiene el software.

---

## 1. Jerarquía de fuentes (regla de precedencia)

Cuando dos fuentes digan cosas distintas, la IA y el equipo **DEBEN** aplicar este orden:

| Prioridad | Fuente | Alcance |
|:-:|---|---|
| 1 | **Propuesta de infraestructura Escala v1.2** | Todo lo de infraestructura: red, cómputo, bases de datos, identidad, eventos, ambientes. **Es la que vale.** |
| 2 | Decisiones confirmadas de esta guía (sección 2) | Lo que Escala no detalla: roles, telemetría, imagen base, migraciones. |
| 3 | Arquetipos Genesis 4.0.0 (código y README) | Cómo se construye un microservicio, Config Server o un MFE. |
| 4 | Lineamientos CoE Genesis | Estándares de programación, APIs, seguridad, observabilidad, Liquibase y DevOps. |
| 5 | Guías base del repositorio | Procedimientos de levantamiento local y desarrollo diario. |

**Regla de equivalencia Azure $\rightarrow$ AWS:** varios lineamientos CoE nombran servicios de Azure. Cuando ocurra, se aplica su **equivalente en AWS** dentro de lo que define Escala:

| Lineamiento (Azure) | Equivalente en GESOSIS (AWS) |
|---|---|
| AKS | EKS 1.33 privado |
| Azure Container Registry / Artifactory Docker | ECR (empaquetado `aws_ecr` del arquetipo) |
| Azure Key Vault | AWS Secrets Manager (**confirmado por Escala**; adaptador nativo `aws-secrets-manager` en `ms-genesis-config-server` Genesis 4.0.0) |
| Azure API Management (APIM) | Amazon API Gateway |
| Azure Blob Storage / Static Web | S3 privado + CloudFront con OAC (separando comportamiento Shell SPA y MFE CORS, ver P-18) |
| Entra ID como emisor de tokens | Amazon Cognito (federado con el Azure AD de Integratel) |
| Azure Service Bus / Event Grid | Amazon EventBridge + Amazon SQS (con DLQ) |
| Azure Database for PostgreSQL | **Amazon Aurora PostgreSQL 16.13** (`core`, `soporte`, `seguridad`, TLS obligatorio) |
| Azure Table Storage (tokens on-premise) | Amazon DynamoDB (soportado nativamente en `Integración 50`) |
| Azure Monitor | Telemetría estructurada Genesis (sección 9) y CloudWatch/SNS para infraestructura |

---

## 2. Decisiones confirmadas

| # | Decisión | Detalle |
|:-:|---|---|
| D-1 | **La arquitectura de Escala v1.2 se implementa tal cual.** | No se proponen alternativas de infraestructura. |
| D-2 | **Autenticación con Amazon Cognito como intermediario.** | Cognito solo valida que el usuario exista y esté activo en el Azure AD de Integratel. No guarda roles ni permisos. |
| D-3 | **Usuarios creados por Integratel en su Azure AD.** | GESOSIS no crea identidades. Cognito sincroniza los datos del usuario (validar caso de contratistas EECC/Torreros en P-15). |
| D-4 | **Roles y permisos gestionados internamente por GESOSIS.** | No se usan grupos de Azure AD como roles. El equipo de GESOSIS administra la asignación tomando como base el catálogo SSOT de [`usuarios.md`](../01_glosario/dominios/usuarios.md). |
| D-5 | **Baja automática.** | Si Integratel deshabilita al usuario en Azure AD, Cognito deja de autenticarlo y pierde el acceso a GESOSIS como máximo cuando vence su token vigente. |
| D-6 | **Bases de datos: 3 clusters Amazon Aurora PostgreSQL 16.13** confirmados por Escala (`core`, `soporte`, `seguridad`), puerto `5432` con **TLS obligatorio** (sección 6). | Un esquema y usuarios propios (DML app + DDL Liquibase) por módulo dentro de cada base. |
| D-7 | **Secretos: AWS Secrets Manager CONFIRMADO por Escala.** | Secretos de aplicación creados en Secrets Manager; `ms-genesis-config-server` (Genesis 4.0.0) usa su adaptador nativo `aws-secrets-manager` ([Integración 47](../02_contexto/lineamientos_coe/Integraci%C3%B3n/47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)). Prohibido guardar credenciales en código, YAML o imágenes. |
| D-8 | **RDS Proxy CONFIRMADO por Escala en `soporte` y `seguridad`.** | `seguridad` es accesible **únicamente** vía RDS Proxy; `core` usa endpoints Writer/Reader directos (dimensionar HikariCP). Mecanismo de auth en Proxy a cerrar en P-10. |
| D-9 | **Observabilidad: se aplican los lineamientos CoE Observabilidad 04 y 05 + telemetría Genesis.** | Ver sección 9 (logging JSON sin PII, clasificación de criticidad y CloudWatch/OTel). |
| D-10 | **Ambientes: dev, QA (certificación) y producción**, montados por Escala. | Son los mismos servidores para Genesis; no hay otros. |
| D-11 | **Imagen Docker: la base de Java la define Genesis.** | El arquetipo trae `cfg/Dockerfile` con `eclipse-temurin:25-jre-alpine`. Quién mantiene una imagen corporativa propia: POR DEFINIR (se asume Global R). |
| D-12 | **Migraciones de base de datos simples con Liquibase, aprobadas por Global R.** | Siguiendo el estándar CoE DevOps A09/A10/A12 con scripts `.sql` y *Query Safety Validator* (sección 7). |
| D-13 | **Versiones del frontend confirmadas por `package.json`:** Angular 22.2.6, pnpm 12.14.0, Node $\ge$ 24. | Prevalece sobre el lineamiento FrontEnd 03 (Angular 21). |
| D-14 | **Eventos entre dominios: no considerados todavía.** | La sección 8 deja un catálogo SUGERIDO y abierto. |

---

## 3. Stack tecnológico confirmado

| Capa | Tecnología | Versión | Fuente / Notas |
|---|---|---|---|
| Lenguaje backend | Java | 25 | Arquetipo Genesis 4.0.0 |
| Framework backend | Spring Boot WebFlux (Reactor Netty, sin servlet) | 4.1.1 | Arquetipo (JPA bloqueante: aislar cargas altas en `Schedulers.boundedElastic()`) |
| Spring Cloud | Spring Cloud | 2025.1.4 | Arquetipo (sin `bootstrap.yml`, usa `spring.config.import`) |
| Framework corporativo | Genesis (`parent-spring` + `genesis-bom`) | 4.0.0 (incompatible con 3.x) | Arquetipo; no sobrescribir versiones gestionadas por el BOM |
| Build backend | Maven Wrapper (`./mvnw`) | 3.9.9 | Arquetipo (Checkstyle, SpotBugs, ArchUnit, JaCoCo $\ge 90\%$, `dependency:analyze-only`) |
| Serialización | Jackson | 3 (`tools.jackson`) | Arquetipo |
| Persistencia local | PostgreSQL 16 (Docker `postgres-local`) + H2 (`scope: test`) | 16-alpine / BOM | Probado en [Guía de Levantamiento Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md) |
| Persistencia en AWS | Amazon Aurora PostgreSQL (TLS + RDS Proxy en `soporte`/`seguridad`) + HikariCP | 16.13 | Confirmado por Escala + [Integración 20](../02_contexto/lineamientos_coe/Integraci%C3%B3n/20_LINEAMIENTOS.md) (`ddl-auto: none`) |
| Migraciones de BD | Liquibase (scripts `.sql` + Query Safety Validator) | Pipeline CoE | [CoE Devops A09](../02_contexto/lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md) · [A10](../02_contexto/lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md) · [A12](../02_contexto/lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md) |
| Frontend | Angular + Native Federation (`esbuild`, ESM) | 22.2.6 | `package.json` (Standalone + Signals, sin `NgModule`) |
| Gestor de paquetes | pnpm (`--frozen-lockfile`, `npm install` prohibido) | 12.14.0 (`packageManager`) | `package.json` |
| Runtime frontend | Node.js LTS | $\ge$ 24 | `package.json` |
| Pruebas frontend | Vitest + cobertura v8 + reporte LCOV | 4.0.18 | `package.json` (`lcov.info` obligatorio para SonarQube) |
| Lenguaje frontend | TypeScript | ~6.0 | `package.json` |
| UI y Core corporativo | `@tdp/st-design-components`, `@tdp/va-core`, `@tdp/ng-commons` | 2.x / 1.x | `package.json` (prohibidas librerías UI externas) |
| Imagen de runtime | `eclipse-temurin:25-jre-alpine` (usuario `app` 10001:20001) | — | `cfg/Dockerfile` del arquetipo (`America/Lima`) |
| Orquestación | Amazon EKS privado (`ms-pool` / `add-ons-pool`) | 1.33 | Escala v1.2 |
| CI/CD | Jenkins (GenCLI + Shared Library) + Bitbucket + SonarQube | — | Lineamientos CoE Devops |

---

## 4. Vista general de la arquitectura

### 4.1 Diagrama de despliegue

```mermaid
flowchart TB
    U(["🟢 Usuario Integratel / EECC"])
    RPA(["🟢 Robot RPA"])
    SAP(["🟢 SAP / Legacy On-Prem"])

    subgraph INTEGRATEL ["Integratel"]
        AAD["Azure AD: alta y baja de usuarios"]
    end

    subgraph EDGE ["Borde"]
        CF_WAF["Cloudflare WAF"]
        CDN_FE["CloudFront Frontend: Shell SPA + MFE CORS"]
        CDN_API["CloudFront: APIs"]
        APIGW["API Gateway"]
    end

    COGNITO["Cognito: intermediario de autenticación"]

    subgraph STATIC ["Frontend estático"]
        S3FE["S3 privado con OAC: Shell y MFEs Angular 22"]
    end

    subgraph VPC ["VPC privada us-east-1"]
        NLB["NLB interno"]
        subgraph EKS ["EKS 1.33 privado, node pool ms-pool"]
            NS1["ns fija"]
            NS2["ns despliegue"]
            NS3["ns sites-inventory"]
            NS4["ns pangea"]
            NS5["ns ticketera"]
            NS6["ns security: roles y permisos GESOSIS"]
            CFGS["Config Server Genesis 4.0.0"]
        end
        RDS1[("Aurora core: Fija y Despliegue (Writer/Reader)")]
        RDS2[("Aurora soporte (RDS Proxy): Sites, Pangea y Ticketera")]
        RDS3[("Aurora seguridad (solo RDS Proxy): Seguridad y Roles")]
    end

    subgraph AWSSVC ["Servicios gestionados AWS"]
        SM["Secrets Manager: adaptador aws-secrets-manager"]
        DDB["DynamoDB: tokens on-premise si aplica"]
        EB["EventBridge: eventos sugeridos"]
        SQS["SQS + DLQ por dominio consumidor"]
        S3L["S3 landing SAP/RPA y S3 sustentos"]
        ECR["ECR: imágenes de microservicios"]
        CW["CloudWatch y SNS: infraestructura"]
    end

    U --> CF_WAF
    CF_WAF --> CDN_FE --> S3FE
    CF_WAF --> CDN_API --> APIGW --> NLB
    U -.->|"Inicio de sesión"| COGNITO
    COGNITO -.->|"Valida existencia y estado"| AAD
    NLB --> NS1 & NS2 & NS3 & NS4 & NS5 & NS6
    NS1 & NS2 --> RDS1
    NS3 & NS4 & NS5 --> RDS2
    NS6 --> RDS3
    NS1 & NS2 & NS3 & NS4 & NS5 & NS6 -.-> CFGS
    CFGS -.-> SM
    NS1 & NS2 -.->|"Token on-prem (Integración 50)"| DDB
    NS1 & NS2 & NS3 & NS4 & NS5 & NS6 -.-> EB
    EB -.-> SQS
    RPA -->|"IAM Roles Anywhere"| S3L
    SAP --> S3L
    ECR -.->|"Imágenes"| EKS
    EKS --> CW
```

### 4.2 Descripción por bloque

| Bloque | Componente | Responsabilidad | Responsable |
|---|---|---|---|
| Borde | Cloudflare WAF | Filtrar tráfico malicioso antes de AWS | Escala |
| Borde | CloudFront | Servir frontend estático (Shell con fallback `/index.html` separado de MFEs con CORS y `404` real, ver P-18) y enrutar APIs | Escala (infra), Global R (contenido) |
| Borde | API Gateway | Punto único de entrada de APIs; valida JWT de Cognito, aplica cuotas y políticas de seguridad | Escala (infra), Global R (rutas) |
| Identidad | Cognito | Intermediario: federa con el Azure AD de Integratel y emite el JWT | Escala (infra) |
| Identidad | Azure AD | Fuente de verdad de usuarios (alta, baja, estado) | Integratel |
| Autorización | Namespace `security` | Roles, permisos RBAC, scopes y perfiles internos de GESOSIS | Global R |
| Cómputo | EKS privado (`ms-pool`) | Ejecuta los microservicios y Config Server; un namespace por dominio | Escala (clúster), Global R (despliegues) |
| Datos | Aurora `core`, `soporte`, `seguridad` (16.13) | Persistencia Aurora PostgreSQL con TLS obligatorio (RDS Proxy en `soporte` y `seguridad`) | Escala (clusters/proxies), Global R (esquemas Liquibase) |
| Integración | EventBridge + SQS | Comunicación asíncrona entre dominios y desacoplamiento de procesos pesados | Escala (infra), Global R (contratos) |
| Integración | S3 landing y sustentos | Recepción de archivos SAP/RPA y almacenamiento de evidencias de obra vía *Presigned URLs* | Escala (infra), Global R (procesamiento) |

### 4.3 Ubicación de los microservicios y orden de salida a producción

Los microservicios **DEBEN** desplegarse en el EKS privado, en el node pool `ms-pool`, en el namespace de su dominio. Los componentes de plataforma (agentes, controladores) van en `add-ons-pool`. Un microservicio **NO DEBE** desplegarse en el namespace de otro dominio.

| Orden salida (Escala) | Namespace EKS | Dominio | Cluster Aurora (Escala) |
|:-:|---|---|---|
| **1** | `security` | Seguridad, Usuarios y Roles GESOSIS | `seguridad` *(solo RDS Proxy)* |
| **2** | `sites-inventory` | Sites / Cell Inventory (Desmontaje, Reubicación, B&S) | `soporte` *(vía RDS Proxy)* |
| **3** | `pangea` | PangeaCo | `soporte` *(vía RDS Proxy)* |
| **4** | `ticketera` | Ticketera | `soporte` *(vía RDS Proxy)* |
| **5** | `fija` | Red Fija (PE, PI, Rutas, Sisegos, Detalle Obra) | `core` *(Writer/Reader)* |
| **5** | `despliegue` | +Despliegue (Plan Obra 2.1, Subproyectos Móvil) | `core` *(Writer/Reader)* |

### 4.4 Mapa de repositorios por dominio y estructura del workspace

Siguiendo la nomenclatura obligatoria de Bitbucket ([CoE Devops 11](../02_contexto/lineamientos_coe/CoE%20Devops/11_Nomenclatura%20repositorio%20%28Bitbucket%29.md)), Liquibase ([CoE Devops A10](../02_contexto/lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md)) y el aislamiento de dominios de Escala v1.2, la plataforma GESOSIS se organiza así:

| Capa | Regla de nomenclatura | Repositorios oficiales (creados vía `repository_create`) |
|---|---|---|
| **App Shell (Host)** | `ng-genesis-gesosis-shell` | **Único Host corporativo** de toda la plataforma (menú, sesión Cognito, consulta de permisos a `security` y federación de los 6 MFEs). |
| **MFE Remote** | `ng-genesis-mf-<dominio>` | **1 MFE independiente por dominio:** `ng-genesis-mf-security`, `ng-genesis-mf-sites`, `ng-genesis-mf-pangea`, `ng-genesis-mf-ticketera`, `ng-genesis-mf-fija`, `ng-genesis-mf-despliegue`. |
| **Microservicio Backend** | `ms-genesis-<dominio>` | **1 o más MS por dominio en su namespace EKS:** `ms-genesis-security`, `ms-genesis-sites`, `ms-genesis-pangea`, `ms-genesis-ticketera`, `ms-genesis-fija`, `ms-genesis-despliegue`. |
| **Config Server** | `ms-genesis-config-server` + `cfg-gesosis-<env>` | `ms-genesis-config-server` (`itp configserver`, puerto `8888`) + `cfg-gesosis-dev`, `cfg-gesosis-cert`, `cfg-gesosis-prod` (rama `main`). |
| **Migraciones BD** | `db-gesosis-<dominio>-postgresql` | Repositorios Liquibase `.sql` (1 por BD/módulo o por RDS según P-8; pasa por *Query Safety Validator*). |

> [!IMPORTANT]
> **Prohibido crear repositorios monolíticos `ms-genesis-gesosis` ni `ng-genesis-mf-gesosis`:** cada microservicio y MFE debe nacer directamente bajo su dominio real conforme al orden de salida de la tabla 4.3, empezando por **`ms-genesis-security`** y **`ng-genesis-mf-security`**. Solo la App Shell (`ng-genesis-gesosis-shell`) lleva el nombre de la plataforma porque orquesta todos los dominios.

#### Relación entre repositorios por dominio

```mermaid
flowchart LR
    SHELL["ng-genesis-gesosis-shell - Host Único :4200"]

    subgraph MFES ["Frontend Remoto (1 MFE por dominio)"]
        MFE_SEC["ng-genesis-mf-security (Orden 1)"]
        MFE_SIT["ng-genesis-mf-sites (Orden 2)"]
        MFE_PAN["ng-genesis-mf-pangea (Orden 3)"]
        MFE_TIC["ng-genesis-mf-ticketera (Orden 4)"]
        MFE_FIJ["ng-genesis-mf-fija (Orden 5)"]
        MFE_DES["ng-genesis-mf-despliegue (Orden 5)"]
    end

    subgraph MSS ["Backend Hexagonal (EKS: 1 namespace por dominio)"]
        MS_SEC["ms-genesis-security (ns: security)"]
        MS_SIT["ms-genesis-sites (ns: sites-inventory)"]
        MS_PAN["ms-genesis-pangea (ns: pangea)"]
        MS_TIC["ms-genesis-ticketera (ns: ticketera)"]
        MS_FIJ["ms-genesis-fija (ns: fija)"]
        MS_DES["ms-genesis-despliegue (ns: despliegue)"]
    end

    subgraph CFG ["Configuración Transversal"]
        CFGREPO["cfg-gesosis-dev / cert / prod (rama main)"]
        CFGMS["ms-genesis-config-server (aws-secrets-manager)"]
    end

    subgraph LIQUIBASE ["Migraciones Liquibase (CoE A10/A12 .sql)"]
        DB_SEC["db-gesosis-security-postgresql"]
        DB_R2["db-gesosis-sites / pangea / ticketera-postgresql"]
        DB_R1["db-gesosis-fija / despliegue-postgresql"]
    end

    subgraph RDS ["Amazon Aurora PostgreSQL 16.13 (TLS)"]
        RDS3[("Aurora seguridad - solo RDS Proxy")]
        RDS2[("Aurora soporte - vía RDS Proxy")]
        RDS1[("Aurora core - Writer / Reader")]
    end

    SHELL -->|"federation.manifest.json"| MFE_SEC & MFE_SIT & MFE_PAN & MFE_TIC & MFE_FIJ & MFE_DES
    SHELL -.->|"Consulta permisos"| MS_SEC

    MFE_SEC --> MS_SEC
    MFE_SIT --> MS_SIT
    MFE_PAN --> MS_PAN
    MFE_TIC --> MS_TIC
    MFE_FIJ --> MS_FIJ
    MFE_DES --> MS_DES

    CFGREPO --> CFGMS
    CFGMS -.->|"Properties + {secret}"| MSS

    MS_SEC --> RDS3
    MS_SIT & MS_PAN & MS_TIC --> RDS2
    MS_FIJ & MS_DES --> RDS1

    DB_SEC -.->|"Liquibase update"| RDS3
    DB_R2 -.->|"Liquibase update"| RDS2
    DB_R1 -.->|"Liquibase update"| RDS1
```

#### Estructura de carpetas del workspace completo

Una vez clonados o generados todos los repositorios dentro de tu carpeta local `genesis-dev/` (montada en `/workspace` dentro del contenedor Docker `genesis-dev`), la estructura completa queda organizada así:

![Estructura de carpetas del workspace GESOSIS](assets/estructura-carpetas-gesosis.png)

```text
genesis-dev/                             # Montado en /workspace (Docker genesis-dev)
├── Dockerfile                           # Imagen local: Java 25, Maven 3.9.9, Node 24, pnpm 12
├── ng-genesis-gesosis-shell/            # [Host Único :4200] public/config/federation.manifest.json, src/app/, cfg/
├── ng-genesis-mf-security/              # [MFE Orden 1] Roles, perfiles y jefaturas
├── ng-genesis-mf-sites/                 # [MFE Orden 2] Sites / Cell Inventory
├── ng-genesis-mf-pangea/                # [MFE Orden 3] PangeaCo
├── ng-genesis-mf-ticketera/             # [MFE Orden 4] Ticketera
├── ng-genesis-mf-fija/                  # [MFE Orden 5 :4201] Estructura estándar de todo MFE
│   ├── federation.config.js             # Expone ./Routes + shared singletons
│   ├── src/app/domains/fija/            # domain/ application/ infrastructure/ presentation/
│   ├── src/app/shared/                  # Interceptor 4 headers UNICA + VaEventBus
│   └── cfg/                             # devops.properties (aws_s3) + sonar.properties
├── ng-genesis-mf-despliegue/            # [MFE Orden 5] +Despliegue
├── ms-genesis-security/                 # [MS Orden 1] ns: security -> Aurora seguridad (Proxy)
├── ms-genesis-sites/                    # [MS Orden 2] ns: sites-inventory -> Aurora soporte (Proxy)
├── ms-genesis-pangea/                   # [MS Orden 3] ns: pangea -> Aurora soporte (Proxy)
├── ms-genesis-ticketera/                # [MS Orden 4] ns: ticketera -> Aurora soporte (Proxy)
├── ms-genesis-fija/                     # [MS Orden 5 :18080] Estructura estándar de todo MS (ns: fija -> Aurora core)
│   ├── cfg/                             # Dockerfile (Java 25), devops.properties, sonar.properties
│   ├── src/main/java/com/tdp/ms/        # domain/ application/ infrastructure/adapter/{in,out}
│   ├── src/main/resources/application.yml
│   └── pom.xml                          # parent-spring 4.0.0 + PostgreSQL (runtime) + H2 (test)
├── ms-genesis-despliegue/               # [MS Orden 5] ns: despliegue -> Aurora core
├── ms-genesis-config-server/            # [Plataforma :8888] Config Server (aws-secrets-manager)
├── cfg-gesosis-dev/                     # [Configuración] Rama main: security.yml, fija.yml...
└── db-gesosis-<dominio>-postgresql/     # [Liquibase A10/A12] Rama develop, scripts .sql + Query Safety Validator
    ├── cfg/                             # db.changelog-root.xml ($VERSION), devops.properties, liquibase.properties
    └── src/scripts/1.0/                 # Scripts .sql validados por Query Safety Validator IA
```

---

## 5. Identidad, autenticación y autorización

### 5.1 Separación de responsabilidades y catálogo SSOT de roles

| Pregunta | Quién responde | Cómo |
|---|---|---|
| ¿Existe la persona? | Azure AD de Integratel | Integratel crea al usuario |
| ¿Está activa? | Azure AD, consultado a través de Cognito | Cognito solo autentica usuarios activos |
| ¿Quién es en la sesión? | JWT emitido por Cognito | Identificador estable del usuario (`sub`, correo u `objectId` de Azure AD a confirmar en P-2) |
| ¿Qué puede hacer en GESOSIS? | Dominio `security` de GESOSIS | Roles RBAC, scopes, perfiles y jefaturas territoriales en RDS3 |
| ¿Quién asigna roles? | Equipo GESOSIS | Pantalla de administración de roles (MFE `ng-genesis-mf-security` $\rightarrow$ `ms-genesis-security`) |

**Catálogo RBAC base ya disponible en el repositorio:** el modelo inicial del dominio `security` **DEBE** tomar como punto de partida el catálogo SSOT de [`01_glosario/dominios/usuarios.md`](../01_glosario/dominios/usuarios.md), que ya documenta:
- **6 actores/swimlanes:** `Integratel`, `Empresa Colaboradora (EECC)`, `HubLean`, `GETEC`, `Firmantes`, `RPA`.
- **14 roles `ROLE_*`:** `ROLE_GESTOR_INTEGRATEL`, `ROLE_EECC`, `ROLE_GETEC`, `ROLE_FIRMANTE_N1_EECC`..`N4_GERENTE_TDP`, `ROLE_GESTOR_SOLICITANTE`, `ROLE_GESTOR_REUBICADOR`, `ROLE_GESTOR_DESMONTAJE`, `ROLE_COMITE_EVALUADOR`, `ROLE_TORRERO`, `ROLE_GESTOR_TDP`, `ROLE_CONSULTOR_BAJA`.
- **11 scopes OAuth2** (`usuarios:profile:read`, `fija:*`, `despliegue:*`, `site:*`), **17 Jefaturas Territoriales** y **Niveles de Validación Presupuestal** (`Ninguno`, `Nivel 1`, `Nivel 2`).

**Reglas obligatorias:**

- GESOSIS **NO DEBE** crear, editar ni eliminar identidades corporativas; solo las referencia.
- Los roles **NO DEBEN** depender de grupos de Azure AD.
- Cognito **NO DEBE** guardar roles ni permisos de GESOSIS.
- Todo microservicio **DEBE** validar el JWT (firma contra JWKS de Cognito, emisor, audiencia y vencimiento) aunque API Gateway ya lo haya validado.
- **Usuarios externos (EECC / Contratistas / Torreros):** confirmar con Integratel y Escala si ingresan como usuarios/invitados en Azure AD o requieren usuarios nativos en Cognito (P-15).

### 5.2 Primer ingreso y asignación de permisos

```mermaid
sequenceDiagram
    autonumber
    actor IT as "Administrador de Integratel"
    participant AAD as "Azure AD"
    actor US as "Usuario"
    participant SH as "Shell Angular"
    participant CG as "Cognito"
    participant SEC as "Microservicio security"
    participant DB3 as "RDS3 Seguridad"
    actor ADM as "Administrador GESOSIS"

    IT->>AAD: Crear usuario corporativo
    US->>SH: Ingresar a GESOSIS
    SH->>CG: Redirigir a inicio de sesión
    CG->>AAD: Validar credenciales y estado activo
    AAD-->>CG: Usuario válido y activo
    CG-->>SH: JWT con identidad
    SH->>SEC: Consultar permisos del usuario
    SEC->>DB3: Buscar usuario por identificador
    alt "Usuario sin registro en GESOSIS"
        SEC->>DB3: Registrar usuario sin roles
        SEC-->>SH: Sin permisos asignados
        SH-->>US: Mensaje de acceso pendiente de habilitación
        ADM->>SEC: Asignar roles, perfiles y jefatura territorial
        SEC->>DB3: Guardar asignación
    else "Usuario con roles"
        DB3-->>SEC: Roles, scopes y perfiles
        SEC-->>SH: Menú y opciones habilitadas
    end
```

El registro automático en el primer ingreso es **SUGERIDO**; la alternativa es que el administrador GESOSIS registre al usuario antes de su primer ingreso (P-3).

### 5.3 Petición autorizada

```mermaid
sequenceDiagram
    autonumber
    participant SH as "Shell o MFE Angular"
    participant GW as "API Gateway"
    participant MS as "Microservicio de dominio"
    participant SEC as "Microservicio security"
    participant DB as "RDS del dominio"

    SH->>GW: Petición con JWT y 4 headers UNICA
    GW->>GW: Validar JWT de Cognito, vencimiento y cuota
    GW->>MS: Reenviar por NLB
    MS->>MS: Validar JWT de nuevo
    MS->>SEC: Verificar permiso requerido (o caché local)
    SEC-->>MS: Permitido o denegado
    alt "Denegado"
        MS-->>SH: Error 403 estructurado (ApiError / catálogo Genesis)
    else "Permitido"
        MS->>DB: Ejecutar caso de uso
        DB-->>MS: Resultado
        MS-->>SH: Respuesta
    end
```

Cómo obtiene el microservicio los permisos (consulta a `security` con caché corta o token interno firmado con permisos) es **POR DEFINIR** (P-4). RECOMENDADO: consulta con caché de pocos minutos (invalidable por evento si se adopta la sección 8) para reflejar rápido un cambio o revocación de rol.

### 5.4 Baja de usuarios

```mermaid
flowchart LR
    A(["🟢 Integratel deshabilita al usuario en Azure AD"]) --> B["Cognito deja de autenticarlo"]
    B --> C{"¿Tiene un token vigente?"}
    C -->|"No"| D["No puede iniciar sesión"]
    C -->|"Sí"| E["Puede operar hasta que el token venza"]
    E --> F["Al vencer, la renovación es rechazada"]
    F --> D
    D --> G(["🔴 Sin acceso a GESOSIS"])
```

- El tiempo máximo de acceso después de la baja es **la duración del token de acceso**.
- RECOMENDADO: access token corto (15 a 60 minutos, ilustrativo) y verificar que la renovación con refresh token también sea rechazada para usuarios deshabilitados. La duración exacta es **POR DEFINIR** con Escala (P-5).
- Los roles del usuario dado de baja permanecen en RDS3 para auditoría; RECOMENDADO marcarlo como inactivo en GESOSIS sin borrarlo.

### 5.5 Acceso entre sistemas (máquina a máquina y APIs on-premise)

- **Servicios externos que llaman a APIs de GESOSIS:** OAuth2 Client Credentials con Cognito (Escala v1.2).
- **Robots RPA que dejan archivos:** IAM Roles Anywhere con certificados X.509 para obtener credenciales temporales STS y escribir en S3 (Escala v1.2).
- **Pods en EKS que consumen servicios AWS (S3, EventBridge, SQS, Secrets Manager, DynamoDB):** IRSA (un rol IAM por Service Account). Ningún pod usa `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY` estáticos.
- **Llamadas salientes hacia APIs legacy On-Premise (ej. SMART, SIROPE):** usar **`genesis-spring-tokenonpremise-starter`** ([Integración 50](../02_contexto/lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md)), que en Genesis 4.0.0 ya es **agnóstico de nube** y soporta **AWS DynamoDB** (`genesis.oauth.onpremise.provider: aws` + dependencia `software.amazon.awssdk:dynamodb` + allowlist de hosts).
- **Starter M2M federado con Kubernetes ([Integración 51](../02_contexto/lineamientos_coe/Integraci%C3%B3n/51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md)):** está diseñado para intercambiar el ServiceAccount token de EKS/AKS contra **Keycloak/3Scale** vía `client_assertion`. Para llamadas M2M protegidas por **Cognito**, confirmar en P-1 si se usa OAuth2 Client Credentials estándar de Spring Security en lugar de este starter.

---

## 6. Bases de datos, Config Server y persistencia

### 6.1 Distribución confirmada en AWS (Escala — Aurora PostgreSQL 16.13)

| Cluster / Base (Escala) | Conectividad | Dominios y esquemas | Notas operativas |
|---|---|---|---|
| **`core`** | Endpoints directos **Writer + Reader** (puerto `5432`, **TLS obligatorio**) | `ms-genesis-fija` (esquema `fija`), `ms-genesis-despliegue` (esquema `despliegue`) | Carga transaccional principal. En Fase 1 usan el endpoint **Writer**; el endpoint **Reader** se reserva para extractores y reportes pesados. |
| **`soporte`** | **Vía RDS Proxy** (puerto `5432`, **TLS obligatorio**) | `ms-genesis-sites` (esquema `sites`), `ms-genesis-pangea` (esquema `pangea`), `ms-genesis-ticketera` (esquema `ticketera`) | Aislamiento estricto por esquema y usuario dentro de `soporte`. |
| **`seguridad`** | **Únicamente vía RDS Proxy** (puerto `5432`, **TLS obligatorio**) | `ms-genesis-security` (esquema `seguridad`) | Usuarios referenciados, roles RBAC, permisos y auditoría. **Ningún otro MS se conecta directo a esta BD.** |

Todos los clusters ejecutan **Amazon Aurora PostgreSQL 16.13**, cifrados con KMS y con **TLS obligatorio** (confirmado por Escala).

### 6.2 Reglas de persistencia y conexión (local y AWS)

1. Cada módulo **DEBE** tener su propio esquema (`schema`) y **2 usuarios PostgreSQL separados** (principio de mínimo privilegio):
   - **Usuario de aplicación (DML):** solo `SELECT`, `INSERT`, `UPDATE`, `DELETE` sobre su esquema (nunca permisos DDL).
   - **Usuario de migraciones Liquibase (DDL):** exclusivo para el pipeline `db-gesosis-<dominio>-postgresql` (`CREATE/ALTER` + tablas `databasechangelog*`).
2. Un microservicio **NO DEBE** leer ni escribir en el esquema de otro módulo, aunque compartan cluster (`core` o `soporte`). La comunicación entre módulos ocurre solo por API o evento.
3. Las credenciales **NO DEBEN** estar en código, en `application.yml` versionado ni en imágenes Docker. En `application.yml` solo se declaran placeholders (`${DB_URL}`, `${DB_USER}`, `${DB_PASSWORD}`) y **no** se fija `driver-class-name: org.h2.Driver` para que Spring Boot autodetecte H2 en tests y PostgreSQL en runtime. En AWS las URLs JDBC incluyen TLS (`?sslmode=require` o `verify-full` según confirme Escala en P-10).
4. **Entorno local:** trabajar con **PostgreSQL 16 en Docker (`postgres-local`)** con bases/usuarios separados por dominio (`security_db`/`security_user`, etc.) y dejar **H2 únicamente en `<scope>test</scope>`** para pruebas unitarias rápidas (`@DataJpaTest`). Al agregar `org.postgresql:postgresql` en `<scope>runtime</scope>`, declararlo en `<ignoredUnusedDeclaredDependencies>` de `maven-dependency-plugin` (detallado en la [Guía de Levantamiento Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md)).
5. **Hibernate y SQL init:** `spring.jpa.hibernate.ddl-auto` **DEBE** ser siempre `none`, y `spring.sql.init.mode` **DEBE** tener valor por defecto `never` (`${SQL_INIT_MODE:never}`) para impedir que DEV/QA/PROD ejecuten `schema.sql`/`data.sql`.
6. **Pool HikariCP y WebFlux bloqueante:** configurar límites de HikariCP (`maximum-pool-size`, `minimum-idle`, `connection-timeout`, `idle-timeout`, `max-lifetime`) según [Integración 20](../02_contexto/lineamientos_coe/Integraci%C3%B3n/20_LINEAMIENTOS.md) para no saturar `core` (sin Proxy) ni los RDS Proxy de `soporte`/`seguridad`. Como JPA/Hibernate 7 es bloqueante sobre WebFlux (Netty), los adaptadores de alta concurrencia **DEBEN** aislar las consultas en `Schedulers.boundedElastic()` ([Integración 17](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md)).
7. Todo cambio de estructura o catálogo se realiza mediante migraciones Liquibase versionadas (sección 7), validando previamente conectividad de red desde los agentes Jenkins hacia `core` (Writer) y los RDS Proxy de `soporte` y `seguridad`.

### 6.3 Config Server Genesis 4.0.0 y AWS Secrets Manager (`Integración 47 v2.0`)

La maqueta oficial `cli-genesis-config-server` (`itp configserver`) en Genesis 4.0.0 **ya incluye en el mismo JAR** el adaptador de Azure Key Vault y el de **AWS Secrets Manager** (`genesis-spring-configserver-aws-secretsmanager`). Reglas obligatorias al desplegarlo en EKS:

- **Repositorios de propiedades por ambiente:** `cfg-gesosis-dev`, `cfg-gesosis-cert`, `cfg-gesosis-prod`, con rama por defecto **`main`**.
- **Nombre de archivos:** `<spring.application.name>.yml` **sin sufijo de ambiente** (ej. `security.yml` o `fija.yml`, **nunca** `fija-dev.yml`).
- **Activación del proveedor AWS:** el `application.yml` de la maqueta fija `azure-key-vault` por defecto y **no** lee `CONFIG_SERVER_SECRETS_PROVIDER`; se **DEBE** activar explícitamente `genesis.configserver.secrets.provider=aws-secrets-manager` (por ejemplo mediante la variable de entorno `GENESIS_CONFIGSERVER_SECRETS_PROVIDER=aws-secrets-manager` y rol IRSA con permiso `secretsmanager:GetSecretValue`).
- **Sintaxis de secretos en los YAML de `cfg-gesosis-<env>`:**

```yaml
spring:
  datasource:
    url: "{secret}gesosis/fija/database#url"
    username: "{secret}gesosis/fija/database#username"
    password: "{secret}gesosis/fija/database#password"
```

---

## 7. Migraciones de base de datos (Liquibase alineado a CoE DevOps A09 / A10 / A12)

### 7.1 Qué es y qué exige el CoE

Liquibase versiona los cambios de base de datos como scripts ordenados y auditables. Los lineamientos oficiales [CoE Devops A09](../02_contexto/lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md), [A10](../02_contexto/lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md) y [A12](../02_contexto/lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md) fijan el contrato obligatorio del repositorio y del pipeline.

### 7.2 Estándar obligatorio del repositorio

| Aspecto | Regla oficial CoE (A10 / A12) |
|---|---|
| **Nomenclatura del repositorio** | **`db-[team]-[bd]-[motor]`** (ej. `db-gesosis-fija-postgresql`, `db-gesosis-security-postgresql`). **No** usar prefijos arbitrarios fuera del estándar. Granularidad (un repo por BD/módulo vs por instancia RDS): POR DEFINIR (P-8). |
| **Formato de scripts** | **Archivos `.sql`** en `src/scripts/<version>/` (con cabeceras `--liquibase formatted sql` y `--changeset autor:id`). **No** usar `.yaml` para PostgreSQL, porque el **Query Safety Validator (IA)** solo analiza archivos `.sql`. |
| **Changelog raíz** | `cfg/db.changelog-root.xml` referenciando `src/scripts/$VERSION` (**no modificar `$VERSION`**; el pipeline lo sustituye con la versión de `cfg/devops.properties`). |
| **Credenciales** | En `cfg/liquibase.properties` solo referencias con prefijo `secret:LIQUIBASE-<EQUIPO>-<APP>-URL/USERNAME/PASSWORD`. |
| **Aprobación y orden** | Global R aprueba los PR de migración. El pipeline Liquibase corre **antes** de desplegar la versión del microservicio que depende del cambio. |
| **Inmutabilidad** | Un changeset ya aplicado **nunca** se edita; cualquier ajuste se hace en un nuevo changeset/versión y debe contemplar rollback. |

Estructura estándar del arquetipo Liquibase CoE (`A10`):

```text
db-gesosis-fija-postgresql/
├── cfg/
│   ├── db.changelog-root.xml      # NO modificar $VERSION
│   ├── devops.properties          # version=1.0, dev/cert/prod.flow=update,rollback
│   └── liquibase.properties       # url/username/password con prefijo secret:
├── src/
│   └── scripts/
│       └── 1.0/
│           ├── 01_crear_tablas_base.sql
│           └── 02_catalogo_estados.sql
└── README.md
```

### 7.3 Query Safety Validator (stage obligatorio en A12) y flujo

Antes de aplicar en BD, el pipeline envía todos los `.sql` de `src/scripts/<version>/` al agente **Query Safety Validator**, que **bloquea automáticamente (`BLOCK`)** operaciones de riesgo alto/crítico:
- `DELETE` o `UPDATE` sin `WHERE` o con `WHERE 1=1`.
- `DROP TABLE`, `TRUNCATE TABLE`, `ALTER TABLE DROP COLUMN`, cambio destructivo de tipo o columna `NOT NULL` sin `DEFAULT`.
- `GRANT`, `CREATE USER`, `COPY TO` / `INTO OUTFILE`, `SELECT` sobre tablas con prefijos sensibles (`pii_`, `sec_`, `credentials`, `passwords`), ejecución dinámica o `COMMIT` explícito dentro del changeset.

```mermaid
flowchart LR
    A(["🟢 Desarrollador crea scripts .sql en src/scripts/version"]) --> B["PR a develop"]
    B --> C{"¿Global R aprueba?"}
    C -->|"No"| A
    C -->|"Sí"| D["Stage Query Safety Validator IA"]
    D --> E{"¿ALLOW o WARN?"}
    E -->|"BLOCK"| A
    E -->|"Sí"| F["Liquibase update en dev"]
    F --> G["Pase a QA: update en certificación"]
    G --> H{"¿Certificación aprobada?"}
    H -->|"No"| A
    H -->|"Sí"| I["Liquibase update en producción"]
    I --> J(["🔴 Base actualizada"])
```

---

## 8. Eventos entre dominios e integraciones reales de GESOSIS

Hoy no hay eventos entre dominios cerrados (D-14). Las secciones 8.1 a 8.4 dejan una base **SUGERIDA** y abierta; **ningún evento es contrato** hasta su aprobación. Las secciones 8.5 y 8.6 fijan patrones para las integraciones externas reales de GESOSIS.

### 8.1 Reglas sugeridas de eventos

1. Un evento informa algo que **ya ocurrió** en un dominio (nombre en pasado).
2. Lo publica solo el dominio dueño del dato en **EventBridge**; cada dominio consumidor tiene su propia cola **SQS** con **DLQ**.
3. El consumidor **DEBE** ser idempotente (procesar dos veces el mismo evento no duplica efectos).
4. RECOMENDADO: patrón **Transactional Outbox** (guardar el evento en la misma transacción de BD y publicarlo después) para evitar pérdida de mensajes.
5. Cada evento lleva versión en su tipo para evolucionar sin romper consumidores.

### 8.2 Sobre estándar sugerido (ilustrativo)

> **Regla de formato:** `occurredAt` **DEBE** ir en **ISO-8601 UTC (`Z`)** conforme a [Gobierno de API 22](../02_contexto/lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md) y [CoE Observabilidad 05](../02_contexto/lineamientos_coe/CoE%20Observabilidad/05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md).

```json
{
  "eventId": "550e8400-e29b-41d4-a716-446655440000",
  "eventType": "security.usuario.deshabilitado.v1",
  "occurredAt": "2026-12-07T15:15:00Z",
  "source": "security",
  "correlationId": "550e8400-e29b-41d4-a716-446655440001",
  "data": {}
}
```

### 8.3 Eventos sugeridos

| Tipo sugerido | Productor | Consumidores posibles | Para qué |
|---|---|---|---|
| `security.usuario.registrado.v1` | `security` | Todos | Saber que un usuario existe en GESOSIS |
| `security.usuario.deshabilitado.v1` | `security` | Todos | Invalidar cachés de permisos |
| `security.rol.asignado.v1` / `security.rol.revocado.v1` | `security` | Todos | Refrescar permisos en caché |
| `integracion.archivo.recibido.v1` | Integración S3 landing | Dominio destino (SAP o RPA) | Disparar el procesamiento de un archivo |
| `integracion.archivo.procesado.v1` | Dominio que procesa | Auditoría, notificaciones | Informar el resultado de la carga |
| `<dominio>.<entidad>.estado-cambiado.v1` | Fija, Despliegue, Sites, Pangea, Ticketera | Dominios interesados | Plantilla para cambios de estado de negocio; cada dominio define los suyos según sus flujos |

### 8.4 Flujo asíncrono

```mermaid
sequenceDiagram
    autonumber
    participant MA as "Microservicio productor"
    participant DBA as "Base del productor"
    participant EB as "EventBridge"
    participant Q as "SQS del consumidor"
    participant MB as "Microservicio consumidor"

    MA->>DBA: Confirmar transacción y guardar evento (outbox)
    MA->>EB: Publicar evento versionado
    EB->>Q: Enrutar según regla
    MB->>Q: Leer mensaje
    MB->>MB: Verificar si ya se procesó (idempotencia)
    alt "Error de procesamiento"
        MB-->>Q: Reintentar y luego enviar a DLQ
    else "Procesado"
        MB->>Q: Confirmar y eliminar mensaje
    end
```

### 8.5 Carga de archivos SAP y RPA

```mermaid
flowchart LR
    R(["🟢 Robot RPA o SAP"]) --> AUTH["Obtener credenciales STS con IAM Roles Anywhere"]
    AUTH --> UP["Subir archivo a S3 landing"]
    UP --> EV["S3 notifica a EventBridge"]
    EV --> SQ["Cola SQS del dominio destino"]
    SQ --> MS["Microservicio valida estructura y contenido"]
    MS --> OK{"¿Archivo válido?"}
    OK -->|"Sí"| DB["Registrar datos en la base del módulo"]
    OK -->|"No"| ERR["Mover a prefijo de rechazados y registrar motivo"]
    DB --> F(["🔴 Fin"])
    ERR --> F
```

### 8.6 Patrones para otras integraciones reales de GESOSIS

| Integración GESOSIS | Patrón recomendado en AWS | Regla clave |
|---|---|---|
| **APIs legacy On-Premise** (SMART, SIROPE, servicios internos TdP) | `WebClient` reactivo + `genesis-spring-tokenonpremise-starter` (`provider: aws`, DynamoDB) según [Integración 50](../02_contexto/lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md). | Configurar `allowed-hosts`, timeouts y `circuit breaker`; nunca deshabilitar TLS. |
| **Evidencias fotográficas y sustentos de obra** (Fija, +Despliegue, Sites) | El microservicio emite una **S3 Presigned URL** temporal (con límites de tamaño y tipo MIME) para que el navegador suba/descargue directo al bucket S3 privado. | Evita pasar binarios pesados por API Gateway o saturar la memoria del pod WebFlux; cifrado SSE-S3/KMS obligatorio. |
| **Extractores y reportes masivos** (`+Despliegue`, `Fija`) | Petición asíncrona (`202 Accepted`) $\rightarrow$ cola SQS $\rightarrow$ worker genera archivo en S3 $\rightarrow$ descarga segura vía Presigned URL. | Evita timeouts de API Gateway (máx. 29 s) y picos de memoria en pods transaccionales. |

---

## 9. Observabilidad, Logging y FinOps

### 9.1 Clasificación de criticidad y SLAs (`CoE Observabilidad 04`)

Según [CoE Observabilidad 04](../02_contexto/lineamientos_coe/CoE%20Observabilidad/04_Lineamientos%20de%20Observabilidad.md), todo sistema debe clasificarse para fijar su objetivo de disponibilidad, retención de telemetría y tiempos de atención:

| Categoría CoE | Disponibilidad | Retención (Métricas / Logs / Trazas) | Respuesta P1 / P2 / P3 |
|---|:-:|---|---|
| **Crítica** | 99.99% | 13 meses / 90 días / 30 días | $\le$ 5 min / $\le$ 15 min / $\le$ 30 min |
| **Importante** | 99.9% | 6 meses / 45 días / 15 días | $\le$ 15 min / $\le$ 30 min / $\le$ 60 min |
| **Secundaria** | 99.5% | 3 meses / 30 días / 7 días | $\le$ 2 h / $\le$ 4 h / día hábil |

> La categoría oficial de GESOSIS (RECOMENDADO: **Importante** o **Crítica** según SLA operativo de obra) es **POR DEFINIR** con Integratel y CoE Observabilidad (P-16).

### 9.2 Logging estructurado y trazabilidad (`CoE Observabilidad 05`)

- **Formato obligatorio:** logs en **JSON estructurado** (no texto libre concatenado).
- **Campos mínimos obligatorios:** `timestamp` (UTC ISO-8601), `level` (`DEBUG` **prohibido en `prod`**), `service`, `version`, `environment`, `traceId`, `spanId`, `message`, `category` (`security`, `business`, `system`, `performance`, `audit`) y `statusCode`.
- **Seguridad en logs:** **prohibido** imprimir contraseñas, tokens JWT, secretos, claves API o PII en claro; ofuscar identificadores sensibles y truncar stacktraces a **2 KB**.
- **Correlación E2E:** los **4 headers UNICA** (`UNICA-ServiceId`, `UNICA-PID`, `UNICA-Application`, `UNICA-User`) viajan desde el Frontend hasta cada microservicio y se propagan en llamadas salientes ([FrontEnd 06](../02_contexto/lineamientos_coe/FrontEnd/06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)).
- **Infraestructura y colectores:** CloudWatch y SNS cubren alarmas de infraestructura (Escala v1.2). El `cfg/Dockerfile` trae New Relic comentado (activar solo si la criticidad y suscripción lo indican). La conexión entre la telemetría de Genesis, el OTel Collector on-premise de Escala y el reemplazo de la auditoría Humio de Genesis 1.x ([Integración 26](../02_contexto/lineamientos_coe/Integraci%C3%B3n/26_Lineamientos%20para%20Auditor%C3%ADa.md)) queda en **P-6 y P-17**.

### 9.3 Operación en Kubernetes y FinOps (`Integración 37`, `CoE FinOps`)

- **Probes obligatorios:** exponer `/actuator/health/liveness` y `/actuator/health/readiness` (un pod no debe declararse listo sin conectividad válida a su configuración/dependencias críticas).
- **Dimensionamiento:** declarar `requests` y `limits` de CPU/memoria en todos los despliegues ([Integración 37](../02_contexto/lineamientos_coe/Integraci%C3%B3n/37_Limite%20de%20recursos%20con%20Kubernetes%20en%20OCP.md)) y configurar **HPA** (Horizontal Pod Autoscaler) en módulos de carga variable (`fija`, `despliegue`).
- **FinOps:** etiquetar todos los recursos AWS por `proyecto=gesosis`, `dominio`, `ambiente` (`dev`/`qa`/`prod`) y `centro-costo`, y acordar con Escala ventanas de apagado/escalado reducido en `dev` y `qa` fuera de horario laboral.

---

## 10. Imagen Docker

### 10.1 Lo que ya trae Genesis (confirmado)

El arquetipo hexagonal Genesis 4.0.0 incluye `cfg/Dockerfile` ([Integración 17](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md), sección 12) con:

- Imagen base `eclipse-temurin:25-jre-alpine` (fija Java 25).
- Usuario no-root `app` (UID 10001, GID 20001).
- Zona horaria `America/Lima`.
- Arranque `java --enable-native-access=ALL-UNNAMED $JAVA_OPTS -jar app.jar`.
- `HEALTHCHECK` contra `/actuator/health`.
- New Relic opcional y comentado.

**Conclusión:** cada microservicio **DEBE** usar el `cfg/Dockerfile` del arquetipo sin cambiar la imagen base de Java. Las vulnerabilidades del sistema operativo se corrigen reconstruyendo la imagen con la última `eclipse-temurin:25-jre-alpine`, no tocando el `pom.xml`.

### 10.2 Lo que NO trae Genesis (vacío detectado)

Genesis no define una **imagen base corporativa propia** publicada en un registro. Cada microservicio parte directamente de `eclipse-temurin`, lo que implica reconstrucciones desincronizadas y ausencia de un punto único para certificados corporativos.

**Propuesta (POR DEFINIR quién la mantiene; se asume Global R, eventualmente como imagen base de Integratel):** una imagen base que envuelve la de Genesis sin cambiar Java, usuario ni zona horaria, publicada en ECR con etiqueta semántica inmutable:

```dockerfile
# Imagen base GESOSIS. Envuelve la imagen definida por Genesis 4.0.0
# sin cambiar Java, usuario ni zona horaria. Se publica en ECR con etiqueta versionada.
FROM eclipse-temurin:25-jre-alpine

ARG BASE_IMAGE_VERSION=1.0.0
LABEL org.opencontainers.image.title="gesosis-java25-runtime" \
      org.opencontainers.image.version="${BASE_IMAGE_VERSION}" \
      org.opencontainers.image.description="Imagen base GESOSIS alineada a Genesis 4.0.0"

RUN apk upgrade --no-cache \
 && apk add --no-cache tzdata ca-certificates curl \
 && cp /usr/share/zoneinfo/America/Lima /etc/localtime \
 && echo "America/Lima" > /etc/timezone \
 && addgroup -g 20001 app \
 && adduser -D -u 10001 -G app app \
 && mkdir -p /app \
 && chown app:app /app

ENV TZ=America/Lima

WORKDIR /app
USER 10001:20001
```

Para usarla, el `cfg/Dockerfile` del microservicio cambiaría solo la línea `FROM`. Antes de adoptarla se **DEBE** confirmar con DevOps Genesis que la shared library de Jenkins lo permite (P-7). Mientras tanto, se usa el `cfg/Dockerfile` del arquetipo tal cual.

### 10.3 Reglas de seguridad de imágenes

1. Nunca `ENV` ni `ARG` con secretos.
2. Nunca copiar `.env`, `settings.xml`, `.npmrc` ni certificados privados en imágenes de runtime.
3. Etiquetas inmutables; prohibido `latest` en despliegues.
4. Escaneo de imagen obligatorio antes de publicar en ECR.
5. La imagen de **desarrollo local** (JDK, Maven, Node, pnpm) se describe en la [Guía de Levantamiento Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md) y **nunca** se despliega.

---

## 11. Arquitectura hexagonal, seguridad y frontend

### 11.1 Capas del microservicio hexagonal (`Integración 17`)

> **Regla de oro:** el dominio es 100% puro (no importa Spring, JPA, AWS SDK ni `GenesisException`). Las excepciones de dominio se traducen a `ApiError` / catálogo de errores exclusivamente en `GlobalExceptionHandler` (`adapter/in/rest`).

```mermaid
flowchart LR
    subgraph IN ["Adaptadores de entrada (infrastructure/adapter/in)"]
        REST["Controlador REST WebFlux + @Valid + HttpMapper"]
        ERRH["GlobalExceptionHandler (ApiError / Catálogo)"]
        CONS["Consumidor SQS"]
    end
    subgraph APP ["Aplicación (application)"]
        PIN["Puertos de entrada (*UseCase)"]
        UC["Casos de uso (*UseCaseImpl)"]
    end
    subgraph DOM ["Dominio puro (domain)"]
        ENT["Modelos X.of() e invariantes"]
        EXC["Excepciones puras de dominio"]
        POUT["Puertos de salida (*Repository / *Port)"]
    end
    subgraph OUT ["Adaptadores de salida (infrastructure/adapter/out)"]
        REPO["PersistenceAdapter (PostgreSQL / JPA)"]
        PUB["Publicador EventBridge"]
        SECC["Cliente del dominio security"]
        S3A["Adaptador S3 (Presigned URLs)"]
        LEG["Cliente WebClient On-Prem"]
    end

    REST --> PIN
    REST -.-> ERRH
    CONS --> PIN
    PIN --> UC
    UC --> ENT
    UC --> POUT
    ENT --> EXC
    EXC -.->|"Traducidas en borde HTTP"| ERRH
    POUT --> REPO
    POUT --> PUB
    POUT --> SECC
    POUT --> S3A
    POUT --> LEG
```

> **Alerta de portabilidad del Catálogo de Errores (`Integración 43`):** el servicio corporativo gRPC `ms-genesis-catalogerror` depende hoy de **AKS + Azure Table Storage + Managed Identity** y no es portable automáticamente a AWS. Mientras Arquitectura Genesis define su despliegue o equivalente en AWS EKS (P-17), los microservicios GESOSIS **DEBEN** centralizar el mapeo de errores en `GlobalExceptionHandler` (`ApiError`) con códigos estandarizados para que el acople al catálogo gRPC no toque ni el dominio ni los casos de uso.

### 11.2 Reglas obligatorias de programación Backend

| Regla | Detalle / Verificación | Fuente |
|---|---|---|
| **Dominio puro y corte hexagonal** | `domain` y `application` no importan Spring Web, DTOs, JPA ni AWS SDK; validado por `HexagonalArchitectureTest` (ArchUnit). | [Integración 17](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) |
| **API First y versionamiento** | Contrato OpenAPI definido antes de codificar; URIs en plural `/<servicio>/v1/<recurso>`, JSON `camelCase`, fechas UTC ISO-8601 (`Z`). | [Gobierno API 03](../02_contexto/lineamientos_coe/Gobierno%20de%20API/03_OpenAPI%20Specification.md), [19](../02_contexto/lineamientos_coe/Gobierno%20de%20API/19_Clasificaci%C3%B3n%20y%20tipolog%C3%ADa%20de%20APIs.md), [22](../02_contexto/lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md), [25](../02_contexto/lineamientos_coe/Gobierno%20de%20API/25_Versionamiento%20de%20API.md) |
| **Validación y seguridad en código** | `@Valid` obligatorio en todo `@RequestBody`, SQL siempre parametrizado (`:param`), sin secretos, dependencias gestionadas por `genesis-bom`. | [Integración 29](../02_contexto/lineamientos_coe/Integraci%C3%B3n/29_Seguridad%20en%20Java.md), [30](../02_contexto/lineamientos_coe/Integraci%C3%B3n/30_Vulnerabilidades%20en%20librer%C3%ADas%20de%20terceros.md) |
| **Security Headers y CORS** | Garantizar `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: sameorigin`, `Referrer-Policy: no-referrer`, `Permissions-Policy` y CORS restringido al dominio del Shell. | [CoE Seguridad 09](../02_contexto/lineamientos_coe/CoE%20Seguridad/09_Security%20Headers.md) |
| **Calidad local bloqueante** | Checkstyle ($\le 120$ caracteres, sin star-imports), SpotBugs = 0, JaCoCo $\ge 90\%$ y `dependency:analyze-only` validados por `mvn clean verify` (hook `pre-push`). | Arquetipo Genesis 4.0.0 |
| **Peer Review obligatorio** | Todo PR hacia `develop` pasa revisión técnica entre pares (método Fagan) antes del merge `SQUASH` del LT. | [CoE Seguridad 10](../02_contexto/lineamientos_coe/CoE%20Seguridad/10_Peer-review.md) |

### 11.3 Estructura y reglas obligatorias de Frontend (`Shell` y `MFE`)

- **Arquitectura:** Shell única (`ng-genesis-gesosis-shell`) + 1 MFE remoto por dominio (`ng-genesis-mf-<dominio>`, clave federada y ruta `/mfe-<dominio>` — ej. `mfe-security` en `/mfe-security` — para evitar colisión con los prefijos API `/<dominio>/v1/...`) con **Native Federation** y arquitectura hexagonal por feature (`domain`, `application`, `infrastructure`, `presentation`), validada por ESLint (`no-restricted-imports`) ([FrontEnd 03](../02_contexto/lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md), [FrontEnd 13](../02_contexto/lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)).
- **Design System obligatorio:** construir toda la UI exclusivamente con **`@tdp/st-design-components`** (`CUSTOM_ELEMENTS_SCHEMA`, eventos `tdpOnInput`, tokens CSS `--tdp-color-*`). **Prohibido** instalar Angular Material, PrimeNG o Bootstrap.
- **Comunicación inter-MFE:** Shell $\rightarrow$ MFE por `props`/bindings; MFE $\rightarrow$ Shell por callbacks; MFE $\leftrightarrow$ MFE únicamente por **`VaEventBus` (`@tdp/va-core`)** o `CustomEvent` tipado. **Prohibido** usar `localStorage`, `sessionStorage` o `IndexedDB` como bus de eventos.
- **Trazabilidad y sesión:** toda petición HTTP viaja con el interceptor de los **4 headers UNICA** ([FrontEnd 06](../02_contexto/lineamientos_coe/FrontEnd/06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md)) + `Authorization: Bearer <JWT Cognito>`.
- **Calidad y dependencias:** usar estrictamente **`pnpm`** (`pnpm install --frozen-lockfile`, `npm install` prohibido), ejecutar `pnpm run lint && pnpm test && pnpm run build` (o `pnpm run validate`), emitir reporte **`lcov.info`** para SonarQube (sin LCOV marca `0%`) y apuntar a cobertura $\ge 80\%$ en MFE / $\ge 90\%$ en arquetipo ([FrontEnd 08](../02_contexto/lineamientos_coe/FrontEnd/08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md); umbral final del equipo en P-9).

### 11.4 Flujo práctico E2E para implementar una Historia de Usuario en GESOSIS

Cada vez que un desarrollador toma una Historia de Usuario (`HU-[DOM]-XXX`), sigue este flujo sobre los proyectos actuales:

1. **Leer contrato y reglas (Docs-as-Code):** revisar el flujo en `02_contexto/flujos/<dominio>/`, las reglas `RN-*` en `01_glosario/reglas_negocio/` y las especificaciones funcional y técnica en `05_historias/<HU>/`.
2. **Base de datos (si hay DDL/DML):** crear los scripts `.sql` en el repositorio Liquibase (`db-gesosis-<dominio>-postgresql/src/scripts/<version>/`) respetando las reglas del *Query Safety Validator* (sección 7.3) y probarlos en `postgres-local`.
3. **Backend (`ms-genesis-<dominio>`):** implementar el nuevo recurso copiando el molde hexagonal `Product` (`Request` $\rightarrow$ `HttpMapper` $\rightarrow$ `Domain` $\rightarrow$ `UseCase` $\rightarrow$ `PersistenceAdapter` $\rightarrow$ `GlobalExceptionHandler`), agregar tests espejo en todas las capas y validar `mvn clean verify` en verde.
4. **Frontend (`ng-genesis-mf-<dominio>` y `ng-genesis-gesosis-shell`):** crear el feature hexagonal consumiendo el endpoint con el interceptor UNICA y componentes `@tdp/st-design-components`; verificar que el MFE expone sus `./Routes` en `federation.config.js` y que la Shell lo carga vía `federation.manifest.json` protegido por permisos de `security`; validar `pnpm run lint`, `pnpm test` (LCOV) y `pnpm run build`.
5. **Entrega (GitFlow 2.0):** abrir PR desde `feature/TIOLIM-XYZ-<desc>` hacia `develop` con título `[TIOLIM-XYZ]- <descripción>` y completar Peer Review antes del merge `SQUASH` del LT.

---

## 12. CI/CD con Jenkins

### 12.1 Ambientes

| Ambiente Escala | Rol en Genesis | Uso |
|---|---|---|
| Dev | `dev` | Integración continua desde `develop` |
| QA | `cert` (Certificación) | Pase con `TIOLIM`; pruebas de aceptación |
| Prod | `prod` (Producción) | Promoción del artefacto certificado (sin recompilar) |

Son los mismos servidores montados por Escala; no hay ambientes adicionales.

### 12.2 Pipeline de microservicio

```mermaid
flowchart LR
    S(["🟢 Push o PR en Bitbucket"]) --> C1["Checkout"]
    C1 --> C2["SecretsSearch"]
    C2 --> C3["CodeQuality: tests, JaCoCo y SonarQube"]
    C3 --> C4["Build con JDK 25 y publish en Artifactory genesis-mvn"]
    C4 --> C5["Package aws_ecr: imagen desde cfg/Dockerfile"]
    C5 --> C6["Delivery aws_eks: Helm con Config Server"]
    C6 --> C7["DastScan"]
    C7 --> C8["Promote Release o Production"]
    C8 --> F(["🔴 Fin"])
```

Configuración obligatoria en `cfg/devops.properties` y `cfg/sonar.properties`:

- Repositorio creado vía `repository_create` y job vía `pipeline_gencli` con **JDK 25**.
- `package`: `aws_ecr` (el host de ECR se resuelve desde el secreto Jenkins `aws-cta-{team}-{env}`; no escribir cuenta, región ni repo en el archivo).
- `delivery`: `aws_eks` con `configServerEnabled=true`; opciones Azure (`maven_docker`, `azure_aks`) comentadas.
- En **`cert`**, `CodeQuality` (con `cfg/sonar.properties`) y `SecretsSearch` son siempre **mandatorios**.
- SemVer en `pom.xml`: `X.X.X-SNAPSHOT` en `dev` y `X.X.X` (sin `-SNAPSHOT`) en `cert`/`prod`.

### 12.3 Pipeline de frontend (`CoE Devops 21 y 22`)

| # | Stage | Qué hace |
|:-:|---|---|
| 1 | Checkout | Descarga fuentes y selecciona el agente `agent-aws` |
| 2 | SecretsSearch | Escaneo de secretos (obligatorio en `cert`) |
| 3 | Prepare | Configura `.npmrc` y ejecuta `pnpm install --frozen-lockfile` |
| 4 | CodeQuality | Vitest (`lcov.info`) y SonarQube (obligatorio en `cert`) |
| 5 | Build | `ng build` |
| 6 | Delivery | Publica en S3 (`aws_s3`) e invalida CloudFront vía credencial `aws-s3-<célula>-<key>-<env>` |
| 7 | DastScan | Escaneo dinámico |
| 8 | Promote | Release o Production según GitFlow |

Configuración obligatoria ([CoE Devops 21](../02_contexto/lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) y [22](../02_contexto/lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)): `language=node`, `pckmgr=pnpm`, job en `pipeline_gencli` con `TIPO=Frontend`, `TECNOLOGIA=NODE24`, `PERFIL=Web AWS`, **`KEY=web`** (clave para que invalide CloudFront), y en `cfg/devops.properties` solo `bucket`, `sourcePaths` y `destinationPrefix` (nunca cuenta, región, rol ni CloudFront ID). Nunca declarar `publishConfig.registry` en `package.json`.

### 12.4 Pipeline de base de datos

Pipeline Liquibase independiente ([CoE Devops A09](../02_contexto/lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md), [A10](../02_contexto/lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md) y [A12](../02_contexto/lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)), descrito en la sección 7.

### 12.5 Ramas (`CoE Devops 09 y 14`)

```mermaid
flowchart LR
    FE["feature/TIOLIM-XYZ"] -->|"PR con squash aprobado por el LT"| DV["develop"]
    DV -->|"Despliegue automático"| ENV1["Dev"]
    DV --> RL["release"]
    RL -->|"Pase con TIOLIM"| ENV2["QA o certificación"]
    RL -->|"PR con CRQ"| MA["main o master"]
    MA -->|"Promoción del artefacto certificado"| ENV3["Producción"]
    HF["hotfix"] --> MA
```

Títulos obligatorios de PR: `[TIOLIM-XYZ]- <descripción>` o `[CRQ000055555]- <descripción>` ([CoE Devops 09](../02_contexto/lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md) y [14](../02_contexto/lineamientos_coe/CoE%20Devops/14_Gesti%C3%B3n%20Ramas%20Branching%20Model.md)).

### 12.6 Responsabilidades (RACI resumido de Escala v1.2)

| Elemento | Escala | Global R | Integratel |
|---|:-:|:-:|:-:|
| Landing Zone, VPC, EKS, RDS, Terraform | R/A | C | I |
| Cognito y federación con Azure AD | R/A | C | C |
| Alta y baja de usuarios en Azure AD | I | I | R/A |
| Roles y permisos en GESOSIS (`security`) | I | R/A | C |
| Microservicios, esquemas y migraciones Liquibase | I | R/A | I |
| Contratos de eventos | C | R/A | I |
| Pipelines de aplicación | C | R/A | I |
| Imagen base corporativa | C | R (por definir) | A (por definir) |

---

## 13. Instrucciones para la IA que procese este documento

```text
Rol: eres asistente de arquitectura y desarrollo del proyecto GESOSIS. Trabajas con esta guía
(ARQUITECTURA_REFERENCIA_GESOSIS_GENESIS_AWS.md), GUIA_DESARROLLO_GENESIS_COE.md,
GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md y el catálogo de dominios en 01_glosario/dominios/.

Reglas obligatorias:
1. La propuesta de infraestructura Escala v1.2 manda sobre cualquier otra fuente (sección 1).
2. Si un lineamiento Genesis menciona un servicio de Azure, aplica su equivalente AWS de la sección 1.
3. No reabras las decisiones D-1 a D-14 (sección 2).
4. Cognito solo autentica; los roles son internos de GESOSIS (dominio security, basado en
   01_glosario/dominios/usuarios.md). Nunca propongas roles desde grupos de Azure AD ni crear
   identidades corporativas desde GESOSIS.
5. Mantén el dominio hexagonal 100% puro: nunca pongas Spring, JPA, AWS SDK ni GenesisException
   dentro de domain; traduce excepciones de dominio en GlobalExceptionHandler (adapter/in/rest).
6. No cambies la imagen base de Java del cfg/Dockerfile de Genesis (eclipse-temurin:25-jre-alpine).
7. No pongas secretos en código, YAML versionado ni imágenes; en Config Server Genesis 4.0.0 usa
   aws-secrets-manager, archivos <app>.yml sin sufijo -env y sintaxis {secret}ruta#campo.
8. Un microservicio pertenece a un solo dominio, un namespace y una base de datos; en local usa
   PostgreSQL 16 (postgres-local) + H2 solo en scope test, con ddl-auto: none y HikariCP.
9. Las migraciones Liquibase siguen CoE Devops A10/A12: nomenclatura db-[team]-[bd]-[motor],
   cfg/db.changelog-root.xml ($VERSION intacto) y scripts .sql en src/scripts/<version>/.
10. Frontend: Angular 22.2.6, pnpm 12.14.0, Node >= 24, @tdp/st-design-components, VaEventBus
    (nunca localStorage como bus), 4 headers UNICA y reporte LCOV en Vitest.
11. Fechas en APIs, logs JSON y eventos siempre en ISO-8601 UTC (Z); prohibido PII/JWT en logs.
12. Lo marcado "POR DEFINIR" no se asume; pregunta o deja la decisión explícita. Lo marcado
    "SUGERIDO" o "ilustrativo" no es contrato.

Al responder: cita la sección o el lineamiento que respalda cada afirmación e indica si es
"confirmado", "sugerido" o "por definir".
```

---

## 14. Preguntas abiertas (y trazabilidad de cerradas)

| # | Pregunta | Estado | Quién responde | Impacto |
|:-:|---|:-:|---|---|
| P-1 | Para llamadas M2M protegidas por Cognito, ¿se usa OAuth2 Client Credentials estándar en lugar de `token-m2m` ([Integración 51](../02_contexto/lineamientos_coe/Integraci%C3%B3n/51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md), diseñado para Keycloak/3Scale)? *(Nota: Integración 50 ya soporta AWS DynamoDB para APIs on-prem).* | Abierta | DevOps / Arquitectura Genesis | Validación JWT y llamadas M2M |
| P-2 | ¿Qué claim del JWT de Cognito se usa como identificador estable del usuario (`sub`, correo, `objectId` de Azure AD)? | Abierta | Escala | Llave del usuario en RDS3 |
| P-3 | ¿El usuario se registra en GESOSIS automáticamente en su primer ingreso o lo registra antes un administrador? | Abierta | Equipo GESOSIS | Flujo 5.2 |
| P-4 | ¿Los microservicios consultan permisos al dominio `security` en cada petición (con caché) o se emite un token interno con permisos? | Abierta | Global R | Rendimiento y tiempo de reacción a cambios de rol |
| P-5 | ¿Cuál es la duración del token de acceso y del refresh token en Cognito? | Abierta | Escala | Ventana de acceso tras una baja |
| P-6 | ¿Cómo se integra la telemetría de Genesis con el OTel Collector y el backend on-premise de Escala? | Abierta | Escala / CoE Observabilidad | Visibilidad en producción |
| P-7 | ¿La shared library de Jenkins permite cambiar el `FROM` del `cfg/Dockerfile` por una imagen base GESOSIS? ¿Quién la mantiene? | Abierta | DevOps Genesis / Global R | Imagen corporativa |
| P-8 | ¿Un repositorio Liquibase por módulo/BD (`db-gesosis-fija-postgresql`) o por instancia RDS? | Abierta | Global R / DevOps | Organización Liquibase A10 |
| P-9 | ¿Cobertura mínima obligatoria del MFE en SonarQube: 80 % (referencia FrontEnd 13) o 90 % (arquetipo)? | Abierta | LT / CoE FrontEnd | Quality gate |
| P-10 | **AWS Secrets Manager confirmado por Escala.** Pendiente cerrar en sesión: mecanismo de auth en RDS Proxy (recomendado: Password Auth en Secrets Manager + TLS frente a IAM Auth), estructura JSON/ARNs de secretos, modo TLS (`require` vs `verify-full`) y conectividad de agentes Jenkins Liquibase. | En curso | Escala / Global R | D-7, Config Server y Liquibase |
| P-11 | ¿Se activará RDS Proxy? **CERRADA:** confirmado por Escala — **RDS Proxy habilitado en `soporte` y `seguridad`** (`seguridad` solo accesible vía Proxy); `core` usa endpoints Writer/Reader directos. | **Cerrada** | Escala | D-8 y dimensionamiento HikariCP |
| P-12 | ¿Qué políticas de Gobierno de API (cuotas, versionado, validación JWT, CORS, Security Headers) se configuran en API Gateway? | Abierta | Escala / Global R | Seguridad de APIs |
| P-13 | ¿De qué registro npm salen `@tdp/*`? **CERRADA:** se requieren ambos en `.npmrc` (`genesis-npm-prod` para `@itp/itp-cli`/base y `genesis-npm-dev` para `@tdp/*`), validado en [Guía Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md). | **Cerrada** | Equipo GESOSIS | `.npmrc` local resuelto |
| P-14 | ¿Qué puerto usa `federation.manifest.json` del Shell para el MFE? **CERRADA:** puerto `4201` (`http://localhost:4201/remoteEntry.json`) con `"host": "0.0.0.0"` en `angular.json`, validado en [Guía Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md). | **Cerrada** | Equipo GESOSIS | Levantamiento local resuelto |
| P-15 | **Nueva:** ¿Los usuarios externos de **EECC / Contratistas / Torreros** (definidos en `usuarios.md`) ingresan como cuentas/invitados en el Azure AD de Integratel o como usuarios nativos en Cognito? | Abierta | Integratel / Escala | Diseño de autenticación D-2/D-3 |
| P-16 | **Nueva:** ¿Cuál es la categoría de criticidad oficial de GESOSIS según CoE Observabilidad 04 (Crítica vs Importante)? | Abierta | Integratel / CoE Observabilidad | SLAs, retención y alertas (sección 9) |
| P-17 | **Nueva:** ¿Cómo opera en AWS EKS el servicio gRPC `ms-genesis-catalogerror` (hoy acoplado a AKS/Azure Table Storage según `Integración 43`) y si la auditoría Humio (`Integración 26`) se reemplaza por logs JSON? | Abierta | Arquitectura Genesis | Manejo de errores y auditoría |
| P-18 | **Nueva:** ¿Se separan Shell (fallback SPA `403/404 -> /index.html`) y MFEs (CORS + `404` real) en 2 distribuciones CloudFront (patrón CoE DevOps 22) o en behaviors/paths aislados? | Abierta | Escala / Global R | Despliegue estable de MFEs |

---

## 15. Próximos pasos y alineación del repositorio de especificaciones

1. Validar esta versión `1.1` con el LT y circularla al equipo.
2. Cerrar con **Escala** las preguntas P-2, P-5, P-6, P-10 (detalles de auth Proxy/TLS/Jenkins Liquibase), P-12, P-15 y P-18.
3. Cerrar con **Arquitectura / DevOps Genesis** las preguntas P-1, P-7 y P-17.
4. Cerrar con **Integratel / CoE Observabilidad** la criticidad de GESOSIS (P-16) y arrancar el diseño detallado de **`ms-genesis-security`** + **`ng-genesis-mf-security`** sobre [`01_glosario/dominios/usuarios.md`](../01_glosario/dominios/usuarios.md) (primer dominio en salir a producción según Escala).
5. Aprobar o descartar el catálogo de eventos sugerido (sección 8).
6. **Sincronizar [`02_contexto/stack-tecnologico.md`](../02_contexto/stack-tecnologico.md) y [`02_contexto/target-springboot-aws-to-be.md`](../02_contexto/target-springboot-aws-to-be.md)** tras la aprobación del LT para eliminar las divergencias actuales (que impactan las Historias Técnicas generadas por IA):

| Tecnología en `02_contexto/stack-tecnologico.md` (desactualizado) | Estándar real vigente (Escala v1.2 + Genesis 4.0.0) |
|---|---|
| Java 21 LTS + Spring Boot 3.3.x | **Java 25** + **Spring Boot 4.1.1 WebFlux** (`parent-spring 4.0.0`) |
| Angular 17+ | **Angular 22.2.6** + Native Federation + `pnpm 12.14.0` |
| Amazon Aurora PostgreSQL 16.x | **Amazon Aurora PostgreSQL 16.13** confirmado por Escala (3 clusters: `core`, `soporte` vía Proxy, `seguridad` solo vía Proxy, TLS obligatorio) |
| Amazon MSK (Apache Kafka) | **Amazon EventBridge + Amazon SQS (DLQ)** |
| Flyway 10.x | **Liquibase** (estándar CoE DevOps A09/A10/A12 `.sql`) |
| Contenedor Eclipse Temurin 21 distroless | **`eclipse-temurin:25-jre-alpine`** (`cfg/Dockerfile` Genesis 4.0.0) |

---

## 16. Mapa de referencias y guías relacionadas

| Tema | Documentos de referencia |
|---|---|
| **Guías del equipo GESOSIS** | [Guía de Levantamiento Local](GUIA_LEVANTAMIENTO_LOCAL_GENESIS.md) · [Guía de Desarrollo Genesis + CoE](GUIA_DESARROLLO_GENESIS_COE.md) · [Catálogo Usuarios y Roles RBAC](../01_glosario/dominios/usuarios.md) |
| **Genesis 4.0.0 y Backend** | [Contenido Genesis 4.0.0](../02_contexto/lineamientos_coe/Integraci%C3%B3n/13_Contenido.md) · [Microservicio Hexagonal](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md) · [Lineamientos Integración](../02_contexto/lineamientos_coe/Integraci%C3%B3n/20_LINEAMIENTOS.md) · [Seguridad en Java](../02_contexto/lineamientos_coe/Integraci%C3%B3n/29_Seguridad%20en%20Java.md) |
| **Config Server, Errores y Tokens** | [Config Server y Secretos](../02_contexto/lineamientos_coe/Integraci%C3%B3n/47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md) · [Operación Catálogo Errores](../02_contexto/lineamientos_coe/Integraci%C3%B3n/43_Operaci%C3%B3n%20y%20gobierno%20del%20cat%C3%A1logo%20de%20errores.md) · [Token On-Premise AWS/Azure](../02_contexto/lineamientos_coe/Integraci%C3%B3n/50_Token%20On-Premise%20%28genesis-spring-tokenonpremise-starter%29.md) · [Token M2M K8s](../02_contexto/lineamientos_coe/Integraci%C3%B3n/51_Token%20M2M%20con%20federaci%C3%B3n%20de%20Kubernetes%20%28AKS%20y%20EKS%29.md) |
| **Frontend MFE y Trazabilidad** | [Arquetipo Angular Hexagonal](../02_contexto/lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md) · [Trazabilidad UNICA](../02_contexto/lineamientos_coe/FrontEnd/06_TRAZABILIDAD%20EN%20LAS%20APLICACIONES.md) · [Pruebas Unitarias](../02_contexto/lineamientos_coe/FrontEnd/08_BUENAS%20PRACTICAS%20PRUEBAS%20UNITARIAS.md) · [MicroFrontends Corporativos](../02_contexto/lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md) |
| **Gobierno API, Seguridad y Observabilidad** | [RESTful API](../02_contexto/lineamientos_coe/Gobierno%20de%20API/22_RESTful%20API.md) · [Versionamiento API](../02_contexto/lineamientos_coe/Gobierno%20de%20API/25_Versionamiento%20de%20API.md) · [Security Headers](../02_contexto/lineamientos_coe/CoE%20Seguridad/09_Security%20Headers.md) · [Peer-review](../02_contexto/lineamientos_coe/CoE%20Seguridad/10_Peer-review.md) · [Observabilidad 04](../02_contexto/lineamientos_coe/CoE%20Observabilidad/04_Lineamientos%20de%20Observabilidad.md) · [Logging 05](../02_contexto/lineamientos_coe/CoE%20Observabilidad/05_%F0%9F%93%91%20Lineamiento%20de%20Logging%20para%20Observabilidad.md) |
| **DevOps, Liquibase y AWS MFE** | [WorkFlow DevOps 2.0](../02_contexto/lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md) · [Nomenclatura Bitbucket](../02_contexto/lineamientos_coe/CoE%20Devops/11_Nomenclatura%20repositorio%20%28Bitbucket%29.md) · [MFE AWS DevOps Properties](../02_contexto/lineamientos_coe/CoE%20Devops/21_FrontEnd%20AWS%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Microfrontend%20S3.md) · [Pipeline MFE AWS](../02_contexto/lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md) · [Liquibase A09](../02_contexto/lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md) · [Estructura Liquibase A10](../02_contexto/lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md) · [Query Safety Validator A12](../02_contexto/lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md) |
