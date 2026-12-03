# Guía Práctica de Levantamiento Local: Framework Genesis 4.0.0 + MicroFrontends Angular

> **Propósito:** Guía paso a paso, didáctica y probada para que cualquier desarrollador del equipo pueda levantar en su PC local (usando **Docker Desktop**) los 3 componentes base del ecosistema **Genesis**:
> 1. **Microservicio Backend Hexagonal** (`Genesis 4.0.0` · Java 25 · Spring Boot 4.1.1 · WebFlux)
> 2. **App Shell Frontend** (`Angular 22` · Native Federation · Orquestador Host)
> 3. **Microfrontend Remoto (MFE)** (`Angular 22` · Native Federation · Arquitectura Hexagonal + Design System TDP)

---

## 1. Arquitectura Local (Vista Rápida)

Todo el stack (Java 25, Maven 3.9.9, Node 24 LTS, pnpm 10 y Git) corre **aislado dentro de un contenedor Docker persistente**, mientras que tu código fuente y tus credenciales permanecen en tu equipo Windows:

```mermaid
flowchart LR
    subgraph WIN ["Tu Equipo Windows"]
        IDE["Editor / IDE<br/>(Carpeta genesis-dev)"]
        CREDS["Credenciales Externas<br/>(.npmrc y .m2/settings.xml)"]
        BROWSER["Navegador / curl<br/>localhost:4200 | 4201 | 18080"]
    end

    subgraph DKR ["Contenedor Docker: genesis-dev"]
        MS["MS Hexagonal<br/>Java 25 / Spring Boot<br/>Puerto interno: 8080"]
        SHELL["App Shell Angular<br/>Native Federation<br/>Puerto interno: 4200"]
        MFE["MFE Remote Angular<br/>remoteEntry.json<br/>Puerto interno: 4201"]
    end

    IDE -. "Volumen /workspace" .-> DKR
    CREDS -. "Montaje seguro" .-> DKR
    BROWSER -- "18080 -> 8080" --> MS
    BROWSER -- "4200 -> 4200" --> SHELL
    BROWSER -- "4201 -> 4201" --> MFE
    SHELL -- "Carga federada" --> MFE
```

### Mapa de Puertos Locales

| Componente | Carpeta en `/workspace` | Puerto en tu Windows | URL de prueba |
|---|---|---:|---|
| **MS Hexagonal** | `ms-genesis-<modulo>` | `18080` *(mapeado al `8080` interno)* | `http://localhost:18080/<modulo>/v1/products` |
| **App Shell** | `ng-genesis-<modulo>-shell` | `4200` | `http://localhost:4200` |
| **MFE Remote** | `ng-genesis-mf-<modulo>` | `4201` | `http://localhost:4201/remoteEntry.json` |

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

# 3. Node.js 24 LTS + pnpm 10 (estándar obligatorio MFE Angular)
RUN curl -fsSL https://deb.nodesource.com/setup_24.x | bash - \
    && apt-get install -y --no-install-recommends nodejs \
    && npm install -g pnpm@10 \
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

Debes ver **Java 25**, **Maven 3.9.9**, **Node v24.x**, **pnpm 10.x** y **Git**.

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

1. **Microservicio Hexagonal (Genesis 4.0.0):**
   ```bash
   cd /workspace
   itp microservice
   ```
   Selecciona: Plataforma **`Cloud`** $\rightarrow$ Arquitectura **`Hexagonal`** $\rightarrow$ Organización (ej. `Genesis`) $\rightarrow$ Nombre (solo letras minúsculas, mínimo 2, sin números ni guiones; ej. `gesosis`).  
   Genera la carpeta `ms-genesis-gesosis`.

2. **App Shell Angular (Orquestador Host):**
   ```bash
   cd /workspace
   itp webapp
   ```
   Ingresa: Nombre **`ng-genesis-gesosis-shell`** $\rightarrow$ Framework **`Angular`** $\rightarrow$ Tipo **`Shell (Orquestador Host)`**.

