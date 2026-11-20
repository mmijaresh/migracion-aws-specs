---
title: "Pipeline Librería npm Node 24"
module: "CoE Devops"
source_html: "25.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline Librería npm Node 24[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

## 1. Propósito[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

El propósito de este documento es guiar en la creación y ejecución del pipeline que publica librerías npm a Artifactory, tanto con npm como con pnpm.

Este documento está dirigido a los LT, arquitectos, developers, operaciones y demás personal técnico que requiera publicar paquetes compartidos entre proyectos Frontend.

## 2. Requisitos[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

- Accesos a Bitbucket para la actualización de fuentes
- Accesos a la herramienta DevOps: Jenkins
- Repositorio que cumpla los **[Requisitos del repositorio para publicar paquetes npm](23_FrontEnd%20Requisitos%20del%20repositorio%20para%20publicar%20paquetes%20npm.md)**
- Repositorios Artifactory del equipo creados

## 3. Alcance de funcionalidades[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

Este pipeline resuelve el caso de una librería o un monorepo de librerías que otros proyectos consumen como dependencia npm.

**No despliega a ningún servidor.** Su entregable es uno o varios paquetes publicados en Artifactory, listos para que un microfrontend o una aplicación los instale por versión.

El caso de uso típico es sustituir dependencias por ruta de disco:

```
```

```
```

| 1 | "@ds-superapp/tokens": "file:../ds-superapp-fr/packages/tokens" |
| --- | --- |

por dependencias versionadas:

```
```

```
```

| 1 | "@ds-superapp/tokens": "^0.1.0" |
| --- | --- |

Con eso, el proyecto consumidor deja de necesitar los repositorios hermanos clonados al lado para poder construirse.

Un solo pipeline, dos gestores de paquetes

El mismo pipeline atiende proyectos npm y proyectos pnpm. El gestor lo decide el `devops.properties` con `pckmgr` o `stages.build.type`, y los comandos salen siempre de `stages.<stage>.command`.

Los ejemplos de este documento usan pnpm, que es el caso más común en los monorepos. Para la variante npm, ver la sección 4.1 de **[Configuración DevOps properties — Librería npm](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)**.

## 4. Configuraciones previas[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

### 4.1. Repositorios Artifactory[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

Cada ambiente necesita dos repositorios npm, siguiendo la convención `<equipo>-npm-<ambiente>` y `<equipo>-npm-<ambiente>-local`:

- `[equipo]-npm-dev` / `[equipo]-npm-dev-local`
- `[equipo]-npm-cert` / `[equipo]-npm-cert-local`
- `[equipo]-npm-prod` / `[equipo]-npm-prod-local`

La creación la realiza el equipo AD

