---
title: "Pipeline despliegue de APIS en APIM"
module: "CoE Devops"
source_html: "74.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline despliegue de APIS en APIM[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Fecha: 03-05-2022 15:55

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de APIM. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline de APIM para sus proyectos de API.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 2.0 | 02/10/2022 | Versión Actualizada | Alex Paredes |
| 1.0 | 02/05/2022 | Versión inicial | Alex Paredes |
| ​ |  |  |  |
| # **Contenido** |  |  |  |
| - **Introducción** |  |  |  |
| - **Requisitos Esenciales** |  |  |  |
| - **Alcance** |  |  |  |
| - **Limitaciones** |  |  |  |
| - **Estructura Del Proyecto** |  |  |  |
| - **TDP-CLI para el arquetipo base del proyecto** |  |  |  |
| - **Importando una nueva API desde Azure API Management** |  |  |  |
| - **Exportando políticas de una API nueva desde Azure API Management** |  |  |  |
| - **Publicar los archivos en el repositorio de Bitbucket** |  |  |  |
| - **Prefijos de Archivos y directorios** |  |  |  |
| - **Configuración de las propiedades del archivo OAS** |  |  |  |
| - **Configuración de Secretos** |  |  |  |
| - **Configuración de Productos** |  |  |  |
| - **Configuración de CORS** |  |  |  |
| - **Configuración de la versión del proyecto (API)** |  |  |  |
| - **Flujo de trabajo Gitflow** |  |  |  |
| - **Funcionamiento** |  |  |  |
| - **Ramas de características(feature)** |  |  |  |
| - **Ramas de publicaciones(release)** |  |  |  |
| - **Recomendaciones para limpieza de ramas** |  |  |  |
| - **Ejecución del Pipeline de APIM** |  |  |  |
| - **Ejecución en el ambiente de desarrollo** |  |  |  |
| - **Ejecución en el ambiente de certificación** |  |  |  |
| - **Ejecución en el ambiente de producción** |  |  |  |

# **Introducción**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/005.png)

*Figura 1 - Flujo CI/CD APIM*

Pipeline APIM es un activo de **DevOps** que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps.

Con la siguiente integración se puede entregar despliegues de API continuamente a través de la automatización con **Azure API Management**.

En este documento se describe el proceso de configuración y ejecución del Pipeline de APIM para que pueda interactuar con el repositorio de Bitbucket de su proyecto. Adicionalmente se describe el **flujo de trabajo** que se utiliza para gestionar las ramas del repositorio de Git.

# **Requisitos Esenciales**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

- Acceso al repositorio de Bitbucket
- Acceso a la herramienta Jenkins
- Herramienta TDP-CLI de línea de comandos
- Opcionales:

  - **Si utiliza secretos con valores sensibles**, primero debe crearlos utilizando el pipeline de creación de secretos **APIM Secrets** de Jenkins.
  - **Si utiliza productos**, primero debe crearlos utilizando el pipeline de creación de productos **APIM Products** de Jenkins.

# **Alcance**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

- El pipeline de APIM realiza la publicación de un proyecto de API desde el código fuente de un repositorio de git.
- Gestiona automáticamente la creación de las ramas y etiquetado para las etapas de certificación y producción.

# **Limitaciones**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

- Solo se soporta proyectos nuevos o proyectos que sigan el lineamiento de la nomenclatura del nombre de API y se adapten a la estructura de repositorio requerida.
- El pipeline de APIM no crea productos, por lo que es necesario haberlo creado previamente.
- La creación y actualización de secretos solo se recomienda para valores no sensibles.

# **Estructura Del Proyecto**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

La estructura de directorios y archivos es requisito obligatorio para permitir la integración con el Pipeline de APIM. A continuación, se detalla el uso de la herramienta de generación de arquetipos y una explicación de cada directorio y archivo generado.

## **TDP-CLI para el arquetipo base del proyecto**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

