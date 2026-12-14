# Guía Práctica de Levantamiento Local — GESOSIS (Genesis 4.0.0 + Angular MFE + Liquibase)

> **Propósito:** Guía operativa paso a paso para que cualquier desarrollador que ingrese al equipo de **GESOSIS** configure su máquina desde cero y levante localmente la base de datos **PostgreSQL 16**, las migraciones **Liquibase**, los **Microservicios Hexagonales (`ms-genesis-*`)**, los **MicroFrontends (`ng-gesosis-mf-*`)** y la **App Shell (`ng-gesosis-shell`)** usando puertos fijos sin colisiones.  
> **Documentos rectores:** [GUIA_BASE_DESARROLLO_GESOSIS.md](GUIA_BASE_DESARROLLO_GESOSIS.md) · [stack-tecnologico.md](stack-tecnologico.md) · [target-springboot-aws-to-be.md](target-springboot-aws-to-be.md)

---

## 1. Mapa Oficial de Puertos, Repositorios y Bases de Datos Locales

Todo el equipo utiliza exactamente estos repositorios, puertos y esquemas locales para que varios módulos puedan ejecutarse simultáneamente sin conflictos:

### 1.1 Frontend (`ng-gesosis-*` · Angular 22 + Native Federation + Node 24 + `pnpm 12`)

| Aplicación / Dominio | Repositorio Bitbucket / Local | Clave en `federation.manifest.json` | Puerto Local | Prefijo Ruta en Shell |
|---|---|---|---:|---|
| **App Shell (Host Único)** | `ng-gesosis-shell` | *(Host)* | **`4200`** | `/login`, `/welcome`, `/forbidden` |
| **MFE Red Fija** | `ng-gesosis-mf-fija` | `mf-fija` | **`4201`** | `/fija` |
| **MFE +Despliegue** | `ng-gesosis-mf-masdespliegue` | `mf-despliegue` | **`4202`** | `/despliegue` |
| **MFE Sites Inventory** | `ng-gesosis-mf-sitesinventory` | `mf-sites` | **`4203`** | `/sites-inventory` |
| **MFE PangeaCo** | `ng-gesosis-mf-pangea` | `mf-pangea` | **`4204`** | `/pangea` |
| **MFE Ticketera** | `ng-gesosis-mf-ticketera` | `mf-ticketera` | **`4205`** | `/ticketera` |
| **MFE Security / AuthZ** | `ng-gesosis-mf-security` | `mf-security` | **`4206`** | `/security` |

### 1.2 Backend (`ms-genesis-*` · Java 25 + Spring Boot 4.1.1 WebFlux Hexagonal) y Base de Datos

| Dominio | Repositorio Backend (`itp microservice`) | Puerto Local | Base PostgreSQL Local (`:5432`) *(equivalente Aurora 16.13)* | Esquema PostgreSQL |
|---|---|---:|---|---|
| **Red Fija** | `ms-genesis-fija` | **`18081`** | `gesosis_rds1_core` | `fija` |
| **+Despliegue** | `ms-genesis-masdespliegue` | **`18082`** | `gesosis_rds1_core` | `despliegue` |
| **Sites Inventory** | `ms-genesis-sitesinventory` | **`18083`** | `gesosis_rds2_soporte` | `sites_inventory` |
| **PangeaCo** | `ms-genesis-pangea` | **`18084`** | `gesosis_rds2_soporte` | `hist_pangeaco` |
| **Ticketera** | `ms-genesis-ticketera` | **`18085`** | `gesosis_rds2_soporte` | `ticketera` |
| **Security / AuthZ** | `ms-genesis-security` | **`18086`** | `gesosis_rds3_security` | `security` |
| *Config Server (Opcional local)* | `ms-genesis-configserver` | **`18888`** | N/A | N/A |
| **PostgreSQL 16 Local** | Contenedor Docker `gesosis-postgres` | **`5432`** | `gesosis_rds1_core`, `gesosis_rds2_soporte`, `gesosis_rds3_security` | Todos los esquemas |