Los repositorios se solicitan a través del portal de servicio:
[Solicitudes AD — Artifactory](https://integratelperu.atlassian.net/servicedesk/customer/portal/1156/group/1699)

En la solicitud debe indicarse que la credencial de despliegue de Jenkins necesita permiso de **deploy** sobre los repositorios `-local`.

(((Captura del formulario del portal de servicio de AD con la categoria de Artifactory seleccionada, para que se vea donde entra la solicitud y que datos pide. Evita que los equipos escriban por otros canales)))

### 4.2. Archivo `cfg/devops.properties`[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

Ver **[Configuración DevOps properties — Librería npm](24_FrontEnd%20Configuraci%C3%B3n%20DevOps%20properties%20%E2%80%94%20Librer%C3%ADa%20npm.md)**.

## 5. Creación del job[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

El job se crea desde GenCLI. Selecciona:

| Parámetro | Valor |
| --- | --- |
| `TIPO` | `Frontend` |
| `TECNOLOGIA` | `NODE24` |
| `PERFIL` | `Library` |
| `REPOSITORIO` | URL del repositorio en Bitbucket |
| `NOMBRE` | Se autocompleta desde la URL |
| `KEY` | No aplica |

Dos ejes: tecnología y perfil

El catálogo de Frontend se organiza en dos parámetros encadenados. `TECNOLOGIA` es el runtime (`NODE24`, `NODE18`) y `PERFIL` el tipo de proyecto dentro de ese runtime. El par de los dos determina el pipeline que se genera.

| `TECNOLOGIA` | Perfiles |
| --- | --- |
| `NODE24` | `Web Azure`, `Web AWS`, `Library`, `Ecommerce` |
| `NODE18` | `Web Azure`, `Library`, `Ecommerce` |

`PERFIL` reacciona a `TECNOLOGIA`: al cambiar el runtime se recargan sus perfiles. El perfil web está desdoblado por nube porque de ello depende el formato de la credencial de despliegue, que es lo único que GenCLI no puede deducir.

El campo KEY no aplica a las librerías

`KEY` es la llave de despliegue y solo es obligatoria en el perfil `Web`. Al seleccionar `Library`, GenCLI lo indica en pantalla y no hay nada que completar: una librería se publica a Artifactory, no se despliega.

Esta versión de GenCLI corresponde a la HU **TIADIG-2752 — [AD] [DevOps] Actualización del GenCLI**.

(((Captura de la pantalla de parametros de GenCLI con el catalogo de dos ejes: TIPO=Frontend, TECNOLOGIA como desplegable con NODE24 / NODE18, y debajo el parametro PERFIL con Web / Library / Ecommerce y Library seleccionado, mostrando que el campo KEY indica que no aplica. Reemplaza a gencli-parametros.png, que es de la version anterior de un solo eje y dibujaba TECNOLOGIA como radio buttons)))

## 6. Ejecución del pipeline[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

### 6.1. Stages[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

| # | Stage | Qué hace |
| --- | --- | --- |
| 1 | Checkout | Descarga fuentes y resuelve la rama |
| 2 | SecretsSearch | Escaneo de secretos |
| 3 | Prepare | Deja el `.npmrc` de lectura y ejecuta `pnpm install` |
| 4 | CodeQuality | `pnpm test` y análisis SonarQube |
| 5 | Build | `pnpm -r build` |
| 6 | Publish | Deja el `.npmrc` de escritura y ejecuta `pnpm -r publish` |
| 7 | Promote Release | Solo en cert con nuevo gitflow |
| 8 | Promote Production | Solo en prod con nuevo gitflow |

![Stages del pipeline](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/aws/frontend/librerias/pipeline-lib-node24-pnpm/diagrama-stages.png)

(((Regenerar diagrama-stages.png: la secuencia de stages es correcta, pero el pie dice "TIPO PIPELINE: FRONTEND_MFE_LIB_NODE24", un tipo que no existe)))

### 6.2. Parámetros del job[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

**Development**

| Parámetro | Tipo | Uso |
| --- | --- | --- |
| `FEATURE_BRANCH` | Booleano | Construir desde una rama `feature/*` en vez de `develop` |
| `FEATURE_BRANCH_NAME` | Texto | Nombre de la rama, por ejemplo `feature/base` |

**Certification**

| Parámetro | Tipo | Uso |
| --- | --- | --- |
| `HOTFIX_BRANCH` | Booleano | Construir desde una rama `hotfix/*` |
| `HOTFIX_BRANCH_NAME` | Texto reactivo | Se muestra al marcar la casilla |

**Production**

| Parámetro | Tipo | Uso |
| --- | --- | --- |
| `RELEASE_BRANCH` | Texto | Rama de release, obligatorio |
| `replay` | Booleano | Redespliegue de lo ya construido |

Los parámetros aparecen tras la primera ejecución

Jenkins materializa los parámetros del pipeline **al terminar la primera corrida**. En un job recién creado, la pantalla "Build with Parameters" todavía muestra los valores iniciales. Ejecuta el job una vez y vuelve a abrirla.

![Build with Parameters](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/aws/frontend/librerias/pipeline-lib-node24-pnpm/build-with-parameters.png)

### 6.3. Quality gate[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

El análisis de SonarQube es **bloqueante**: si el proyecto no cumple los umbrales, el build falla.

La quality gate se asigna automáticamente según el equipo. Los equipos sin asignación explícita usan la gate por defecto de Frontend.

(((Captura de SonarQube con el resultado de la quality gate del proyecto, mostrando el estado Passed o Failed y las condiciones que se evaluaron. Es lo que el equipo tiene que mirar cuando el build falla en CodeQuality)))

Primera ejecución: `Project not found`

En el primer análisis verás en el log:

```
```

```
```

| 1 | {"errors":[{"msg":"Project '<nombre>' not found"}]} |
| --- | --- |

Es esperado: SonarQube crea el proyecto en el primer análisis exitoso. Se resuelve solo en la siguiente corrida y no detiene el pipeline.

## 7. Verificación[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

Tras una ejecución correcta:

1. El comando `pnpm -r publish` debe listar los paquetes publicados, no la raíz del monorepo.
2. Los paquetes deben aparecer en el repositorio `<equipo>-npm-<ambiente>-local` de Artifactory.

![Paquete publicado en Artifactory](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/aws/frontend/librerias/pipeline-lib-node24-pnpm/artifactory-paquete-publicado.png)

Un build verde no garantiza que se publicó

`pnpm publish` **salta en silencio** los paquetes marcados `private` y los que ya existan en esa versión. Si el log termina en verde pero Artifactory sigue vacío, revisa el campo `private` de cada `package.json` y la versión declarada.

## 8. Consumo desde otro proyecto[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

Una vez publicados, el proyecto consumidor cambia sus dependencias:

```
```

```
```

| 1 2 | - "@ds-superapp/tokens": "file:../ds-superapp-fr/packages/tokens" + "@ds-superapp/tokens": "^0.1.0" |
| --- | --- |

y regenera el lockfile:

```
```

```
```

| 1 2 | pnpm install git add package.json pnpm-lock.yaml |
| --- | --- |

Evita rangos sobre la versión 0.0.x

En semver, `^0.0.1` equivale a `>=0.0.1 <0.0.2`: solo esa versión exacta. Publica una versión como `0.1.0` y depende de `^0.1.0`, que sí abre a los parches posteriores.

## 9. Errores frecuentes[](25_Pipeline%20Librer%C3%ADa%20npm%20Node%2024.md)

| Mensaje | Causa | Solución |
| --- | --- | --- |
| `ERR_PNPM_OUTDATED_LOCKFILE` | `pnpm-lock.yaml` no coincide con `package.json` | Correr `pnpm install` en local y commitear el lockfile |
| `ERR_PNPM_LINKED_PKG_DIR_NOT_FOUND` | Un paquete publicado declara una dependencia `file:` | Cambiar a `workspace:*` en el origen, subir versión y republicar |
| `Project 'null' not found` | Falta `sonar.projectKey` en `cfg/sonar.properties` | Añadir la clave al archivo |
| Build verde, Artifactory vacío | Paquetes `private: true` o versión ya publicada | Revisar `private` y subir versión |
| `403` al publicar | La credencial no tiene permiso de deploy sobre el repositorio `-local` | Solicitarlo al equipo AD por el portal de servicio |