La estructura se crea utilizando la herramienta de línea de comandos **[TDPCLI](https://ad-tdp.azurewebsites.net/lineamientos/integracion/tdp-cli)** que permite agilizar la generación de los arquetipos base para los proyectos de desarrollo de AD. Utilizando el comando **tdp api** *(Creación de un arquetipo de devops para apis.)*

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/006.png)

*Figura 2 - TDPCLI*

El arquetipo base generado por la herramienta **TDP-CLI** nos crea la siguiente estructura de archivos y directorios que permite integrarse fácilmente con el pipeline de APIM.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/007.png)

*Figura 3 - Estructura base de archivos*

## **Importando una nueva API desde Azure API Management**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Los siguientes pasos son para APIs que ya se encuentran desplegadas y desean integrarse con el pipeline de APIM.

Ingresar el servicio de Azure API Management y buscar el API que desea exportar.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/008.png)

*Figura 4 - Exportar un API desde Azure API Management*

En la siguiente ventana elegir el cuadro que dice **OpenAPI v3 (YAML),** se generará un archivo descargable que puede guardarlo en su dispositivo local.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/009.png)

*Figura 5 - Tipos de archivos para exportar*

Una vez que el archivo ya se encuentra descargado tiene que ubicarlo en la carpeta **contract**.** Previo al paso anterior es importante realizar el cambio de nombre del archivo de OpenAPI siguiendo la nomenclatura de los lineamientos de integración y añadiendo el prefijo **OAS**, por ejemplo **OAS-api-ne-enterprise-demodevops-oc.yml.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/010.png)

*Figura 6 - Ubicar el archivo de OpenAPI*

## **Exportando políticas de una API nueva desde Azure API Management**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Para exportar las políticas el proceso también es manual y deberá hacerse para cada operación de su API, siguiendo los lineamientos de nombres de archivos que se explica más adelante en la sección de **Prefijos de Archivos y directorios.**

El primer paso es exportar las políticas que afectan a todas las operaciones del API. Podemos acceder al contenido de la siguiente manera.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/004.png)

*Figura 7 - Exportación de AllOperations.xml*

Copiamos todo el contenido del cuadro que se muestra en la imagen y lo guardamos en la carpeta **policies** con el nombre de **Policy-allOperations.xml.**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/003.png)

*Figura 8 - Ubicación de los archivos policies*

El proceso se repite, pero esta vez para cada operación que tenga definido al menos una política. La asociación de nombres de archivos y operaciones se explica mas adelante en sección de **Prefijos de Archivos y directorios** en la figura 12.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/002.png)

*Figura 9 - Exportación de políticas por operación*

## **Publicar los archivos en el repositorio de Bitbucket**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Cuando ha finalizado los cambios necesarios en el arquetipo base tiene que crear un repositorio en Bitbucket y publicar los archivos en la rama principal(**main**) además de etiquetar el primer commit de la rama principal con una versión inicial, por ejemplo: **1.0**.**0**

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/011.png)

*Figura 10 -Etiquetado en el primer commit de la rama principal*

A continuación, crear una nueva rama con el nombre **develop** a partir de la rama principal para heredar toda la estructura base del proyecto e iniciar con el desarrollo de las características.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/012.png)

*Figura 11 - Rama develop ramificada desde la rama principal*

## **Prefijos de Archivos y directorios**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Como se puede observar en la **figura 3**, los nombres de los archivos y directorios tienen prefijos que son obligatorios para la integración con el pipeline de APIM.

- **Prefijo para los nombres de directorios:**
- **v1:** es el nombre del** directorio donde se ubican los archivos de la versión 1.x.x del API. El nombre del directorio tiene como prefijo la letra “v” seguido de la versión Mayor. Más adelante se detalla como realizar la configuración del versionado del API.
- **contract:** en este directorio** se almacena el archivo de especificación de OpenAPI.
- **policies:** aquí se ubican los archivos que definen las políticas para las operaciones del API.
- **Prefijos para los nombres de archivos:**
- **OAS:** se utiliza como prefijo para los archivos OpenAPI Specification, seguido del nombre del API definido en los lineamientos de integración.
- **Policy:** se utiliza como prefijo para los archivos donde se definen políticas que afectan a todas las operaciones o también para políticas que están asociadas a una operación en particular. El contenido de estos archivos no puede estar vacíos o de lo contrario el pipeline fallará al intentar asociar una política vacía con el API. En el arquetipo base que genera la herramienta **tdpcli** tenemos 2 políticas que podemos utilizar de ejemplo.

  - **Policy-allOperations.xml:** se usa este archivo para definir las políticas que afectan a todas las operaciones del API.
  - **Policy-retrieveDevices.xml:** el nombre de este archivo está compuesto por el prefijo “Policy-” seguido del id de la operación con el cual se quiere asociar.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/013.png)

