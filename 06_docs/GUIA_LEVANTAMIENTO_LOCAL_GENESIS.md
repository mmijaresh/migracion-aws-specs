# Guía Práctica de Levantamiento Local: Framework Genesis 4.0.0 + MicroFrontends Angular

> **Propósito:** Guía paso a paso, didáctica y probada para que cualquier desarrollador del equipo pueda levantar en su PC local (usando **Docker Desktop**) los 3 componentes base del ecosistema **Genesis**:
> 1. **Microservicio Backend Hexagonal** (`Genesis 4.0.0` · Java 25 · Spring Boot 4.1.1 · WebFlux)
> 2. **App Shell Frontend** (`Angular 22` · Native Federation · Orquestador Host)
> 3. **Microfrontend Remoto (MFE)** (`Angular 22` · Native Federation · Arquitectura Hexagonal + Design System TDP)

---

## 1. Arquitectura Local (Vista Rápida)

Todo el stack (Java 25, Maven 3.9.9, Node 24 LTS, pnpm 12 y Git) corre **aislado dentro de un contenedor Docker persistente**, mientras que tu código fuente y tus credenciales permanecen en tu equipo Windows:

```mermaid
flowchart LR
    subgraph WIN ["Tu Equipo Windows"]
        IDE["Editor / IDE<br/>(Carpeta genesis-dev)"]
        CREDS["Credenciales Externas<br/>(.npmrc y .m2/settings.xml)"]
        BROWSER["Navegador / curl / DBeaver<br/>localhost:4200 | 4201 | 18080 | 5432"]
    end

    subgraph DKR ["Red Docker: genesis-net"]
        subgraph DEV ["Contenedor: genesis-dev"]
            MS["MS Hexagonal<br/>Java 25 / Spring Boot<br/>Puerto interno: 8080"]
            CFG["Config Server<br/>cfg-gesosis-dev (main)<br/>Puerto interno: 8888"]
            SHELL["App Shell Angular<br/>Proxy /security + UNICA<br/>Puerto interno: 4200"]
            MFE["MFE Remote Angular<br/>mfe-security<br/>Puerto interno: 4201"]
        end
        PG[("Contenedor: postgres-local<br/>PostgreSQL 16<br/>Puerto interno: 5432")]
        LIQ["Contenedor efímero<br/>liquibase/liquibase:4.31"]
    end

    IDE -. "Volumen /workspace" .-> DEV
    CREDS -. "Montaje seguro" .-> DEV
    BROWSER -- "18080 -> 8080" --> MS
    BROWSER -- "4200 -> 4200" --> SHELL
    BROWSER -- "4201 -> 4201" --> MFE
    BROWSER -. "5432 -> 5432 (DBeaver)" .-> PG
    SHELL -- "Carga federada + proxy" --> MFE
    SHELL -- "Proxy /security (4 headers UNICA)" --> MS
    MS -. "Config (:8888)" .-> CFG
    MS -- "JDBC (genesis-net)" --> PG
    LIQ -. "update (.sql)" .-> PG
```

### Mapa de Puertos Locales

| Componente | Carpeta / Contenedor | Puerto en tu Windows | URL / Conexión de prueba |
|---|---|---:|---|
| **MS Hexagonal** | `/workspace/ms-genesis-<dominio>` *(ej. `ms-genesis-security`)* | `18080` *(mapeado al `8080` interno)* | `http://localhost:18080/<dominio>/v1/products` |
| **App Shell (Host único)** | `/workspace/ng-genesis-gesosis-shell` | `4200` | `http://localhost:4200/mfe-security` |
| **MFE Remote** | `/workspace/ng-genesis-mf-<dominio>` *(ej. `ng-genesis-mf-security`)* | `4201` | `http://localhost:4201/remoteEntry.json` |
| **Config Server** | `/workspace/ms-genesis-config-server` + `cfg-gesosis-dev` | `8888` *(interno en `genesis-dev`)* | `http://localhost:8888/security/local` *(desde contenedor)* |
| **PostgreSQL 16 Local** | Contenedor `postgres-local` | `5432` | `localhost:5432` (Windows/DBeaver) · `postgres-local:5432` (desde Docker) |
| **Liquibase (Migraciones)** | `/workspace/db-gesosis-<dominio>-postgresql` | *(Efímero)* | Contenedor `liquibase/liquibase:4.31` en `genesis-net` |

---

## 2. Paso 0: Prerrequisitos y Accesos Corporativos

Antes de empezar, asegúrate de contar con:

1. **Docker Desktop** instalado y en ejecución en tu equipo Windows.
2. **Accesos corporativos aprobados** (solicitados por tu Líder Técnico en el proyecto Jira **`CADEVOPS`**, ver [Formatos: Solicitud de accesos](../02_contexto/lineamientos_coe/CoE%20Devops/06_Formatos%20Solicitud%20de%20accesos.md)):
   - **JFrog Artifactory** (lectura en `genesis-npm-prod`, `genesis-npm-dev` y `genesis-mvn-prod`).
   - **Bitbucket** (acceso a los arquetipos y repositorios de tu mesa).
   - **Jenkins** y **SonarQube** (para pipelines y calidad al subir cambios).

---

## 3. Paso 1: Construir la Imagen Docker de Desarrollo

> [!IMPORTANT]
> Crea una carpeta nueva **fuera** de tus repositorios de documentación (por ejemplo `genesis-dev` en tu carpeta de proyectos). Ahí guardarás el `Dockerfile` y luego aparecerán los 3 proyectos descargados.

### 3.1. Crear el archivo `Dockerfile`

Dentro de tu carpeta `genesis-dev`, crea un archivo llamado `Dockerfile` (sin extensión) con el siguiente contenido:

```dockerfile
FROM eclipse-temurin:25-jdk

ENV TZ=America/Lima \
    MAVEN_VERSION=3.9.9 \
    MAVEN_HOME=/opt/maven \
    PATH="/opt/maven/bin:${PATH}"

# 1. Utilidades base, Git y zona horaria
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    unzip \
    ca-certificates \
    gnupg \
    tzdata \
    && ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone \
    && rm -rf /var/lib/apt/lists/*

# 2. Apache Maven 3.9.9 (baseline oficial Genesis)
RUN curl -fsSL https://archive.apache.org/dist/maven/maven-3/${MAVEN_VERSION}/binaries/apache-maven-${MAVEN_VERSION}-bin.tar.gz -o /tmp/maven.tar.gz \
    && mkdir -p ${MAVEN_HOME} \
    && tar -xzf /tmp/maven.tar.gz -C ${MAVEN_HOME} --strip-components=1 \
    && rm -f /tmp/maven.tar.gz

# 3. Node.js 24 LTS + pnpm 12 (alineado al packageManager 12.14.0 de los arquetipos MFE Angular)
RUN curl -fsSL https://deb.nodesource.com/setup_24.x | bash - \
    && apt-get install -y --no-install-recommends nodejs \
    && npm install -g pnpm@12 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# Puertos internos: 8080 (MS), 4200 (Shell), 4201 (Remote MFE)
EXPOSE 8080 4200 4201

CMD ["/bin/bash"]
```

### 3.2. Construir la imagen y verificar versiones

Abre **PowerShell** ubicado dentro de tu carpeta `genesis-dev` y ejecuta:

```powershell
# 1. Construir la imagen (IMPORTANTE: incluye el punto "." al final)
docker build -t genesis-dev-local .

# 2. Verificar que todas las herramientas quedaron instaladas
docker run --rm genesis-dev-local bash -c "java -version && mvn -v && node -v && npm -v && pnpm -v && git --version"
```

Debes ver **Java 25**, **Maven 3.9.9**, **Node v24.x**, **pnpm 12.x** y **Git**.

> **Nota:** Si ya habías construido tu contenedor anteriormente con `pnpm@10`, puedes actualizarlo dentro de `genesis-dev` sin reconstruir la imagen ejecutando `npm install -g pnpm@12`.

---

## 4. Paso 2: Configurar Credenciales de JFrog Artifactory (Fuera de Git)

> [!CAUTION]
> **Regla de seguridad obligatoria:** `.npmrc` y `settings.xml` **NUNCA** deben guardarse dentro de un repositorio Git ni compartirse en capturas o tickets. Viven únicamente en tu carpeta de perfil de usuario (`$env:USERPROFILE`) y se montan al contenedor.