---

## 2. Paso 0: Accesos Corporativos (`CADEVOPS`)

Antes de configurar tu equipo, solicita a tu Líder Técnico (LT) los accesos en Jira (`CADEVOPS`, ver [06_Formatos Solicitud de accesos](lineamientos_coe/CoE%20Devops/06_Formatos%20Solicitud%20de%20accesos.md)):

1. **Bitbucket:** acceso a los repositorios `ng-gesosis-*`, `ms-genesis-*`, `cfg-gesosis-*` y `db-gesosis-*`.
2. **JFrog Artifactory (`https://artifactory.genesiswebapps.net`):**
   * Maven: **`genesis-mvn-prod`** (lectura).
   * NPM: **`genesis-npm-dev`** (scopes `@itp` y `@tdp`), **`gesosis-npm-dev`** (registro de mesa) y/o **`genesis-npm-prod`**.
3. **Jenkins y SonarQube:** acceso al folder de equipo para pipelines y Quality Gates.

---

## 3. Paso 1: Prerrequisitos del Entorno Local

Elige **una** de estas dos formas de trabajo según tu sistema operativo (ambas garantizan paridad Linux con EKS/Jenkins):

### Opción A (Recomendada): WSL2 Ubuntu / Linux Nativo (`sdkman` + `nvm` + Docker Desktop)

1. **Docker Desktop** activo con integración WSL2 habilitada (`docker --version`).
2. **Java 25 + Maven 3.9.9 vía `sdkman`:**
   ```bash
   sdk install java 25-tem
   sdk install maven 3.9.9
   java -version && mvn -v
   ```
3. **Node 22 LTS + Node 24 LTS + `pnpm 12` vía `nvm`:**
   * `@itp/itp-cli` está validado oficialmente por el CoE en **Node 22** ([15_ITP CLI](lineamientos_coe/Integraci%C3%B3n/15_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md)).
   * Los proyectos Angular 22 (`ng-gesosis-*`) traen `.nvmrc = 24` y exigen **`node >= 24`** y **`pnpm@12.14.0`**.
   ```bash
   nvm install 22 && nvm alias default 22
   nvm install 24
   nvm use 24 && npm install -g pnpm@12
   nvm use 22
   ```
4. **Carpeta ordenada sugerida en WSL2:**
   ```bash
   mkdir -p ~/projects/gesosis/{backend,frontend,db,infra-local}
   ```

### Opción B (Alternativa en Windows Nativo): Contenedor Docker de Desarrollo

Si trabajas directo desde PowerShell en Windows sin instalar SDKs locales, crea una carpeta corta fuera de Git (por ejemplo `genesis-dev` en tu carpeta de proyectos) con un `Dockerfile` base con `FROM eclipse-temurin:25-jdk`, Apache Maven `3.9.9`, Node `24 LTS` y `pnpm@12`, construye la imagen (`docker build -t genesis-dev-local .`) y levanta un contenedor persistente mapeando los puertos necesarios:

```powershell
docker run -it `
  --name genesis-dev `
  -p 4200:4200 -p 4201:4201 -p 4202:4202 -p 4203:4203 -p 4204:4204 -p 4205:4205 -p 4206:4206 `
  -p 18081:18081 -p 18082:18082 -p 18083:18083 -p 18084:18084 -p 18085:18085 -p 18086:18086 `
  -v "${PWD}:/workspace" `
  -v "$env:USERPROFILE\.npmrc:/root/.npmrc:ro" `
  -v "$env:USERPROFILE\.m2:/root/.m2" `
  genesis-dev-local
