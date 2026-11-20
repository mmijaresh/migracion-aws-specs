---
title: "Pipeline de despliegue y rollback de Dito"
module: "CoE Devops"
source_html: "A01.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline de despliegue y rollback de Dito[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

## Introducción[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

El siguiente contenido tiene como objetivo explicar el paso a paso del despliegue y rollback de una aplicación nativa Android, pudiendo comprender los pasos que se realiza al desplegar un cambio y rollback, asi como debe registrarse correctamente en la ficha GDC.

---

## Despliegue de pipeline APP Nativo[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

El despliegue de un app nativo consta en 5 etapas que varian de acuerdo al ambiente donde nos encontremos o carpeta de Jenkins.

### Desarrollo / Certificación[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

Etapa 1 - Checkout: Se clona el repositorio de Bitbucket de la aplicacion nativa desde la rama *develop* o rama *feature/** como parametro en desarrollo o *hotfix/** en certificación como parametro.

Etapa 2 - Build:

1. 

Carga de propiedades del proyecto  

Se leen parámetros desde devops.properties y gradle.properties:

buildType = release (inicialmente).

fileExtension = apk (formato de archivo para APK).

type = android_native_v2.

assemblyFlavor = prodPlay.
2. Configuración del build

Se establece el modo de compilación en Debug  (aunque inicialmente se cargó release).

buildType final: Debug.

Versión del proyecto: FE-Simple 1.5.0.14 .

Tipo de proyecto: projectType = app.

Extensión del archivo de salida: APK  (fileExtension = apk).

2. 

Preparación del entorno  

Se ajusta el script gradlew para sistemas Unix (dos2unix).

  Se otorgan permisos de ejecución al script: chmod +x ./gradlew.

3. 

Búsqueda de configuración de firma  

Se busca la configuración de firma (signingConfigs) en build.gradle, utilizando variables de entorno como KEYSTORE_PWD y KEYSTORE_ALIAS.

4. 

Lectura de archivos de configuración  

Se procesa el archivo app/build.gradle.kts (configuración de Gradle en Kotlin).

5. 

Ejecución del build  

Se limpia cualquier build previo con ./gradlew clean.

  Se compila y empaqueta la aplicación en un APK  usando el comando:  

```
```

```
```

| 1 | ./gradlew :app:assembleProdPlayDebug --stacktrace |
| --- | --- |

Etapa 3 - Publish:

1. 

Configuración de Artifactory  

Se obtiene el servidor de Artifactory desde la configuración de Jenkins:
  ArtifactorySecure.

  Se define el tipo de artefacto como APK  (fileExtension: apk).

2. 

Preparación del artefacto  

Se especifica la variante de compilación:

Flavor : prodPlay.

Build Type : debug.

Se nombra el archivo del artefacto: Como por ejemplo ProdPlayDebug-FE-Simple-1.5.0.19-125.apk

3. 

Publicación en Artifactory  

Se establece el repositorio a publicar: Como por ejemplo berserkers-mobile-qan-local.

Se define la ruta de publicación: telefonica/(nombre_de_aplicacion)/(nombre_del_artefacto).apk.

Se envía el artefacto usando cURL  con autenticación básica:

```
```

```
```

| 1 | curl -X PUT -H "Authorization: Basic YWRtaW46U2FsdGVkX1..." -T ProdPlayDebug-FE-Simple-1.5.0.19-125.apk https://[url-de-artifactory]/ProdPlayDebug-FE-Simple-1.5.0.19-125.apk |
| --- | --- |

Etapa 4 - Promote release: 

Se generá una rama release y un releas tag a partir del ultimo commit que tenemos en la rama develop o hotfix (si es que se indico como parametro). Para asegurar la integridad del release branch se realiza un git merge --no-ff para simular el merge con master o main.

### Producción[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

Etapa 1 - Checkout: Se clona el repositorio de Bitbucket de la aplicacion nativa desde la rama release que se indico como parametro **RELEASE_BRANCH**

Etapa 2 - Build:

1. 

Carga de propiedades del proyecto

Se leen las propiedades desde devops.properties y gradle.properties para configurar parámetros como:

type = android_native_v2

buildType = release

projectType = app

fileExtension = aab (formato de archivo para AndroiApp Bundle)

assemblyFlavor = prodPlay (variante de compilación).

2. 

Configuración inicial del build

Se establece el modo de compilación en Release  y se confirma la versión del proyecto.

3. 

Preparación del entorno

Se ajusta el script gradlew para su ejecución en sistemas Unix (dos2unix) y se otorgan permisos de ejecución.

4. 

Búsqueda de configuración de firma

Se busca la configuración de firma (signingConfigs) en el archivo build.gradle, utilizando variables de entorno como KEYSTORE_PWD y KEYSTORE_ALIAS para firmar la aplicación.

5. 

Lectura de archivos de configuración

Se procesa el archivo app/build.gradle.kts (configuración de Gradle en Kotlin) para aplicar ajustes específicos del proyecto.

6. 

Ejecución del build

Se limpia cualquier build previo con ./gradlew clean.

  Se compila y empaqueta la aplicación en un Android App Bundle (AAB)  usando el comando:  

```
```

```
```

| 1 | ./gradlew :app:bundleProdPlayRelease --stacktrace --SigningConfig=release |
| --- | --- |

El proceso finaliza exitosamente generando el archivo .aab listo para publicación.

Etapa 3 - Promote Production:

Se promueve los cambios de producción en el repositorio de Bitbucket, se efecturará el cambio tomando como base la rama release y luego se unirá con la rama de master o main y creará el tag con la versión que se indica.

## Rollback de pipeline APP Nativo[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

El rollback de un app nativo consta de 2 etapas o stages en Jenkins, los cuales tendran como objetivo común revertir los cambios a nivel de fuente Git.

Etapa 1 - Prepare:

Se realiza un clonación del repositorio de Bitbucket que se indico como parametro **GIT URL**

Etapa 2 - Rollback:

Se realiza la reversion a nivel de fuente usando el comando de git reset --hard a la version de tag **TAG** que se coloco y luego se publican estos cambios en el repositorio de Bitbucket **GIT URL**.

Una vez finalizado el rollback a nivel de fuentes es necesario desplegar el cambio del APP con una nueva version a subir en play store y homologar a nivel de git con la rama principal (master o main). Para lograr ello es necesario hacer un redespliegue en producción usando el [Pipeline de despliegue de app nativo](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

## Ficha de gestión de cambio (GDC) APP Nativo[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

Para realizar la gestión de un cambio en el APP Nativo debemos especificar correctamente las rutas de pipeline de despliegue y rollback respectivamente:

### Despliegue[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

RUTA PIPELINE → Es el enlace de Jenkins donde se encuentra el pipeline de APP Nativo que queremos desplegar.

RELEASE BRANCH → Es la rama relase que se generó en el OUTPUT del pipeline de certificación.

REPLAY → Es la ejecución nuevamente del cambio desde la rama master o main.

### Rollback[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

RUTA PIPELINE → Es el enlace de Jenkins donde se encuentra el pipeline de rollback que queremos desplegar, para una aplicación nativa será el pipeline Rollback-generic.

GIT URL → Es el enlace del repositorio de Bitbucket de la aplicacion nativa, siempre debe terminar con un **.git**.

TAG → Es el tag de Git que existe en el repositorio de Bitbucket (GIT URL) al cual queremos regresar o revertir.

DELETE → Colocar NO dado que no aplica por no ser ni un microservicio ni azure function.

### Ejemplo de ficha GDC con despliegue y rollback[](A01_Pipeline%20de%20despliegue%20y%20rollback%20de%20Dito.md)

![alt text](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/assets/guideline/pipelines/gdc-pipeline-app-native.png)

[Ficha Ágil GDC v11](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/guideline/pipelines-ci-cd/playstore/assets/guideline/pipelines/devopsManualFichaAgilv3.11.xlsx) o descargarlo desde el siguiente enlace: [https://telefonicaperu.atlassian.net/wiki/spaces/DEV/pages/2541223947/Ficha+gil+DevOps](https://telefonicaperu.atlassian.net/wiki/spaces/DEV/pages/2541223947/Ficha+gil+DevOps)