3. **MFE Remote Angular (Microfrontend Remoto):**
   ```bash
   cd /workspace
   itp webapp
   ```
   Ingresa: Nombre **`ng-genesis-mf-gesosis`** $\rightarrow$ Framework **`Angular`** $\rightarrow$ Tipo **`MFE (Microfrontend Remoto)`**.

---

## 7. Paso 5: Compilar, Validar y Levantar el Microservicio Hexagonal

En la **Pestaña 1** (dentro del contenedor):

### 7.1. Compilar y ejecutar Quality Gates locales

```bash
cd /workspace/ms-genesis-gesosis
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
curl.exe -H "unica-serviceid: 550e8400-e29b-41d4-a716-446655440000" -H "unica-application:genesis" -H "unica-pid:550e8400-e29b-41d4-a716-446655440000" -H "unica-user:genesis" http://localhost:18080/gesosis/v1/products
```

Debe responder un arreglo JSON con los productos de ejemplo (`Laptop`, `Mouse`, `Teclado`).

---

## 8. Paso 6: Instalar y Levantar el MFE Remote (`4201`) y la App Shell (`4200`)

> [!NOTE]
> Para dejar el microservicio corriendo en la Pestaña 1, abre nuevas pestañas en **Windows Terminal (`+`)** y entra al mismo contenedor con `docker exec -it genesis-dev bash`.

### 8.1. Levantar el MFE Remote (`ng-genesis-mf-gesosis`) — Pestaña 2

1. Entra al contenedor desde PowerShell:
   ```powershell
   docker exec -it genesis-dev bash
   ```