```

> **Nota para Opción B:** Cuando ejecutes Angular dentro de Docker, configura `"host": "0.0.0.0"` en `angular.json` (`serve-original` / `serve`) para abrir `localhost:4200..4206` desde tu navegador Windows; el builder `native-federation` no admite `--host` por CLI.

---

## 4. Paso 2: Configurar Credenciales Artifactory (Fuera de Git)

> **Regla de seguridad obligatoria ([16_Generación de Credenciales Artifactory](lineamientos_coe/Integraci%C3%B3n/16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)):** Tus tokens `_auth` y passwords de **`~/.npmrc`** y **`~/.m2/settings.xml`** viven **exclusivamente en tu directorio de usuario** (`chmod 600` en Linux/WSL2) y **NUNCA** se suben a Git ni se comparten en capturas.

### 4.1 Configurar `~/.npmrc` personal (y diferencia con el `.npmrc` del repositorio)

1. En **JFrog Artifactory** (`https://artifactory.genesiswebapps.net`), entra a **`genesis-npm-dev`** y **`gesosis-npm-dev`** $\rightarrow$ **Set me up** $\rightarrow$ ingresa tu contraseña $\rightarrow$ **Insert** $\rightarrow$ copia tu bloque de autenticación básica.
2. Guarda en `~/.npmrc` (WSL2/Linux) o `$env:USERPROFILE\.npmrc` (Windows):

```ini
@itp:registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/
@tdp:registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/
registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/gesosis-npm-dev/
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/:_auth=<TU_TOKEN_AUTH>
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/:always-auth=true
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/:email=<TU_CORREO>
//artifactory.genesiswebapps.net/artifactory/api/npm/gesosis-npm-dev/:_auth=<TU_TOKEN_AUTH>
//artifactory.genesiswebapps.net/artifactory/api/npm/gesosis-npm-dev/:always-auth=true
//artifactory.genesiswebapps.net/artifactory/api/npm/gesosis-npm-dev/:email=<TU_CORREO>
```

*(Si tu usuario no tiene `gesosis-npm-dev`, utiliza `genesis-npm-prod` como registro por defecto + `_auth` según tus permisos asignados en `CADEVOPS`).*

> **Distinción clave comprobada en los arquetipos Angular 22:** Los repositorios `ng-gesosis-*` ya incluyen un archivo **`.npmrc` en su raíz SIN tokens** con `@tdp:registry` y flags necesarios para `pnpm`/`esbuild` (`auto-install-peers=true`, `only-built-dependencies[]=esbuild`). **No borres ese `.npmrc` del repositorio** y **nunca pongas `_auth` dentro de él**.

### 4.2 Configurar `~/.m2/settings.xml` (Maven + Genesis 4.0.0)

1. En Artifactory, selecciona **`genesis-mvn-prod`** $\rightarrow$ **Set me up** $\rightarrow$ **Generate Settings** $\rightarrow$ **Download Snippet**.
2. Guárdalo en `~/.m2/settings.xml` (o `$env:USERPROFILE\.m2\settings.xml`) verificando que `<servers>` y `<repositories>` incluyan el ID **`genesis-mvn-prod`**.

### 4.3 Instalar `@itp/itp-cli` (en Node 22)

```bash
nvm use 22
npm install --global @itp/itp-cli
itp version
```

---

## 5. Paso 3: Clonar Repositorios (o Inicializar Arquetipos con `itp-cli`)

### Caso A: Los repositorios ya existen en Bitbucket (Flujo habitual del nuevo integrante)

```bash
# Backend
cd ~/projects/gesosis/backend
git clone https://bitbucket.org/integratelperu/ms-genesis-security.git
git clone https://bitbucket.org/integratelperu/ms-genesis-<tudominio>.git

# Frontend (Host Shell + tu MFE asignado)
cd ~/projects/gesosis/frontend
git clone https://bitbucket.org/integratelperu/ng-gesosis-shell.git
git clone https://bitbucket.org/integratelperu/ng-gesosis-mf-<tudominio>.git

# Base de Datos Liquibase
cd ~/projects/gesosis/db
git clone https://bitbucket.org/integratelperu/db-gesosis-<dominio>-postgresql.git
```

