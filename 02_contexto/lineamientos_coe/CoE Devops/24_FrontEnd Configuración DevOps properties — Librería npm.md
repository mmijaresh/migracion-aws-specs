---
title: "FrontEnd: Configuración DevOps properties — Librería npm"
module: "CoE Devops"
source_html: "24.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# FrontEnd: Configuración DevOps properties — Librería npm[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

## 1. Propósito[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

El propósito de este documento es guiar en la configuración del archivo `cfg/devops.properties` para los repositorios de librerías npm que se publican a Artifactory.

Este documento está dirigido a los LT, arquitectos, developers y operaciones que necesiten hacer uso del pipeline de librerías Node 24, tanto si el proyecto usa npm como si usa pnpm.

## 2. Requisitos[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

- Repositorio que cumpla los **[Requisitos del repositorio para publicar paquetes npm](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)**
- Repositorios Artifactory del equipo creados

La creación de los repositorios Artifactory la realiza el equipo AD

Se solicita a través del portal de servicio:
[Solicitudes AD — Artifactory](https://integratelperu.atlassian.net/servicedesk/customer/portal/1156/group/1699)

## 3. Stages a declarar[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

El `flow` de una librería tiene **tres** stages:

| Stage | Qué hace |
| --- | --- |
| `prepare` | Deja el `.npmrc` apuntando al repositorio de lectura e instala dependencias |
| `build` | Compila los paquetes |
| `publish` | Publica los paquetes en el repositorio de escritura |

No es necesario declarar los demás stages

Una librería **se publica, no se despliega**: no hay imagen Docker ni servidor al que entregar. Stages como `package`, `delivery` o `scan` no aplican y no hace falta incluirlos en el `flow`.

Checkout, SecretsSearch, CodeQuality, Promote Release y Promote Production **no se declaran en el flow**: el pipeline los ejecuta por su cuenta según el ambiente y el flujo de ramas.

## 4. Configuración base[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

```
```

```
```

| 1 2 3 4 5 | language=node pckmgr=pnpm  codequality=true secretsSearch=false |
| --- | --- |

### 4.1. El gestor de paquetes[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

Es lo único que diferencia un proyecto npm de un proyecto pnpm. Se declara en uno de estos dos lugares:

| Clave | Ámbito | Prioridad |
| --- | --- | --- |
| `pckmgr` | Cabecera, para todo el archivo | Gana si está presente |
| `<env>.stages.build.type` | Por ambiente | Se usa si no hay `pckmgr` |

Si no se declara ninguna de las dos, se asume `npm`.

El valor **no construye los comandos**: solo indica qué gestor usa el proyecto. Los comandos salen siempre de `stages.<stage>.command`. Lo único que cambia por sí solo es el comando de tests del stage CodeQuality, que pasa de `npm test` a `pnpm test`.

Variante npm del bloque de dev, para comparar:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 | dev.stages.prepare.type=node dev.stages.prepare.repository=mimovistarsuperapp-npm-dev dev.stages.prepare.command=npm install  dev.stages.build.type=npm dev.stages.build.command=npm run build  dev.stages.publish.type=node dev.stages.publish.repository=mimovistarsuperapp-npm-dev-local dev.stages.publish.command=npm publish |
| --- | --- |

`build.type` solo acepta `npm` o `pnpm`

Cualquier otro valor hace fallar el pipeline. También es válido **omitir la clave**: el stage ejecuta igualmente lo que diga `build.command`.

### 4.2. Los flags de stage[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

Los flags solo aplican en dev

- **Dev:** `codequality` y `secretsSearch` se respetan. Lo que se declare aquí es lo que se ejecuta.
- **Cert:** ambos stages son **mandatorios** y se ejecutan siempre, valga lo que valga el flag. Cualquier exoneración se gestiona con el equipo **AD**.
- **Producción:** no aplican.

Consecuencia práctica: en cuanto se encienda el job de cert, CodeQuality se ejecuta. El proyecto debe tener listos sus tests y su `cfg/sonar.properties` antes de ese momento.

## 5. Los dos repositorios de Artifactory[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

Cada ambiente usa **dos repositorios distintos**, y no son intercambiables.

| Stage | Repositorio | Rol |
| --- | --- | --- |
| `prepare` | `<equipo>-npm-<ambiente>` | **Virtual**, de lectura. Resuelve npmjs y los paquetes propios ya publicados. |
| `publish` | `<equipo>-npm-<ambiente>-local` | **Local**, de escritura. |

Publicar contra un repositorio virtual falla

El sufijo `-local` en el `publish` no es opcional.

El `.npmrc` lo escribe el stage `prepare` apuntando al virtual, y el stage `publish` lo **sobrescribe** apuntando al local. Es intencional: el registry vigente en el momento de publicar tiene que ser el de escritura.

![Repositorio local en Artifactory](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/aws/frontend/librerias/config-devops-prop-lib-pnpm/artifactory-repo-local.png)

(((Captura del arbol de repositorios de Artifactory mostrando los DOS del mismo ambiente uno encima del otro: mimovistarsuperapp-npm-dev y mimovistarsuperapp-npm-dev-local, para que se vea que son distintos y cual lleva el sufijo. La confusion entre ambos es el error mas comun de esta seccion)))

(((Captura del arbol de repositorios de Artifactory mostrando los DOS del mismo ambiente uno encima del otro: mimovistarsuperapp-npm-dev y mimovistarsuperapp-npm-dev-local, para que se vea que son distintos y cual lleva el sufijo. La confusion entre ambos es el error mas comun de esta seccion)))

## 6. Configuración por ambiente[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

### 6.1. Development[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 | dev.flow=prepare,build,publish  # Prepare — repositorio VIRTUAL de lectura dev.stages.prepare.type=node dev.stages.prepare.repository=mimovistarsuperapp-npm-dev dev.stages.prepare.command=pnpm install --frozen-lockfile  # Build dev.stages.build.command=pnpm -r build  # Publish — repositorio LOCAL de escritura dev.stages.publish.type=node dev.stages.publish.repository=mimovistarsuperapp-npm-dev-local dev.stages.publish.command=pnpm -r publish --no-git-checks |
| --- | --- |

### 6.2. Certification[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

Idéntico salvo los repositorios:

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | cert.flow=prepare,build,publish  cert.stages.prepare.type=node cert.stages.prepare.repository=mimovistarsuperapp-npm-cert cert.stages.prepare.command=pnpm install --frozen-lockfile  cert.stages.build.command=pnpm -r build  cert.stages.publish.type=node cert.stages.publish.repository=mimovistarsuperapp-npm-cert-local cert.stages.publish.command=pnpm -r publish --no-git-checks |
| --- | --- |

### 6.3. Production[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 | prod.flow=prepare,build,publish  prod.stages.prepare.type=node prod.stages.prepare.repository=mimovistarsuperapp-npm-prod prod.stages.prepare.command=pnpm install --frozen-lockfile  prod.stages.build.command=pnpm -r build  prod.stages.publish.type=node prod.stages.publish.repository=mimovistarsuperapp-npm-prod-local prod.stages.publish.command=pnpm -r publish --no-git-checks |
| --- | --- |

En producción se reconstruye, no se promueve

A diferencia de Maven, para npm no existe promoción de artefacto entre ambientes: producción vuelve a construir y publicar desde el tag de release. El contenido debería coincidir con lo certificado, pero no es el mismo paquete bit a bit.

## 7. Detalle de las claves[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

### 7.1. `publish.type=node`[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

Es el valor que publica el paquete en Artifactory.

No confundir con `frontend_node`

`publish.type=frontend_node` **no publica el paquete**: solo registra metadatos de despliegue. Para una librería el valor correcto es `node`.

### 7.2. `--no-git-checks`[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

Es obligatorio cuando se usa pnpm. `pnpm publish` aborta por defecto si la rama actual no es la de publicación (`main` por defecto), y los jobs de dev corren sobre `develop`.

### 7.3. `pnpm -r`[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

Recorre los proyectos del workspace respetando el orden de dependencias, salta los marcados `private` y salta los que ya existan publicados en esa versión. Ver la sección 3 de **[Requisitos del repositorio](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)** para el caso de paquete único.

### 7.4. Claves que **no** van en este archivo[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

| Clave | Por qué no |
| --- | --- |
| `stages.build.releaseRepo` / `snapshotRepo` | El pipeline las resuelve a partir del equipo y el ambiente. Lo que se escriba aquí se descarta. |
| `stages.publish.releaseRepo` | Igual que la anterior. |
| Comando de tests completo | El comando de tests no es configurable. Lo único que se puede ajustar es el **gestor**, vía `pckmgr` o `build.type`: el resultado es `npm test` o `pnpm test`. |

## 8. Archivo completo de referencia[](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 | ######################################################################## # <nombre-del-repo> — publicacion de librerias npm a Artifactory # # Stages del flow: prepare, build, publish ########################################################################  language=node pckmgr=pnpm  codequality=true secretsSearch=false  # ####################### DEVELOPMENT ####################### #  dev.flow=prepare,build,publish  dev.stages.prepare.type=node dev.stages.prepare.repository=mimovistarsuperapp-npm-dev dev.stages.prepare.command=pnpm install --frozen-lockfile  dev.stages.build.command=pnpm -r build  dev.stages.publish.type=node dev.stages.publish.repository=mimovistarsuperapp-npm-dev-local dev.stages.publish.command=pnpm -r publish --no-git-checks  # ####################### CERTIFICATION ####################### #  cert.flow=prepare,build,publish  cert.stages.prepare.type=node cert.stages.prepare.repository=mimovistarsuperapp-npm-cert cert.stages.prepare.command=pnpm install --frozen-lockfile  cert.stages.build.command=pnpm -r build  cert.stages.publish.type=node cert.stages.publish.repository=mimovistarsuperapp-npm-cert-local cert.stages.publish.command=pnpm -r publish --no-git-checks  # ####################### PRODUCTION ####################### #  prod.flow=prepare,build,publish  prod.stages.prepare.type=node prod.stages.prepare.repository=mimovistarsuperapp-npm-prod prod.stages.prepare.command=pnpm install --frozen-lockfile  prod.stages.build.command=pnpm -r build  prod.stages.publish.type=node prod.stages.publish.repository=mimovistarsuperapp-npm-prod-local prod.stages.publish.command=pnpm -r publish --no-git-checks |
| --- | --- |