*Figura 12 - Asociación de políticas especificas*

## **Configuración de las propiedades del archivo OAS**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Es un requisito indispensable que todos los archivos de tipo OAS definan en su contenido la propiedad “**x-devops-properties**” como parte de la configuración e identificación de esta para permitir una correcta integración con el pipeline de APIM.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/014.png)

*Figura 13 - Configuración x-devops-properties*

- **Descripción de las propiedades x-devops-properties:**

  - **apiType:** en esta propiedad se especifica el tipo al que corresponde el API. Por Ejemplo, para tipo “negocio” su equivalente para ingresar en este campo seria: “ne”.
  - **apiDomain:** el id del dominio con el cual se va a asociar el API.  El dominio también es conocido como producto en el servicio de Azure API Management.
  - **apiName:** es el nombre que se va a asignar al API para identificarlo en el servicio de Azure API Management y también para identificar el versionset al cual corresponde.
  - **apiPlatform:** esta propiedad representa el prefijo de la plataforma en la cual se está realizando el despliegue, por ejemplo “oc” para el ambiente cloud.

## **Configuración de Secretos**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Los secretos se definen en el archivo **cfg/devops.properties** en la etapa de **“apimpolicy”** usando la opción de **“secrets”**.  Un secreto es equivalente a los **Named Values** del servicio Azure API Management. Los secretos se definen utilizando un nombre de **clave** seguido del **valor** y opcionalmente el **tipo** de secreto.

**Consideraciones sobre el uso y creación de secretos:**

- **Los secretos se crean o actualizan en cada ejecución** por cada ambiente en el que se ejecute.
- Los secretos que tengan **valores sensibles** se deben crear previamente en el portal de **Azure API Management** y asociarlo en la definición en sus políticas de API.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/015.png)

*Figura 14- Configuración de secretos*

## **Configuración de Productos**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Así mismo los productos se definen en el archivo **cfg/devops.properties** en la etapa de “**apimimport**” utilizando como opción “**products**”. Los valores que se enumeran en la opción de productos representan al **ID del producto**, para especificar varios id de productos se utiliza el separador de coma (,).

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/017.png)

*Figura 15 - Configuración de productos*

## **Configuración de CORS**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

La configuración de CORS permite definir los distintos orígenes que están habilitados para realizar solicitudes a contenido restringido. La configuración se define en el archivo **cfg/devops.properties** en la etapa de “**apimpolicy**” usando la opción “**cors.origin**” y enumerados de forma ascendente empezando por el número 0. Debe tener en cuenta que para que esta configuración pueda aplicarse necesita tener habilitado la política de control de acceso (CORS) y además debe permitir todos los orígenes de la siguiente forma <origin>*</origin>

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/019.png)

*Figura 16- Configuración de control de acceso*

# **Configuración de la versión del proyecto (API)**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

El archivo **src/main.yml** es el responsable de definir la siguiente versión que será publicada en el servicio de Azure API Management. La propiedad **versión** es el numero con el cual se va a etiquetar la publicación una vez que pase a la rama principal. Además, también hace referencia a la carpeta desde donde se van a obtener las fuentes para la publicación. Por ejemplo, la versión mayor de **1.3.0** es “**1**” y hace referencia al directorio **src/v1** del proyecto.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/021.png)

*Figura 17 - Configuración de versión de API*