### Caso B: Crear un repositorio nuevo desde cero con `itp-cli`

1. **Microservicio (`nvm use 22`):** ejecutar `itp microservice` $\rightarrow$ `Cloud` $\rightarrow$ `Hexagonal` $\rightarrow$ organización `genesis` $\rightarrow$ nombre solo en minúsculas (`^[a-z][a-z]+$`, ej. `sitesinventory`).
   * **Ajuste obligatorio inmediato en `/cfg`:** En `cfg/devops.properties`, comentar `maven_docker` / `azure_aks` / `*.package.repository` y descomentar **`aws_ecr`** y **`aws_eks`** para `dev`, `cert` y `prod`.
2. **Frontend (`nvm use 22`):** ejecutar `itp webapp` $\rightarrow$ `Angular` $\rightarrow$ `Shell` (`ng-gesosis-shell`) o `MFE` (`ng-gesosis-mf-<dominio>`).
   * **Ajustes obligatorios inmediatos:** corregir `sonar.projectKey` en `sonar-project.properties` y `cfg/sonar.properties`, limpiar `cfg/devops.properties` (bucket, `sourcePaths`, `destinationPrefix` y placeholders de `cert`/`prod`), y añadir reglas `no-restricted-imports` en `eslint.config.mjs` si el equipo activa validación automática del corte hexagonal.
3. **Liquibase (`nvm use 22`):** ejecutar `itp database` siguiendo [A10_Requisitos y estructura del repositorio](lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md) (`db-gesosis-<dominio>-postgresql`).

---

## 6. Paso 4: Levantar PostgreSQL 16 Local y Ejecutar Migraciones Liquibase

### 6.1 Levantar contenedor PostgreSQL 16 con los 3 clusters lógicos y 6 esquemas

Crea `~/projects/gesosis/infra-local/init-multiple-dbs.sql`:

```sql
\set ON_ERROR_STOP on

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'role_pangeaco_ro') THEN
        CREATE ROLE role_pangeaco_ro NOLOGIN;
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'pangeaco_ro') THEN
        CREATE USER pangeaco_ro WITH PASSWORD 'Password123!' IN ROLE role_pangeaco_ro;
    END IF;
END
$$;

SELECT 'CREATE DATABASE gesosis_rds1_core ENCODING UTF8'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'gesosis_rds1_core')\gexec

SELECT 'CREATE DATABASE gesosis_rds2_soporte ENCODING UTF8'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'gesosis_rds2_soporte')\gexec

SELECT 'CREATE DATABASE gesosis_rds3_security ENCODING UTF8'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'gesosis_rds3_security')\gexec

\connect gesosis_rds1_core
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE SCHEMA IF NOT EXISTS fija AUTHORIZATION postgres;
CREATE SCHEMA IF NOT EXISTS despliegue AUTHORIZATION postgres;

\connect gesosis_rds2_soporte
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE SCHEMA IF NOT EXISTS sites_inventory AUTHORIZATION postgres;
CREATE SCHEMA IF NOT EXISTS hist_pangeaco AUTHORIZATION postgres;
CREATE SCHEMA IF NOT EXISTS ticketera AUTHORIZATION postgres;

GRANT CONNECT ON DATABASE gesosis_rds2_soporte TO role_pangeaco_ro;
GRANT USAGE ON SCHEMA hist_pangeaco TO role_pangeaco_ro;
GRANT SELECT ON ALL TABLES IN SCHEMA hist_pangeaco TO role_pangeaco_ro;
GRANT SELECT ON ALL SEQUENCES IN SCHEMA hist_pangeaco TO role_pangeaco_ro;
ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA hist_pangeaco
    GRANT SELECT ON TABLES TO role_pangeaco_ro;
ALTER DEFAULT PRIVILEGES FOR ROLE postgres IN SCHEMA hist_pangeaco
    GRANT SELECT ON SEQUENCES TO role_pangeaco_ro;
ALTER ROLE pangeaco_ro IN DATABASE gesosis_rds2_soporte
    SET search_path TO hist_pangeaco;

\connect gesosis_rds3_security
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE SCHEMA IF NOT EXISTS security AUTHORIZATION postgres;
```

