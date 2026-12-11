---
title: "FrontEnd: Requisitos del repositorio para publicar paquetes npm"
module: "CoE Devops"
source_html: "23.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# FrontEnd: Requisitos del repositorio para publicar paquetes npm[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

## 1. Propósito[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

El propósito de este documento es listar lo que un repositorio debe cumplir **antes** de ejecutar el pipeline de publicación de librerías npm, y explicar por qué cada requisito existe.

Este documento está dirigido a los LT, arquitectos y developers responsables de una librería o de un monorepo de paquetes compartidos.

Léelo antes de crear el job

Cada punto de esta lista corresponde a un fallo real que hemos visto en ejecución. Varios de ellos **no rompen el build**: lo dejan en verde sin publicar nada, que es peor.

## 2. Requisitos[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

- Repositorio en Bitbucket con el paquete o paquetes a publicar
- Gestor de paquetes **pnpm** (versión 10 o superior)
- Node 24
- Repositorios Artifactory creados por el equipo de **Ingeniería**

## 3. Estructura del repositorio[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

El pipeline soporta dos formas, y el comando de publicación cambia según cuál sea.

### 3.1. Monorepo[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Varios paquetes bajo `packages/`, declarados en `pnpm-workspace.yaml`:

```
```

```
```

| 1 2 3 4 | packages:   - "packages/*"   - "apps/*"   - "tooling/*" |
| --- | --- |

El comando de publicación lleva `-r`, que recorre todos los proyectos del workspace:

```
```

```
```

| 1 | dev.stages.publish.command=pnpm -r publish --no-git-checks |
| --- | --- |

### 3.2. Paquete único en la raíz[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Sin `pnpm-workspace.yaml` ni carpeta `packages/`. El comando **no** lleva `-r`:

```
```

```
```

| 1 | dev.stages.publish.command=pnpm publish --no-git-checks |
| --- | --- |

El flag `-r` no es cosmético

`-r` recorre el workspace y **excluye el proyecto raíz**. Si lo usas en un repositorio de paquete único, no se publica nada. Si lo omites en un monorepo, se publica la raíz del monorepo como si fuera un paquete, y el build termina en verde sin haber publicado las librerías.

## 4. Requisitos del `package.json`[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

### 4.1. Las dependencias entre paquetes usan `workspace:*`[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Este es el requisito más importante del documento.

```
```

```
```

| 1 2 3 | "dependencies": {   "@ds-superapp/tokens": "workspace:*" } |
| --- | --- |

**Nunca** una ruta de disco:

```
```

```
```

| 1 2 3 | "dependencies": {   "@ds-superapp/tokens": "file:../tokens" } |
| --- | --- |

**Por qué.** pnpm reescribe `workspace:*` por la versión real al empaquetar, de modo que el tarball publicado declara una dependencia resoluble desde el registry. En cambio `file:` se publica **literal**: el paquete queda en Artifactory pidiendo una carpeta en el disco de quien lo instale, y falla con:

```
```

```
```

| 1 2 | ERR_PNPM_LINKED_PKG_DIR_NOT_FOUND Could not install from "/home/jenkins/workspace/.../core" as it does not exist. |
| --- | --- |

El paquete queda publicado pero **es ininstalable para todo el mundo**, y el único arreglo es subir versión y republicar.

(((Captura de un package.json lado a lado: a la izquierda el bloque dependencies con "file:../tokens" marcado en rojo, a la derecha el mismo bloque con "workspace:*" en verde. Es el error mas caro del documento y conviene verlo de un vistazo. Reemplaza a package-json-dependencias.png, que solo muestra dos lineas sueltas con version 0.0.1 y no ilustra la diferencia)))

### 4.2. La raíz del monorepo es privada[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

```
```

```
```

| 1 2 3 4 | {   "name": "ds-superapp-web-native",   "private": true } |
| --- | --- |

Hoy `pnpm -r` ya excluye la raíz, así que no se publica. Pero con `private: false` cualquier `pnpm publish` sin `-r` subiría el monorepo entero como un paquete, y terminaría en verde. Marcarla privada hace que ese comando falle de inmediato.

### 4.3. Las versiones no están en `0.0.0`[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

`pnpm publish` **salta en silencio** los paquetes cuya versión ya exista en el registry. Publicar `0.0.0` funciona una vez; a partir de ahí cada publicación necesita una versión nueva.

Si el repositorio usa **Changesets** (recomendado), el flujo es:

```
```

```
```

| 1 2 | pnpm changeset            # describe el cambio pnpm changeset version    # calcula el salto y actualiza los package.json |
| --- | --- |

No hay bump automático en el pipeline

El pipeline no sube la versión de los `package.json`. Cada publicación exige haberla subido antes en el repositorio; si la versión ya existe en Artifactory, el paquete se salta sin publicar.

### 4.4. Los paquetes no publicables están marcados[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Apps de documentación, configuraciones de ESLint o TypeScript y demás utilitarios internos deben llevar `"private": true`. `pnpm -r publish` los salta sin ruido.