# **Flujo de trabajo Gitflow**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Gitflow es un modelo de creación de ramas de Git en el que se utilizan varias ramas para separar el desarrollo de características y la rama principal de publicación.  Gitflow es recomendado para utilizarse en proyectos que tienen un ciclo de publicación programado, así también como una buena práctica recomendada por DevOps.

## **Funcionamiento**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

El lugar de tener una única rama principal(**main**), este flujo de trabajo utiliza 2 ramas para registrar el historial de cambios del proyecto. La rama principal es la rama oficial que contiene los cambios estables y la rama **develop** o desarrollo sirve como rama de integración de las distintas características(**feature**) que se van acumulando durante el ciclo de vida del proyecto.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/023.png)

*Figura 18 - Funcionamiento Gitflow*

## **Ramas de características(feature)**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Toda nueva característica debe residir en su propia rama con una nomenclatura que pueda identificar el tipo y nombre de la característica.

Las ramas **feature** siempre tienen que ramificarse desde la rama **develop** y cuando la característica ya está terminada, se vuelve a fusionar en la rama **develop** creando un nuevo **pull request** en la plataforma de Bitbucket y notificando al responsable para que pueda aprobar la solicitud. Sin embargo, el flujo de trabajo de Gitflow no termina aquí.

Tenga en cuenta que las ramas **feature** nunca deben de interactuar con la rama principal(**main**) y la nomenclatura recomendada para nombrar una rama es, por ejemplo: **feature/**nombre-característica.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/024.png)

*Figura 19 – Ramas de características(feature)*

## **Ramas de publicaciones(release)**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

**El siguiente proceso de publicación es realizado automáticamente por el pipeline de APIM y en esta sección se describe el proceso para fines de entendimiento.**

Cuando la rama **develop** haya adquirido suficientes características para realizar una publicación (o se acerque una fecha de publicación predeterminada), se debe crear una nueva rama **release** a partir de la rama **develop.**

Al crear esta rama, se inicia el ciclo de certificación, por lo que no pueden añadirse nuevas características una vez pasado este punto (en esta rama solo deben producirse las soluciones de errores, generación de documentación y otras tareas orientadas a la publicación).

Cuando la rama **release** pasó el ciclo de certificación y está lista para un nuevo lanzamiento, se debe fusionar en la rama principal(**main**) y etiquetar con un numero de versión que se encuentra en el archivo **src/main.yml** del proyecto. Además, debería volver a fusionarse en la rama **develop** (este proceso es manual y depende del responsable realizar dicha fusión).

La nomenclatura recomendada para nombrar una rama **release** es, por ejemplo: **release/**1.0.0-rc.1+commitHash

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/025.png)

*Figura 20 - Ramas de publicación (release)*

## **Recomendaciones para limpieza de ramas**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

Es posible que pasado el tiempo se acumule en el repositorio muchas ramas que ya no tienen la necesidad de seguir existiendo. Para mantener un repositorio limpio y ordenado es importante que el responsable de realizar el **pull request** de la rama **feature** marque la casilla de “**Delete branch**”. Esta acción eliminará la rama automáticamente una vez que sus cambios pasen a pertenecer a la rama **develop**.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/031.png)

*Figura 21 - Eliminar ramas feature*

Además de las ramas de tipo **feature**, también es recomendable que un responsable pueda eliminar aquellas ramas de tipo **release** que no consiguieron llegar a la rama principal o no consiguieron pasar de la etapa de certificación.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/032.png)

*Figura 22 - Eliminar ramas feature*

# **Ejecución del Pipeline de APIM**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

El pipeline de APIM se encuentra en Jenkins y está distribuido en 3 ambientes, la ubicación por cada ambiente es la misma, por ejemplo: **<mesa>_<ambiente>/ApiGovernance/ApiDeployment.** El pipeline tiene un comportamiento distinto por cada ambiente y también el formulario varía entre cada uno de ellos. A continuación, se describe los parámetros y comportamiento por cada ambiente de ejecución.

## **Ejecución en el ambiente de desarrollo**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

El pipeline del ambiente de desarrollo por defecto realiza el despliegue del API y sus políticas en el servicio Azure API Management desde la rama **develop**. Además, también permite realizar un despliegue desde una rama **feature** para probar características de forma independiente.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/026.png)

*Figura 23 – Formulario del pipeline de desarrollo*

**Descripción de los parámetros del pipeline del ambiente de desarrollo:**

- GIT URL **(requerido)**:  La dirección url del repositorio de Bitbucket del proyecto de API. Por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git)
- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM.
- FEATURE BRANCH **(opcional):** Casilla de verificación opcional para despliegues que se quieran realizar desde una rama **feature.**
- FEATURE BRANCH NAME **(opcional):** En caso de que la casilla de verificación de FEATURE BRANCH esté activada el campo se convierte en **requerido** y aquí debe de especificarse el nombre de la rama **feature**.

## **Ejecución en el ambiente de certificación**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/027.png)

*Figura 24 - Formulario del pipeline de certificación*

**Los parámetros requeridos para la ejecución son:**

- GIT URL **(requerido)**:  La dirección url del repositorio de Bitbucket del proyecto de API. Por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git)
- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM.

El pipeline realiza 2 tareas importantes en su ejecución.

- **En la primera tarea** automatiza el flujo de trabajo de **Gitflow** creando una rama **release** candidata para producción a partir de la rama de desarrollo(**develop**) y lo etiqueta con una marca de tiempo para diferenciar de otras publicaciones que tengan la misma versión. Al terminar la primera tarea nos mostrará información relacionada al flujo de trabajo como se muestra en la siguiente imagen.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/028.png)

*Figura 25 - Log de salida del pipeline de Jenkins*

**La información de salida del pipeline muestra:**

- **Repository URL:** la dirección url del repositorio de origen.
- **Api Version:**  la versión candidata para producción.
- **Git Release Branch:** el nombre de la rama **release** que se ha publicado.
- **Git Release Tag:** el tag con la información de marca de tiempo.

*En este punto es importante que el responsable copie el nombre de la rama **release** (Git Release Branch) lo guarde localmente en un archivo con el nombre “**release.txt**” y lo adjunte al **CRQ** de **Remedy**. Porque luego se deberá utilizar como parámetro para ejecutar el pipeline del ambiente de producción.*

- En la segunda tarea el pipeline realiza el despliegue del API y sus políticas en Azure API Management para el proceso de certificación.

## **Ejecución en el ambiente de producción**[](74_Pipeline%20despliegue%20de%20APIS%20en%20APIM.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/029.png)

*Figura 26 - Formulario del ambiente de producción*

**Los parámetros requeridos para este ambiente son:**

- GIT URL **(requerido)**:  La dirección url del repositorio de Bitbucket del proyecto de API. Por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git)
- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM.
- RELEASE BRANCH **(requerido):** *El nombre de este campo se obtiene desde el **CRQ** publicado por el responsable en la etapa de certificación en **Remedy**. Por ejemplo: **release/1.1.0-rc.1+abc.***

El pipeline ambiente de producción se comporta de forma similar al pipeline de certificación. También cuenta con 2 tareas muy importantes.

- **En la primera tarea** automatiza el flujo de trabajo de **Gitflow** publicando en la rama principal(**main**) los cambios de la rama **release** que esté lista para llevar a producción. Por ejemplo, si se quiere llevar a producción la rama **1.2.3-rc.2+ d6c7c0a** nos mostrará la siguiente información en log de ejecución del pipeline.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/pipeline-deploy-apim/030.png)

*Figura 27 - Salida del pipeline de producción*

**Descripción del log de ejecución:**

- **Repository URL:** muestra la dirección url del repositorio de origen.
- **Api Version:** la versión que fue publicada en la rama principal del repositorio.
- **Git Release Branch:** la rama certificada que se publicará en el ambiente de producción del servicio de Azure API Management.
- **Git Release Tag:** el tag correspondiente a la rama **release** que se puede usar para obtener información adicional en caso de documentación o seguimiento.

**En la última tarea** realiza el despliegue del API y sus políticas en el servicio de Azure API Management en el ambiente de producción.