Crea `~/projects/gesosis/infra-local/docker-compose.yml`:

```yaml
name: gesosis-local

services:
  gesosis-postgres:
    image: postgres:16-alpine
    container_name: gesosis-postgres
    restart: unless-stopped
    ports:
      - "127.0.0.1:5432:5432"
    environment:
      POSTGRES_USER: ${POSTGRES_USER:-postgres}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-Password123!}
      POSTGRES_DB: ${POSTGRES_DB:-postgres}
      TZ: America/Lima
    volumes:
      - gesosis_postgres_data:/var/lib/postgresql/data
      - ./init-multiple-dbs.sql:/docker-entrypoint-initdb.d/01-init-multiple-dbs.sql:ro
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER:-postgres} -d $${POSTGRES_DB:-postgres}"]
      interval: 5s
      timeout: 5s
      retries: 10

volumes:
  gesosis_postgres_data:
    name: gesosis_postgres_data
```

Levanta PostgreSQL y verifica los esquemas:

```bash
cd ~/projects/gesosis/infra-local
docker compose up -d gesosis-postgres
docker exec -it gesosis-postgres psql -U postgres -l
```

### 6.2 Aplicar migraciones Liquibase en local (`CoE Devops A09 / A10 / A12 / A13`)

Todo cambio de tablas, columnas, índices o catálogos vive en tu repositorio **`db-gesosis-<dominio>-postgresql`** bajo `src/scripts/<version>/` (ej. `1.0/01_crear_tablas_base.sql`) respetando:
* Primera línea obligatoria: **`--liquibase formatted sql`**.
* Cada bloque con **`--changeset autor:id-unico tag:1.0`** y **`--rollback ...`**.
* **Prohibido** incluir `CREATE USER`, `GRANT`, `DROP TABLE`, `TRUNCATE TABLE`, `ALTER TABLE DROP COLUMN`, `NOT NULL` sin `DEFAULT`, `DELETE/UPDATE` sin `WHERE` o `COMMIT;` explícito dentro del script (son bloqueados por el *Query Safety Validator* en [A12](lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)).
* **No modificar `$VERSION`** dentro de `cfg/db.changelog-root.xml`.

Para ejecutar las migraciones localmente contra `gesosis-postgres` usando la imagen oficial de Liquibase y resolviendo dinámicamente `$VERSION` desde `cfg/db.changelog-root.xml` + `cfg/devops.properties` (sin alterar el archivo versionado), utiliza el runner incluido en `infra-local/`:

```bash
cd ~/projects/gesosis/infra-local

# Aplicar o validar migraciones (security | pangea | all)
./run-liquibase.sh update all
./run-liquibase.sh status all
```

*(Nota: en Jenkins, el pipeline lee `cfg/db.changelog-root.xml` sustituyendo `$VERSION` por `version` de `cfg/devops.properties` y resolviendo credenciales `secret:LIQUIBASE-*`).*

---

## 7. Paso 5: Configurar y Levantar un Microservicio Backend (`18081–18086`)

### 7.1 `pom.xml` del microservicio

1. Dejar **H2** únicamente en `<scope>test</scope>` y agregar **`org.postgresql:postgresql`** en `<scope>runtime</scope>` (sin `<version>`, gestionada por el BOM 4.0.0).
2. Agregar `org.postgresql:postgresql:jar::` dentro de `<ignoredUnusedDeclaredDependencies>` en `maven-dependency-plugin`.

### 7.2 `application.yml` (compartido en Git) y perfil `local`

En `src/main/resources/application.yml` mantener parametrización limpia **sin `driver-class-name` fijo, sin credenciales reales y con `ddl-auto: none`**:

```yaml
server:
  port: ${SERVER_PORT:18086} # Ajustar al puerto fijo del dominio (18081..18086)

spring:
  application:
    name: <dominio> # ej. security, fija, masdespliegue, sitesinventory, pangea, ticketera
  main:
    allow-bean-definition-overriding: true
  config:
    import: optional:configserver:${CONFIG_SERVER_URL:http://localhost:18888/}
  datasource:
    url: ${DB_URL:jdbc:h2:mem:app;MODE=PostgreSQL;DB_CLOSE_DELAY=-1;DB_CLOSE_ON_EXIT=FALSE}
    username: ${DB_USER:sa}
    password: ${DB_PASSWORD:}
    hikari:
      maximum-pool-size: 10
      minimum-idle: 2
      connection-timeout: 30000
      idle-timeout: 600000
      max-lifetime: 1800000
  jpa:
    hibernate:
      ddl-auto: none
    open-in-view: false
    show-sql: false
  sql:
    init:
      mode: ${SQL_INIT_MODE:never}
  h2:
    console:
      enabled: false
```

### 7.3 Validar Quality Gates, arrancar y probar con headers UNICA

```bash
cd ~/projects/gesosis/backend/ms-genesis-<dominio>

# Permisos de wrapper si es primera vez en Linux/WSL2
chmod +x mvnw && sed -i 's/\r$//' mvnw

# 1. Quality Gates completos (ArchUnit, Checkstyle, SpotBugs, JaCoCo >= 90%, dependency:analyze-only)
./mvnw clean verify
./mvnw pmd:check

# 2. Asegurar Cognito / S3 / EventBridge / SQS locales activos en aws-emulator (:9297)
~/projects/gesosis/infra-local/start-aws-emulator.sh
~/projects/gesosis/infra-local/bootstrap-gesosis-aws.sh

# 3. Arrancar conectado al PostgreSQL 16 local (perfil local activo por defecto; ejemplo: security en 18086)
export SERVER_PORT=18086
export DB_URL="jdbc:postgresql://127.0.0.1:5432/gesosis_rds3_security?currentSchema=security"
export DB_USER="postgres"
export DB_PASSWORD="Password123!"

./mvnw spring-boot:run \
  -Dspring-boot.run.arguments="--spring.config.import=optional:configserver:"
```

Prueba el endpoint verificando **UUIDs v4 distintos** para `UNICA-ServiceId` y `UNICA-PID`, y confirma el **eco de ambos headers en el Response** (`-i`):

```bash
curl -i \
  -H "UNICA-ServiceId: 550e8400-e29b-41d4-a716-446655440000" \
  -H "UNICA-PID: 550e8400-e29b-41d4-a716-446655440001" \
  -H "UNICA-Application: gesosis-web" \
  -H "UNICA-User: dev-local" \
  http://localhost:18086/<ruta_endpoint>
```

---

## 8. Paso 6: Levantar la App Shell (`4200`) y los MicroFrontends (`4201–4206`)

### 8.1 Configurar y levantar tu MFE Remote (ejemplo `ng-gesosis-mf-sitesinventory` en `4203`)

```bash
cd ~/projects/gesosis/frontend/ng-gesosis-mf-sitesinventory

# Activa Node 24 automáticamente usando .nvmrc (o nvm use 24)
nvm use

# Instalar dependencias estrictamente con pnpm (nunca npm install)
npm_config_network_concurrency=4 npm_config_fetch_retries=5 pnpm install

# Validar calidad antes de levantar
pnpm run validate

# Levantar en el puerto oficial del dominio (4201..4206)
pnpm exec ng serve --port 4203
```

Verifica en tu navegador `http://localhost:4203/remoteEntry.json`.

### 8.2 Configurar y levantar la App Shell (`ng-gesosis-shell` en `4200`)

1. Verifica `public/config/federation.manifest.json` con los **6 puertos oficiales fijos**:

```json
{
  "mf-fija": "http://localhost:4201/remoteEntry.json",
  "mf-despliegue": "http://localhost:4202/remoteEntry.json",
  "mf-sites": "http://localhost:4203/remoteEntry.json",
  "mf-pangea": "http://localhost:4204/remoteEntry.json",
  "mf-ticketera": "http://localhost:4205/remoteEntry.json",
  "mf-security": "http://localhost:4206/remoteEntry.json"
}
```

2. Instala dependencias y levanta la Shell en `:4200`:

```bash
cd ~/projects/gesosis/frontend/ng-gesosis-shell
nvm use
npm_config_network_concurrency=4 npm_config_fetch_retries=5 pnpm install
pnpm exec ng serve --port 4200
```

3. Abre `http://localhost:4200`. Si alguno de los otros 5 MFEs está apagado en tu máquina, la Shell mantendrá operativos los módulos activos gracias a su componente de *Fallback* perezoso.

---

## 9. Uso Diario (Rutina Rápida tras Reiniciar tu PC)

1. **Terminal 1 — Base de Datos, Mock OpenAPI y Emulador AWS (`:5432`, `:8090`, `:9297`):**
   ```bash
   cd ~/projects/gesosis/infra-local && docker compose up -d && ./start-aws-emulator.sh
   ```
2. **Terminal 2 — Microservicio `security` (`:18086`) y tu dominio (`:18081..18085`):**
   ```bash
   cd ~/projects/gesosis/backend/ms-genesis-<dominio>
   ./mvnw spring-boot:run -Dspring-boot.run.arguments="--spring.config.import=optional:configserver:"
   ```
3. **Terminal 3 — Tu MFE Remote (`4201..4206`):**
   ```bash
   cd ~/projects/gesosis/frontend/ng-gesosis-mf-<dominio> && nvm use && pnpm exec ng serve --port <PUERTO_MFE>
   ```
4. **Terminal 4 — App Shell (`4200`):**
   ```bash
   cd ~/projects/gesosis/frontend/ng-gesosis-shell && nvm use && pnpm exec ng serve --port 4200
   ```

---

## 10. Troubleshooting Rápido

| Síntoma / Error | Causa | Solución |
|---|---|---|
| `Unused declared dependencies found: org.postgresql:postgresql` | `maven-dependency-plugin:analyze-only` falla con drivers JDBC SPI. | Agregar `<ignoredUnusedDeclaredDependency>org.postgresql:postgresql:jar::</ignoredUnusedDeclaredDependency>` en `pom.xml`. |
| `401 Unauthorized` en `pnpm install` | Falta token de `genesis-npm-dev` o `gesosis-npm-dev` en `~/.npmrc`. | Configurar `~/.npmrc` personal (Sección 4.1) sin tocar el `.npmrc` sin secretos del repo. |
| `HTTP 503` durante `pnpm install` | Demasiadas conexiones paralelas a Artifactory. | Ejecutar `npm_config_network_concurrency=4 npm_config_fetch_retries=5 pnpm install`. |
| `Unknown argument: host` o `ERR_EMPTY_RESPONSE` (en Docker) | `native-federation` no acepta `--host` por CLI y escucha en `127.0.0.1`. | Configurar `"host": "0.0.0.0"` en `angular.json` (`serve-original` / `serve`) y correr `pnpm exec ng serve --port <puerto>`. |
| `WARN ConfigServerConfigDataLoader: Connection refused (localhost:18888)` | No hay Config Server local encendido y `spring.config.import` es `optional:`. | Es esperado e inofensivo en local; confirmar que aparezca `Started <Dominio>Application`. |
| Falla de push en Git (`.githooks/pre-push`) | Tests fallidos, Checkstyle, SpotBugs > 0 o JaCoCo < 90%. | Correr `./mvnw clean verify` localmente hasta ver `BUILD SUCCESS` y cobertura $\ge 90\%$. |