2. Dentro del contenedor, configura `"host": "0.0.0.0"` en `angular.json` (necesario para acceder desde tu navegador de Windows hacia Docker), instala dependencias con `pnpm` limitando concurrencia (para no saturar Artifactory) y levanta en el puerto `4201`:
   ```bash
   cd /workspace/ng-genesis-mf-gesosis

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

## 9. Uso Diario (Después de Reiniciar tu PC)

No necesitas volver a ejecutar `docker build`, `docker run`, `npm install -g @itp/itp-cli` ni `pnpm install`. Solo haz esto:

1. **Pestaña 1 (PowerShell) — Encender el contenedor y levantar el Backend:**
   ```powershell
   docker start -ai genesis-dev
   ```
   ```bash
   cd /workspace/ms-genesis-gesosis
   mvn spring-boot:run -Dspring-boot.run.arguments="--spring.config.import=optional:configserver:"
   ```

2. **Pestaña 2 (PowerShell) — Levantar el MFE Remote:**
   ```powershell
   docker exec -it genesis-dev bash
   ```
   ```bash
   cd /workspace/ng-genesis-mf-gesosis
   pnpm exec ng serve --port 4201
   ```

3. **Pestaña 3 (PowerShell) — Levantar la App Shell:**
   ```powershell
   docker exec -it genesis-dev bash
   ```
   ```bash
   cd /workspace/ng-genesis-gesosis-shell
   pnpm exec ng serve --port 4200
   ```

---

## 10. Solución Rápida de Errores Comunes (Troubleshooting)

| Error / Síntoma | Causa | Solución |
|---|---|---|
| `docker buildx build requires 1 argument` | Faltó el punto `.` al final del comando. | Ejecutar `docker build -t genesis-dev-local .` |
| `Bind for 0.0.0.0:8080 failed: port is already allocated` | Otro servicio ocupa ese puerto en Windows. | Ejecutar `docker rm genesis-dev` y mapear un puerto libre (ej. `-p 18080:8080`). |
| `No plugin found for prefix 'spring-boot'` | Ejecutaste `mvn` en `/workspace` en lugar de entrar al microservicio. | Hacer `cd /workspace/ms-genesis-gesosis` antes de correr `mvn`. |
| `Could not find artifact com.tdp.genesis:genesis-spring-*:4.0.0` | `settings.xml` apunta solo a `wic-mvn-prod` o `genesis-mvn-prod-local`. | Agregar el `<server>` y `<repository>` de **`genesis-mvn-prod`** en `settings.xml` y correr `mvn clean verify -U`. |
| `HTTP 503 Service Unavailable` durante `pnpm install` | Demasiadas conexiones paralelas hacia Artifactory. | Ejecutar con `npm_config_network_concurrency=4 npm_config_fetch_retries=5 pnpm install`. |
| `401 Unauthorized` en `genesis-npm-dev/@tdp/...` | `.npmrc` solo tiene `_auth` para `genesis-npm-prod`. | Agregar las 3 líneas de `_auth` también para `genesis-npm-dev/` en `$env:USERPROFILE\.npmrc`. |
| `Error: Unknown argument: host` en `ng serve` | El builder `native-federation` no acepta `--host` por CLI. | Configurar `"host": "0.0.0.0"` en `serve-original` de `angular.json` y correr `pnpm exec ng serve --port <puerto>`. |
| `ERR_EMPTY_RESPONSE` al abrir `localhost:4201` o `4200` | Angular escuchó solo en `127.0.0.1` dentro de Docker. | Aplicar el ajuste de `"host": "0.0.0.0"` en `angular.json` (Paso 6) y reiniciar `ng serve`. |
| `Servicio No Disponible [mfe-angular]` en la Shell | `federation.manifest.json` apunta al puerto `4203`. | Cambiar `4203` por `4201` en `public/config/federation.manifest.json` de la Shell y recargar (`Ctrl + Shift + R`). |

---

## 11. Validaciones Obligatorias Antes de Subir Cambios (PR a `develop`)

- **Backend:** ejecutar `mvn clean verify` (valida ArchUnit, SpotBugs, Checkstyle y cobertura JaCoCo $\ge 90\%$).
- **Frontend:** ejecutar `pnpm run lint && pnpm test && pnpm run build` (mantener `pnpm-lock.yaml` actualizado y **nunca** subir `.npmrc`).
- **GitFlow 2.0:** trabajar en rama `feature/<descripcion>` creada desde `develop` y abrir PR con formato `[TIOLIM-XYZ]- [descripción]` (merge **SQUASH** por LT).

---

## 12. Referencias Oficiales CoE

- [ITP CLI: instalación, conceptos y uso seguro](../02_contexto/lineamientos_coe/Integraci%C3%B3n/14_ITP%20CLI%20instalaci%C3%B3n%2C%20conceptos%20y%20uso%20seguro.md)
- [Generación de Credenciales Artifactory](../02_contexto/lineamientos_coe/Integraci%C3%B3n/16_Generaci%C3%B3n%20de%20Credenciales%20Artifactory.md)
- [Microservicio Hexagonal (Genesis 4.0.0)](../02_contexto/lineamientos_coe/Integraci%C3%B3n/17_Microservicio%20hexagonal.md)
- [Lineamiento de Arquitectura: MicroFrontends Corporativos](../02_contexto/lineamientos_coe/FrontEnd/13_Lineamiento%20de%20Arquitectura%20MicroFrontends%20Corporativos.md)
- [Arquetipo Angular Hexagonal](../02_contexto/lineamientos_coe/FrontEnd/03_Arquetipo%20Angular%20Hexagonal.md)
- [WorkFlow DevOps 2.0](../02_contexto/lineamientos_coe/CoE%20Devops/09_WorkFlow%20DevOps%202.0.md)
- [Pipeline Microfrontend AWS (S3 + CloudFront)](../02_contexto/lineamientos_coe/CoE%20Devops/22_Pipeline%20Microfrontend%20AWS%20%28S3%20%2B%20CloudFront%29.md)