### 4.1. Crear los archivos vacíos en tu carpeta de usuario (PowerShell)

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.m2" | Out-Null
if (!(Test-Path "$env:USERPROFILE\.npmrc")) { New-Item -ItemType File -Path "$env:USERPROFILE\.npmrc" | Out-Null }
if (!(Test-Path "$env:USERPROFILE\.m2\settings.xml")) { New-Item -ItemType File -Path "$env:USERPROFILE\.m2\settings.xml" | Out-Null }
```

### 4.2. Configurar `.npmrc` (para `itp-cli`, Angular y librerías `@tdp/*`)

1. Ingresa a **JFrog Artifactory** (`https://artifactory.genesiswebapps.net`).
2. Selecciona el repositorio **`genesis-npm-prod`** y haz clic en **Set me up** (esquina superior derecha).
3. Ingresa tu contraseña $\rightarrow$ **Insert** $\rightarrow$ en **Using basic authentication**, copia tu token `_auth`.
4. Abre tu `.npmrc` desde PowerShell:
   ```powershell
   notepad "$env:USERPROFILE\.npmrc"
   ```
5. Pega el siguiente bloque reemplazando `<TU_TOKEN_AUTH>` (sin comillas) y `<TU_CORREO>`:

```ini
registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-prod/
@itp:registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-prod/
@tdp:registry=https://artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-prod/
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-prod/:_auth=<TU_TOKEN_AUTH>
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-prod/:always-auth=true
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-prod/:email=<TU_CORREO>
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/:_auth=<TU_TOKEN_AUTH>
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/:always-auth=true
//artifactory.genesiswebapps.net/artifactory/api/npm/genesis-npm-dev/:email=<TU_CORREO>
```

> **¿Por qué van ambos (`genesis-npm-prod` y `genesis-npm-dev`)?** Porque `@itp/itp-cli` y dependencias generales salen de `genesis-npm-prod`, mientras que paquetes corporativos `@tdp/*` de los arquetipos Angular consultan `genesis-npm-dev`. Incluir ambos evita el error `401 Unauthorized`.

### 4.3. Configurar `settings.xml` (para Maven y Genesis 4.0.0)

1. En **JFrog Artifactory**, selecciona tu repositorio Maven (**`genesis-mvn-prod`** si aparece; si no, el repositorio disponible) $\rightarrow$ **Set me up** $\rightarrow$ ingresa tu contraseña $\rightarrow$ **Insert** $\rightarrow$ **Generate Settings** $\rightarrow$ **Download Snippet**.
2. Abre `$env:USERPROFILE\.m2\settings.xml` y pega el XML descargado:
   ```powershell
   notepad "$env:USERPROFILE\.m2\settings.xml"
   ```
3. **Verificación clave para Genesis 4.0.0:** revisa que dentro de `<servers>` y `<profiles>` exista el repositorio **`genesis-mvn-prod`** (a veces Artifactory genera por defecto otro repo como `wic-mvn-prod`). Si no figura `genesis-mvn-prod`, agrégalo sin borrar el existente, usando tu mismo `<username>` y `<password>` encriptado:

```xml
<!-- Dentro de <servers> -->
<server>
  <id>genesis-mvn-prod</id>
  <username>TU_USUARIO_ARTIFACTORY</username>
  <password>TU_PASSWORD_ENCRIPTADO_DEL_SNIPPET</password>
</server>

<!-- Dentro de <profiles> -> <profile> -> <repositories> -->
<repository>
  <snapshots>
    <enabled>false</enabled>
  </snapshots>
  <id>genesis-mvn-prod</id>
  <name>genesis-mvn-prod</name>
  <url>https://artifactory.genesiswebapps.net/artifactory/genesis-mvn-prod</url>
</repository>
```

### 4.4. Confirmar que ambos archivos tienen contenido (sin exponer claves)

```powershell
Get-Item "$env:USERPROFILE\.npmrc", "$env:USERPROFILE\.m2\settings.xml" | Select-Object FullName, Length
```

Ambos deben mostrar `Length` mayor que `0`.

---

## 5. Paso 3: Crear el Contenedor Persistente e Instalar `ITP CLI`

### 5.1. Crear y entrar al contenedor (PowerShell, dentro de tu carpeta `genesis-dev`)

No uses `--rm` para que el contenedor guarde tus herramientas instaladas:

```powershell
docker run -it `
  --name genesis-dev `
  -p 18080:8080 -p 4200:4200 -p 4201:4201 `
  -v "${PWD}:/workspace" `
  -v "$env:USERPROFILE\.npmrc:/root/.npmrc:ro" `
  -v "$env:USERPROFILE\.m2:/root/.m2" `
  genesis-dev-local
```

> **Tip:** Si alguno de los puertos (`18080`, `4200`, `4201`) estuviera ocupado en tu PC, borra el contenedor fallido con `docker rm genesis-dev` y cambia solo el puerto izquierdo (por ejemplo `-p 18085:8080`).

### 5.2. Configurar Git dentro del contenedor e instalar `ITP CLI`

Ya **dentro del contenedor** (`root@...:/workspace#`), ejecuta:

```bash
# 1. Identidad Git aislada del contenedor (no modifica tu Git de Windows)
git config --global user.name "Tu Nombre Apellido"
git config --global user.email "tu.correo@dominio.com"
git config --global credential.helper store

# 2. Instalar el CLI oficial de Genesis y verificar
npm install --global @itp/itp-cli
itp
```

Debes ver el banner **`ITP - CLI`** y la lista de comandos disponibles.

---

## 6. Paso 4: Obtener los 3 Componentes en `/workspace`

Según tu escenario, elige **Opción A** (si el equipo ya creó los repositorios en Bitbucket) u **Opción B** (si los vas a generar desde cero con los arquetipos oficiales).

### Opción A: Clonar repositorios existentes del equipo (dentro del contenedor)

```bash
cd /workspace
git clone <URL_REPO_MICROSERVICIO_HEXAGONAL>
git clone <URL_REPO_APP_SHELL>
git clone <URL_REPO_MFE_REMOTE>
```

### Opción B: Generar los 3 proyectos desde cero con `itp` (dentro del contenedor)

> [!IMPORTANT]
> **Regla de arquitectura por dominio (Escala v1.2):** **NO** crees repositorios monolíticos genéricos llamados `ms-genesis-gesosis` ni `ng-genesis-mf-gesosis`. Cada microservicio y MFE debe crearse con el nombre de su **dominio real** (`security`, `sites`, `pangea`, `ticketera`, `fija`, `despliegue`). Únicamente la **App Shell** lleva el nombre de la plataforma (`ng-genesis-gesosis-shell`) porque es el Host único. En los comandos de esta guía usamos **`security`** por ser el primer dominio en salir a producción (si trabajas otro dominio, sustituye `security` por tu dominio).

1. **Microservicio Hexagonal (Genesis 4.0.0):**
   ```bash
   cd /workspace
   itp microservice
   ```
   Selecciona: Plataforma **`Cloud`** $\rightarrow$ Arquitectura **`Hexagonal`** $\rightarrow$ Organización (ej. `Genesis`) $\rightarrow$ Nombre del dominio (solo letras minúsculas, mínimo 2, sin números ni guiones; ej. **`security`**).  
   Genera la carpeta **`ms-genesis-security`**.

2. **App Shell Angular (Orquestador Host único de GESOSIS):**
   ```bash
   cd /workspace
   itp webapp
   ```
   Ingresa: Nombre **`ng-genesis-gesosis-shell`** $\rightarrow$ Framework **`Angular`** $\rightarrow$ Tipo **`Shell (Orquestador Host)`**.

3. **MFE Remote Angular (Microfrontend Remoto por dominio):**
   ```bash
   cd /workspace
   itp webapp
   ```
   Ingresa: Nombre **`ng-genesis-mf-security`** $\rightarrow$ Framework **`Angular`** $\rightarrow$ Tipo **`MFE (Microfrontend Remoto)`**.

---

## 7. Paso 5: Compilar, Validar y Levantar el Microservicio Hexagonal

En la **Pestaña 1** (dentro del contenedor):

### 7.1. Compilar y ejecutar Quality Gates locales

```bash
cd /workspace/ms-genesis-security
mvn clean verify -U
```

Este comando descarga dependencias de `genesis-mvn-prod`, compila en Java 25, corre pruebas JUnit 6, valida el corte hexagonal con **ArchUnit**, verifica cobertura **JaCoCo $\ge 90\%$** y ejecuta **SpotBugs**. Espera hasta ver **`BUILD SUCCESS`**.

### 7.2. Arrancar el microservicio

```bash
mvn spring-boot:run -Dspring-boot.run.arguments="--spring.config.import=optional:configserver:"
```

> **Importante:** El argumento `--spring.config.import=optional:configserver:` es obligatorio en local cuando no tienes un Config Server levantado.

### 7.3. Probar el endpoint desde Windows (otra ventana de PowerShell)

El parent Genesis exige los **4 headers Unica** en cada petición:

```powershell
curl.exe -H "unica-serviceid: 550e8400-e29b-41d4-a716-446655440000" -H "unica-application:genesis" -H "unica-pid:550e8400-e29b-41d4-a716-446655440000" -H "unica-user:genesis" http://localhost:18080/security/v1/products
```

Debe responder un arreglo JSON con los productos de ejemplo (`Laptop`, `Mouse`, `Teclado`).

---

## 8. Paso 6: Instalar y Levantar el MFE Remote (`4201`) y la App Shell (`4200`)

> [!NOTE]
> Para dejar el microservicio corriendo en la Pestaña 1, abre nuevas pestañas en **Windows Terminal (`+`)** y entra al mismo contenedor con `docker exec -it genesis-dev bash`.

### 8.1. Levantar el MFE Remote (`ng-genesis-mf-security`) — Pestaña 2

1. Entra al contenedor desde PowerShell:
   ```powershell
   docker exec -it genesis-dev bash
   ```
2. Dentro del contenedor, configura `"host": "0.0.0.0"` en `angular.json` (necesario para acceder desde tu navegador de Windows hacia Docker), instala dependencias con `pnpm` limitando concurrencia (para no saturar Artifactory) y levanta en el puerto `4201`:
   ```bash
   cd /workspace/ng-genesis-mf-security

   # Habilitar escucha externa desde Docker
   node -e 'const fs=require("fs"); const j=JSON.parse(fs.readFileSync("angular.json","utf8")); for (const p of Object.values(j.projects)) { const t = p.architect["serve-original"] || p.architect["serve"]; t.options = { ...(t.options || {}), host: "0.0.0.0" }; } fs.writeFileSync("angular.json", JSON.stringify(j, null, 2) + "\n"); console.log("OK: host 0.0.0.0 configurado");'

   # Instalar dependencias (solo pnpm; no usar npm install)
   npm_config_network_concurrency=4 npm_config_fetch_retries=5 npm_config_fetch_retry_mintimeout=5000 pnpm install

   # Levantar en puerto 4201 (si pregunta telemetría de Angular, responde N)
   pnpm exec ng serve --port 4201
   ```
3. **Verificación:** abre `http://localhost:4201/remoteEntry.json` en tu navegador. Debe mostrar el JSON del manifiesto (`"name": "mfe-angular"`).

### 8.2. Levantar la App Shell (`ng-genesis-gesosis-shell`) — Pestaña 3

1. Abre una 3ra pestaña en PowerShell y entra al contenedor:
   ```powershell
   docker exec -it genesis-dev bash
   ```
2. Configura `"host": "0.0.0.0"`, apunta el manifiesto de federación al puerto **`4201`** (por defecto el arquetipo apunta a `4203`), instala dependencias y levanta en el puerto `4200`:
   ```bash
   cd /workspace/ng-genesis-gesosis-shell

   # Habilitar escucha externa desde Docker
   node -e 'const fs=require("fs"); const j=JSON.parse(fs.readFileSync("angular.json","utf8")); for (const p of Object.values(j.projects)) { const t = p.architect["serve-original"] || p.architect["serve"]; t.options = { ...(t.options || {}), host: "0.0.0.0" }; } fs.writeFileSync("angular.json", JSON.stringify(j, null, 2) + "\n"); console.log("OK: host 0.0.0.0 configurado");'

   # Instalar dependencias (reutiliza el caché de pnpm, será mucho más rápido)
   npm_config_network_concurrency=4 npm_config_fetch_retries=5 npm_config_fetch_retry_mintimeout=5000 pnpm install
   ```
3. Abre `public/config/federation.manifest.json` en tu editor y verifica que `mfe-angular` apunte al puerto **`4201`**:
   ```json
   {
     "mfe-angular": "http://localhost:4201/remoteEntry.json"
   }
   ```
4. Levanta la Shell:
   ```bash
   pnpm exec ng serve --port 4200
   ```
5. **Verificación E2E:** abre `http://localhost:4200` en tu navegador y haz clic en **`IR A MFE-ANGULAR`**. Debe cargar la ruta `/mfe-angular` con el estado **`MFE Activo`**.

---

## 9. Paso 7: Conectar el Microservicio a PostgreSQL 16 Local (y Dejarlo Listo para DEV)

Por defecto el arquetipo arranca con **H2 en memoria**. Para trabajar en local con una base de datos real **PostgreSQL 16** (mismo motor que **Amazon Aurora PostgreSQL 16.13** confirmado por Escala en AWS) y cumplir los lineamientos del CoE sin modificar la lógica al pasar a DEV, sigue estos 5 pasos:

### 9.1. Crear la red Docker y levantar `postgres-local` (Windows PowerShell)

```powershell
# 1. Crear red Docker compartida y conectar el contenedor genesis-dev
docker network create genesis-net
docker network connect genesis-net genesis-dev

# 2. Levantar PostgreSQL 16 en la misma red (ejemplo usando el dominio security)
docker run -d `
  --name postgres-local `
  --network genesis-net `
  -e POSTGRES_DB=security_db `
  -e POSTGRES_USER=security_user `
  -e POSTGRES_PASSWORD=localdevpass `
  -p 5432:5432 `
  postgres:16-alpine
```

> **Tip:** Como el puerto `5432` está expuesto en Windows, puedes conectarte desde **DBeaver** o **DataGrip** usando `Host: localhost`, `Puerto: 5432`, `DB: security_db`, `Usuario: security_user`, `Password: localdevpass`. Si trabajas varios dominios en el mismo contenedor `postgres-local`, crea una base de datos independiente por dominio (`fija_db`, `sites_db`, etc.).

### 9.2. Configurar `pom.xml` del microservicio (`ms-genesis-<dominio>/pom.xml`)

Haz **3 ajustes puntuales** en `pom.xml`:

1. Cambia el scope de **H2** a `test` (para que tus pruebas unitarias y `@DataJpaTest` sigan corriendo rápidas y aisladas en memoria) y agrega el driver de **PostgreSQL** en `runtime` (sin `<version>`, ya la gestiona el BOM de Genesis 4.0.0):
   ```xml
   <dependency>
       <groupId>com.h2database</groupId>
       <artifactId>h2</artifactId>
       <scope>test</scope>
   </dependency>
   <dependency>
       <groupId>org.postgresql</groupId>
       <artifactId>postgresql</artifactId>
       <scope>runtime</scope>
   </dependency>
   ```
2. En el plugin **`maven-dependency-plugin`** (`analyze-only`), agrega `org.postgresql:postgresql` dentro de `<ignoredUnusedDeclaredDependencies>` (porque el driver JDBC se carga dinámicamente por SPI en tiempo de ejecución y sin esto el plugin falla el build):
   ```xml
   <ignoredUnusedDeclaredDependencies>
       <ignoredUnusedDeclaredDependency>org.postgresql:postgresql:jar::</ignoredUnusedDeclaredDependency>
   </ignoredUnusedDeclaredDependencies>
   ```
3. Valida dentro del contenedor (`genesis-dev`) que los Quality Gates siguen en verde:
   ```bash
   cd /workspace/ms-genesis-security
   mvn clean verify
   ```
   Debes ver **`BUILD SUCCESS`** (tests con H2, SpotBugs, ArchUnit, JaCoCo $\ge 90\%$ y `dependency:analyze-only` en verde).

### 9.3. Parametrizar `src/main/resources/application.yml`

Actualiza el bloque `spring` en `ms-genesis-<dominio>/src/main/resources/application.yml` aplicando estas reglas del CoE:
- **Sin `driver-class-name: org.h2.Driver` fijo:** Spring Boot detecta automáticamente H2 en tests y PostgreSQL en runtime según la URL JDBC.
- **Sin credenciales hardcodeadas:** usa variables de entorno (`DB_URL`, `DB_USER`, `DB_PASSWORD`).
- **`ddl-auto: none` obligatorio:** Hibernate nunca modifica tablas en DEV/CERT/PROD.
- **Pool HikariCP configurado** según lineamientos CoE (`maximum-pool-size`, timeouts y `max-lifetime`).
- **`sql.init.mode` parametrizado con defecto `never`:** así nunca ejecuta `schema.sql`/`data.sql` accidentalmente en DEV.
- **`h2.console.enabled: false`:** Genesis 4.0.0 usa WebFlux (sin servlets).

```yaml
spring:
  application:
    name: security
  main:
    allow-bean-definition-overriding: true
  config:
    import: optional:configserver:${CONFIG_SERVER_URL:http://localhost:8888/}
  datasource:
    url: ${DB_URL:jdbc:h2:mem:security;MODE=PostgreSQL;DB_CLOSE_DELAY=-1;DB_CLOSE_ON_EXIT=FALSE}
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
    show-sql: false
    properties:
      hibernate:
        format_sql: true
    defer-datasource-initialization: true
  sql:
    init:
      mode: ${SQL_INIT_MODE:never}
  h2:
    console:
      enabled: false
```

### 9.4. Arrancar contra `postgres-local` y verificar persistencia

Dentro del contenedor **`genesis-dev`** (Pestaña 1):

```bash
cd /workspace/ms-genesis-security

export DB_URL="jdbc:postgresql://postgres-local:5432/security_db"
export DB_USER="security_user"
export DB_PASSWORD="localdevpass"

# SOLO la primera vez usa "always" para crear la tabla inicial (schema.sql/data.sql).
# En los siguientes reinicios cambia a: export SQL_INIT_MODE="never"
export SQL_INIT_MODE="always"

mvn spring-boot:run \
  -Dspring-boot.run.profiles=local \
  -Dspring-boot.run.arguments="--spring.config.import=optional:configserver:"
```

> [!NOTE]
> Al arrancar en local verás mensajes `WARN ConfigServerConfigDataLoader ... Connection refused (localhost:8888)` y un `WARNING` de `java.lang.System::loadLibrary` (Netty en Java 25). Ambos son **esperados e inofensivos** en entorno local mientras veas `Started SecurityApplication` y `Application security is running!`.

Desde **Windows PowerShell**, confirma que la API responde y que la tabla existe en PostgreSQL:

```powershell
# 1. Consultar el endpoint con los 4 headers Unica
curl.exe -s `
  -H "UNICA-ServiceId: 550e8400-e29b-41d4-a716-446655440000" `
  -H "UNICA-Application: gesosis-web" `
  -H "UNICA-PID: 550e8400-e29b-41d4-a716-446655440001" `
  -H "UNICA-User: dev-local" `
  http://localhost:18080/security/v1/products

# 2. Verificar la tabla creada dentro de postgres-local
docker exec -it postgres-local psql -U security_user -d security_db -c "\dt"
```

Debes ver el JSON con los productos (`Laptop`, `Mouse`, `Teclado`) y la tabla `public | product` en `security_db`.

### 9.5. Cómo pasa a DEV (AWS — Aurora PostgreSQL 16.13 confirmado por Escala)

Con la configuración anterior **no necesitas cambiar tu código Java ni `pom.xml`** para subir a DEV. En AWS, Escala opera **3 clusters Amazon Aurora PostgreSQL 16.13** con **TLS obligatorio** (`core` Writer/Reader para `fija`/`despliegue`, `soporte` vía **RDS Proxy** para `sites`/`pangea`/`ticketera`, y `seguridad` accesible **únicamente vía RDS Proxy** para `security`):

| Elemento | Qué hacer en DEV (AWS) | Regla CoE |
|---|---|---|
| **Esquema de BD** | Versionar los `.sql` (`CREATE TABLE`, índices, seeds) en el repositorio **Liquibase** (`db-gesosis-<dominio>-postgresql`) usando usuario **DDL** dedicado. | Prohibido usar `ddl-auto` o `SQL_INIT_MODE=always` en DEV; los `.sql` en `src/scripts/<version>/` pasan por el *Query Safety Validator* del pipeline Liquibase (`A10/A12`). |
| **Credenciales** | Secretos de aplicación ya creados en **AWS Secrets Manager** (usuario **DML** separado por esquema + **TLS obligatorio** en URL JDBC). | Cero credenciales en Git ni en `application.yml`. |
| **Config Server** | Crear el archivo `<dominio>.yml` (ej. `security.yml`, **sin sufijo `-dev`**) en la rama `main` del repo `cfg-gesosis-dev` usando sintaxis `{secret}<ruta>#<campo>`. | `ms-genesis-config-server` resuelve secretos vía adaptador `aws-secrets-manager` (`Integración 47 v2.0`). |
| **Despliegue EKS** | Verificar `configServerEnabled=true`, `package=aws_ecr` (JDK 25) y `delivery=aws_eks` en `cfg/devops.properties`. | Subir por GitFlow 2.0 (`feature/...` $\rightarrow$ PR `develop` con `[TIOLIM-XYZ]- ...`). |

Ejemplo de `security.yml` para el repositorio **`cfg-gesosis-dev`** (rama `main`):

```yaml
spring:
  datasource:
    url: "{secret}gesosis/security/database#url"
    username: "{secret}gesosis/security/database#username"
    password: "{secret}gesosis/security/database#password"
```

---

## 10. Paso 8: Conectar el MFE (`mfe-security`) con el Microservicio sin CORS

Para consumir `ms-genesis-security` desde `ng-genesis-mf-security` cargado dentro de la App Shell (`http://localhost:4200/mfe-security`) sin hacks de CORS en Java:

### 10.1. Interceptor de los 4 headers `UNICA` y `HttpClient` en la Shell

Cuando un MFE corre federado dentro de la Shell, usa el `HttpClient` del Host:

1. Crea `ng-genesis-gesosis-shell/src/app/core/interceptors/unica-headers.interceptor.ts`:
   ```ts
   import { HttpInterceptorFn } from '@angular/common/http';

   const SESSION_PID = generateUuid();

   function generateUuid(): string {
     if (typeof crypto !== 'undefined' && typeof crypto.randomUUID === 'function') {
       return crypto.randomUUID();
     }
     return '550e8400-e29b-41d4-a716-446655440000';
   }

   export const unicaHeadersInterceptor: HttpInterceptorFn = (req, next) => {
     return next(
       req.clone({
         setHeaders: {
           'UNICA-ServiceId': generateUuid(),
           'UNICA-PID': SESSION_PID,
           'UNICA-Application': 'gesosis-web',
           'UNICA-User': 'dev-local',
         },
       }),
     );
   };
   ```
2. Regístralo en `ng-genesis-gesosis-shell/src/app/app.config.ts`:
   ```ts
   provideHttpClient(withInterceptors([unicaHeadersInterceptor])),
   ```

### 10.2. Configurar `proxy.conf.json` en la Shell y el MFE

Como Angular y Spring Boot corren dentro del mismo contenedor `genesis-dev`, crea `proxy.conf.json` en ambos repos Frontend apuntando `/security` hacia `http://127.0.0.1:8080` y regístralo en `serve-original.options.proxyConfig` dentro de `angular.json`:

```json
{
  "/security": {
    "target": "http://127.0.0.1:8080",
    "secure": false,
    "changeOrigin": true
  }
}
```

### 10.3. Renombrar `mfe-angular` $\rightarrow$ `mfe-security` (Multi-dominio sin colisión de rutas)

- Cambia `name: 'mfe-angular'` $\rightarrow$ `name: 'mfe-security'` en `ng-genesis-mf-security/federation.config.js` y asegúrate de que `'./Routes'` apunte a `./src/app/mfe-angular/mfe-angular.routes.ts`.
- Actualiza las referencias `mfe-angular` $\rightarrow$ `mfe-security` en `ng-genesis-gesosis-shell` (`public/config/federation.manifest.json`, `src/main.ts`, `src/app/app.routes.ts`, servicios, vistas y specs).
- **¿Por qué `/mfe-security` y no `/security`?** Porque `/security` está reservado para el proxy de APIs (`/security/v1/...`); así recargar (`F5`) en `http://localhost:4200/mfe-security` nunca colisiona con el backend.
- **Botones TDP y tests Vitest 4:** `<tdp-button>` recibe la etiqueta vía atributo `text="..."` (no texto interno), y las pruebas unitarias espejo en Vitest 4 usan `Injector.create` + `runInInjectionContext` sin `TestBed` (`pnpm run lint` y `pnpm test -- --run`).

---

## 11. Paso 9: Generar y Levantar `ms-genesis-config-server` (`:8888`) + `cfg-gesosis-dev`

### 11.1. Generar el Config Server con `itp configserver`

Dentro de `genesis-dev`:

```bash
cd /workspace
itp configserver
```

Selecciona la organización **`Genesis`**. Genera la carpeta **`ms-genesis-config-server`** (con guion).

### 11.2. Configurarlo para AWS Secrets Manager (`us-east-1`) y `aws_eks`

1. En `ms-genesis-config-server/src/main/resources/application.yml` (conservando siempre `# pragma: allowlist secret` para `SecretsSearch`):
   ```yaml
   genesis:
     configserver:
       secrets:
         enabled: ${GENESIS_CONFIGSERVER_SECRETS_ENABLED:true} # pragma: allowlist secret
         provider: ${GENESIS_CONFIGSERVER_SECRETS_PROVIDER:aws-secrets-manager} # pragma: allowlist secret
         fail-fast: false # pragma: allowlist secret
         aws:
           secrets-manager:
             region: ${AWS_REGION:us-east-1} # pragma: allowlist secret
   ```
2. En `ms-genesis-config-server/cfg/devops.properties`: descomenta `*.stages.delivery.type=aws_eks` y comenta `*.stages.delivery.type=azure_aks` en `dev`, `cert` y `prod`.
3. Compila y valida (si ya tienes `ms-genesis-security` corriendo en el contenedor, pasa `-DargLine="-Dserver.port=0"` para evitar choque de puerto en `ConfigserverApplicationTests`):
   ```bash
   cd /workspace/ms-genesis-config-server
   mvn clean verify -DargLine="-Dserver.port=0"
   ```

### 11.3. Crear el repo local `cfg-gesosis-dev` (rama `main`) y arrancar en `:8888`

```bash
mkdir -p /workspace/cfg-gesosis-dev && cd /workspace/cfg-gesosis-dev
git init -b main
cat > security.yml << 'EOF'
gesosis:
  domain: security
  environment: local-via-configserver
EOF
git add security.yml && git commit -m "chore(cfg): agregar security.yml base"

cd /workspace/ms-genesis-config-server
export GIT_URI="file:/workspace/cfg-gesosis-dev"
export GIT_USERNAME=""
export GIT_TOKEN=""
export GENESIS_CONFIGSERVER_SECRETS_ENABLED="false"
mvn spring-boot:run
```

**Verificación (PowerShell):**
```powershell
docker exec genesis-dev curl -s http://localhost:8888/actuator/health
docker exec genesis-dev curl -s http://localhost:8888/security/local
```
Debe responder `{"status":"UP"}` y las propiedades de `cfg-gesosis-dev/security.yml`.

---

## 12. Paso 10: Crear y Probar el Repositorio Liquibase (`db-gesosis-security-postgresql`)

Siguiendo [CoE Devops A10](../02_contexto/lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md), [A12](../02_contexto/lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md) y [A13](../02_contexto/lineamientos_coe/CoE%20Devops/A13_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md):

1. Estructura obligatoria en rama **`develop`**:
   - `cfg/db.changelog-root.xml`: `<includeAll path="src/scripts/$VERSION" relativeToChangelogFile="false"/>` (**no modificar `$VERSION`**).
   - `cfg/devops.properties`: `version=1.0`, `dev/cert/prod.flow=update,rollback` y `*.stages.*.type=liquibase`.
   - `cfg/liquibase.properties`: credenciales con prefijo `secret:LIQUIBASE-GESOSIS-SECURITY-USERNAME/PASSWORD/URL` y `driver=org.postgresql.Driver`.
   - `src/scripts/1.0/1_*.sql`, `2_*.sql`: primera línea `--liquibase formatted sql`, `--changeset autor:id tag:1.0`, `--rollback ...` en cada bloque y sin operaciones prohibidas por el *Query Safety Validator* (`DROP`/`TRUNCATE`, `DELETE/UPDATE` sin `WHERE`, `NOT NULL` sin `DEFAULT`, prefijos sensibles `pii_`/`sec_`/`passwords`).

2. **Ejecutar contra `postgres-local` con contenedor efímero (PowerShell, dentro de tu carpeta `genesis-dev`):**
   ```powershell
   docker run --rm `
     --network genesis-net `
     --entrypoint sh `
     -v "${PWD}\db-gesosis-security-postgresql:/liquibase/changelog:ro" `
     liquibase/liquibase:4.31 `
     -c 'sed "s/[$]VERSION/1.0/g" /liquibase/changelog/cfg/db.changelog-root.xml > /tmp/root.xml && liquibase --search-path=/liquibase/changelog,/tmp --changelog-file=root.xml --url=jdbc:postgresql://postgres-local:5432/security_db --username=security_user --password=localdevpass update'
   ```
   > **Importante:** Usa **comillas simples `'...'`** en `-c` para que PowerShell no expanda `$VERSION` como variable vacía.

3. **Verificar tablas e historial en `security_db`:**
   ```powershell
   docker exec -it postgres-local psql -U security_user -d security_db -c "\dt" -c "SELECT id, author, filename FROM databasechangelog;"
   ```

---

## 13. Uso Diario (Después de Reiniciar tu PC)

No necesitas volver a ejecutar `docker build`, `docker run`, `npm install -g @itp/itp-cli` ni `pnpm install`. Solo haz esto:

1. **Pestaña 1 (PowerShell) — Encender `postgres-local`, entrar a `genesis-dev` y levantar el Backend:**
   ```powershell
   docker start postgres-local
   docker start -ai genesis-dev
   ```
   Dentro de `genesis-dev` (nota `SQL_INIT_MODE="never"` porque las tablas ya existen en `postgres-local`):
   ```bash
   cd /workspace/ms-genesis-security
   export DB_URL="jdbc:postgresql://postgres-local:5432/security_db"
   export DB_USER="security_user"
   export DB_PASSWORD="localdevpass"
   export SQL_INIT_MODE="never"
   mvn spring-boot:run \
     -Dspring-boot.run.profiles=local \
     -Dspring-boot.run.arguments="--spring.config.import=optional:configserver:"
   ```

2. **Pestaña 2 (PowerShell) — Levantar el MFE Remote del dominio:**
   ```powershell
   docker exec -it genesis-dev bash
   ```
   ```bash
   cd /workspace/ng-genesis-mf-security
   pnpm exec ng serve --port 4201
   ```

3. **Pestaña 3 (PowerShell) — Levantar la App Shell (Host único):**
   ```powershell
   docker exec -it genesis-dev bash
   ```
   ```bash
   cd /workspace/ng-genesis-gesosis-shell
   pnpm exec ng serve --port 4200
   ```

4. **Pestaña 4 (Opcional — si deseas levantar el Config Server en `:8888`):**
   ```powershell
   docker exec -it genesis-dev bash
   ```
   ```bash
   cd /workspace/ms-genesis-config-server
   export GIT_URI="file:/workspace/cfg-gesosis-dev"
   export GIT_USERNAME=""
   export GIT_TOKEN=""
   export GENESIS_CONFIGSERVER_SECRETS_ENABLED="false"
   mvn spring-boot:run
   ```

---

## 14. Solución Rápida de Errores Comunes (Troubleshooting)

| Error / Síntoma | Causa | Solución |
|---|---|---|
| `docker buildx build requires 1 argument` | Faltó el punto `.` al final del comando. | Ejecutar `docker build -t genesis-dev-local .` |
| `Bind for 0.0.0.0:8080 failed: port is already allocated` | Otro servicio ocupa ese puerto en Windows. | Ejecutar `docker rm genesis-dev` y mapear un puerto libre (ej. `-p 18080:8080`). |
| `No plugin found for prefix 'spring-boot'` | Ejecutaste `mvn` en `/workspace` en lugar de entrar al microservicio. | Hacer `cd /workspace/ms-genesis-<dominio>` (ej. `ms-genesis-security`) antes de correr `mvn`. |
| `Could not find artifact com.tdp.genesis:genesis-spring-*:4.0.0` | `settings.xml` apunta solo a `wic-mvn-prod` o `genesis-mvn-prod-local`. | Agregar el `<server>` y `<repository>` de **`genesis-mvn-prod`** en `settings.xml` y correr `mvn clean verify -U`. |
| `Unused declared dependencies found: org.postgresql:postgresql` | `maven-dependency-plugin` no detecta en compilación los drivers JDBC cargados por SPI en runtime. | Agregar `<ignoredUnusedDeclaredDependency>org.postgresql:postgresql:jar::</ignoredUnusedDeclaredDependency>` en `pom.xml` (Paso 7.2). |
| `duplicate key value violates unique constraint` al reiniciar contra `postgres-local` | Se volvió a arrancar con `SQL_INIT_MODE="always"` sobre tablas que ya tienen datos. | Cambiar a `export SQL_INIT_MODE="never"` en los arranques posteriores al primero. |
| `WARN ConfigServerConfigDataLoader: Connection refused (localhost:8888)` | No hay Config Server levantado en local y está configurado como `optional`. | Es esperado e inofensivo en local (o desaparece si levantas `ms-genesis-config-server` en el Paso 9). |
| `BindException: Address already in use` en `ConfigserverApplicationTests.main` | Otro microservicio o contexto ocupa el puerto al correr `mvn clean verify`. | Ejecutar `mvn clean verify -DargLine="-Dserver.port=0"` en local. |
| `HTTP 503 Service Unavailable` durante `pnpm install` | Demasiadas conexiones paralelas hacia Artifactory. | Ejecutar con `npm_config_network_concurrency=4 npm_config_fetch_retries=5 pnpm install`. |
| `401 Unauthorized` en `genesis-npm-dev/@tdp/...` | `.npmrc` solo tiene `_auth` para `genesis-npm-prod`. | Agregar las 3 líneas de `_auth` también para `genesis-npm-dev/` en `$env:USERPROFILE\.npmrc`. |
| `Error: Unknown argument: host` en `ng serve` | El builder `native-federation` no acepta `--host` por CLI. | Configurar `"host": "0.0.0.0"` en `serve-original` de `angular.json` y correr `pnpm exec ng serve --port <puerto>`. |
| `ERR_EMPTY_RESPONSE` al abrir `localhost:4201` o `4200` | Angular escuchó solo en `127.0.0.1` dentro de Docker. | Aplicar el ajuste de `"host": "0.0.0.0"` en `angular.json` (Paso 6) y reiniciar `ng serve`. |
| `Servicio No Disponible [mfe-security]` en la Shell | `federation.manifest.json` apunta al puerto `4203` o a un `name` distinto al de `federation.config.js`. | Confirmar `4201` y `mfe-security` en ambos archivos, reiniciar `ng serve` y recargar (`Ctrl + Shift + R`). |
| La Shell sigue mostrando el contador de ejemplo en lugar del nuevo feature | `federation.config.js` del MFE expone `./Routes` apuntando directo a `counter.routes.ts`. | Apuntar `./Routes` a `./src/app/mfe-angular/mfe-angular.routes.ts` y reiniciar `ng serve` en el MFE. |
| `<tdp-button>` aparece vacío o tildes salen como `?` tras pipe en PowerShell | `<tdp-button>` exige atributo `text="..."`; PowerShell 5.1 envía pipes en CP850/1252. | Usar `<tdp-button text="...">` y guardar archivos en UTF-8 (o escapes `\u00f3` si escribes por pipe). |
| `sed: unterminated 's' command` al correr Liquibase en PowerShell | PowerShell expandió `$VERSION` dentro de comillas dobles `"-c ..."`. | Envolver el argumento `-c` en **comillas simples `'...'`** y usar `sed "s/[$]VERSION/1.0/g"`. |

---

## 15. Validaciones Obligatorias Antes de Subir Cambios (PR a `develop`)

- **Backend:** ejecutar `mvn clean verify` (valida ArchUnit, SpotBugs, Checkstyle, `dependency:analyze-only` y cobertura JaCoCo $\ge 90\%$).
- **Frontend:** ejecutar `pnpm run lint && pnpm test -- --run && pnpm run build` (mantener `pnpm-lock.yaml` actualizado y **nunca** subir `.npmrc`).
- **Base de Datos (Liquibase):** validar formato `--liquibase formatted sql`, `tag:<version>`, `--rollback` y probar con `liquibase/liquibase:4.31` contra `postgres-local`.
- **GitFlow 2.0:** trabajar en rama `feature/<descripcion>` creada desde `develop` y abrir PR con formato `[TIOLIM-XYZ]- [descripción]` (merge **SQUASH** por LT).

---

## 16. Referencias Oficiales CoE

- [Guía Arquitectónica GESOSIS: Genesis 4.0.0 sobre AWS (Escala v1.2)](ARQUITECTURA_REFERENCIA_GESOSIS_GENESIS_AWS.md)
- [Guía de Desarrollo y Buenas Prácticas Genesis + CoE](GUIA_DESARROLLO_GENESIS_COE.md)
- [ITP CLI: instalación, conceptos y uso seguro](../02_contexto/lineamientos_coe/Integraci%C3%B3n/14_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md)
- [Generación de Credenciales Artifactory](../02_contexto/lineamientos_coe/Integraci%C3%B3n/16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)
- [Microservicio Hexagonal (Genesis 4.0.0)](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md)
- [Lineamientos Técnicos de Integración (BD y HikariCP)](../02_contexto/lineamientos_coe/Integraci%C3%B3n/20_LINEAMIENTOS.md)
- [Config Server y Secretos (AWS Secrets Manager / Key Vault)](../02_contexto/lineamientos_coe/Integraci%C3%B3n/47_Creaci%C3%B3n%20de%20Config%20Server%20y%20configuraci%C3%B3n%20con%20Azure%20Key%20Vault%20%26amp%3B%20BitBucket.md)
- [Pipelines de Base de Datos con Liquibase (A09)](../02_contexto/lineamientos_coe/CoE%20Devops/A09_Pipelines%20de%20Base%20de%20Datos%20con%20Liquibase.md)
- [Estructura del Repositorio Liquibase (A10)](../02_contexto/lineamientos_coe/CoE%20Devops/A10_Requisitos%20y%20estructura%20del%20repositorio.md)
- [Agente IA — Query Safety Validator (A12)](../02_contexto/lineamientos_coe/CoE%20Devops/A12_Agente%20IA%20-%20Validaci%C3%B3n%20de%20scripts.md)
- [Pipeline Ejecución PostgreSQL Liquibase (A13)](../02_contexto/lineamientos_coe/CoE%20Devops/A13_Pipeline%20Ejecuci%C3%B3n%20PostgreSQL%20Azure%20%28Cloud%29.md)
- [Lineamiento de Arquitectura: MicroFrontends Corporativos](../02_contexto/lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)
- [Arquetipo Angular Hexagonal](../02_contexto/lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md)
- [WorkFlow DevOps 2.0](../02_contexto/lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md)
- [Pipeline Microfrontend AWS (S3 + CloudFront)](../02_contexto/lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)