### 4.5. No se declara `publishConfig.registry`[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

```
```

```
```

| 1 | "publishConfig": { "registry": "https://..." }   // ← NO |
| --- | --- |

**Por qué.** `publishConfig.registry` gana sobre el `.npmrc` que genera el pipeline. Con él, los tres ambientes acabarían publicando al mismo repositorio, rompiendo la separación dev / cert / prod. El registry debe venir del pipeline, no del repositorio.

### 4.6. Cada paquete expone un script `build`[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

El stage Build ejecuta `pnpm -r build`, que invoca el script `build` de cada paquete respetando el orden de dependencias del workspace.

## 5. Requisitos del control de versiones[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

### 5.1. El `pnpm-lock.yaml` está commiteado y sincronizado[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

El stage `prepare` ejecuta `pnpm install --frozen-lockfile`, que aborta si el lockfile no coincide con el `package.json`:

```
```

```
```

| 1 2 | ERR_PNPM_OUTDATED_LOCKFILE Cannot install with "frozen-lockfile" because pnpm-lock.yaml is not up to date |
| --- | --- |

Cada vez que cambies una dependencia, corre `pnpm install` en local y commitea **los dos archivos**.

No uses `--no-frozen-lockfile` en el pipeline

Es lo que sugiere el propio mensaje de error, pero en CI desactiva la garantía de reproducibilidad: cada build podría resolver versiones distintas sin que nadie se entere. El lockfile va versionado.

### 5.2. El `.npmrc` está en el `.gitignore`[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

El pipeline genera su propio `.npmrc` con el token de Artifactory en tiempo de ejecución. Un `.npmrc` versionado:

- expone un token en el repositorio y en todo su historial;
- puede entrar en conflicto con el que escribe el pipeline.

Usa un `.npmrc.example` sin credenciales como plantilla para el desarrollo local.

## 6. Requisitos para CodeQuality[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Solo aplican si el stage va a ejecutarse. Recuerda que **en cert corre siempre**, sin importar el flag.

### 6.1. Existe `cfg/sonar.properties`[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Es obligatorio. Si falta, `readProperties` devuelve vacío y el análisis continúa con valores nulos, dejando el proyecto sin quality gate asignada y escaneando sin `sources` ni exclusiones.

```
```

```
```

| 1 2 3 4 5 | sonar.projectKey=<nombre del job de Jenkins> sonar.projectName=<nombre del job de Jenkins> sonar.sources=packages sonar.exclusions=**/node_modules/**,**/dist/**,**/.turbo/** sonar.javascript.lcov.reportPaths=packages/core/coverage/lcov.info |
| --- | --- |

`sonar.projectKey` tiene que estar en el archivo

El pipeline lo reescribe, pero **después** de haberlo leído para asignar la quality gate. Si no está de entrada, la llamada sale con `projectKey=null` y SonarQube responde `Project 'null' not found`.

El valor debe coincidir con el tercer segmento de `JOB_NAME`, es decir el nombre del job.

### 6.2. Los tests generan reporte lcov[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Sin reporte, Sonar informa 0% de cobertura. Con Vitest hacen falta tres piezas:

```
```

```
```

| 1 | pnpm add -D @vitest/coverage-v8 --filter <paquete> |
| --- | --- |

```
```

```
```

| 1 2 | // vitest.config.ts coverage: { reporter: ['text', 'lcov'] } |
| --- | --- |

```
```

```
```

| 1 2 | // turbo.json "test": { "dependsOn": ["^build"], "outputs": ["coverage/**"] } |
| --- | --- |

El `outputs` de turbo es el que muerde en silencio

Turbo cachea la tarea `test`. En un acierto de caché reproduce los logs pero **solo restaura los archivos declarados en `outputs`**. Sin esa línea, el segundo build deja el workspace sin `lcov.info` y Sonar reporta 0% sin que nada falle.

### 6.3. El script `test` corre con el gestor del proyecto[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

El stage CodeQuality ejecuta `pnpm test` —o `npm test`, según el gestor declarado en el `devops.properties`— en la raíz del repositorio. En un monorepo, ese script suele delegar en el orquestador:

```
```

```
```

| 1 | "scripts": { "test": "turbo run test" } |
| --- | --- |

y cada paquete expone el suyo (`vitest run`, `jest`, etc.).

## 7. Lista de verificación[](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)

Antes de crear el job:

-  Las dependencias entre paquetes usan `workspace:*`, ninguna `file:`
-  La raíz del monorepo tiene `private: true`
-  Los paquetes a publicar tienen versión distinta de `0.0.0`
-  Las apps y utilitarios internos tienen `private: true`
-  Ningún `package.json` declara `publishConfig.registry`
-  Cada paquete expone un script `build`
-  `pnpm-lock.yaml` está commiteado y sincronizado
-  `.npmrc` está en el `.gitignore`
-  Existe `cfg/sonar.properties` con `sonar.projectKey`
-  Existen los repositorios Artifactory del equipo
