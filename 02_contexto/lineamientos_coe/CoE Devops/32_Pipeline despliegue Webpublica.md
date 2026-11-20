---
title: "Pipeline despliegue Webpublica"
module: "CoE Devops"
source_html: "32.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline despliegue Webpublica[](32_Pipeline%20despliegue%20Webpublica.md)

Fecha: 20-08-2024 13:47

El propósito de este documento es guiar en el proceso de ejecución de los diferentes pipelines para WebPublica que se tienen en los flujos de DevOps. Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones, equipo de testing y demás personal técnico que necesite realizar una ejecución de un pipeline de WebPublica.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](32_Pipeline%20despliegue%20Webpublica.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 20/08/2024 | Versión inicial | Daniel Márquez |
| ​ |  |  |  |

**Alcance**
- El pipeline de WebPublica realiza la publicación de un proyecto de Wordpress desde el código fuente de un repositorio de git.
- Gestiona automáticamente la creación de las ramas y etiquetado para las etapas de certificación y producción.

# **1. Requisitos**[](32_Pipeline%20despliegue%20Webpublica.md)

- Accesos a bitbucket para la actualización de fuentes 
- Accesos a la Heramienta Devops: Jenkins
- Cumplir con la estructura.

# **2. Configuraciones previas**[](32_Pipeline%20despliegue%20Webpublica.md)

#### Estructura de Carpetas[](32_Pipeline%20despliegue%20Webpublica.md)

Antes de poder crear un pipeline o ejecutarlo, se debe realizar la configuración del repositorio, en el cual debe tener:​
- **Carpeta cfg**: Dentro de esta carpeta debe de existir el archivo 'devops.properties' en el cual reposan las configuraciones necesarias para la ejecución del pipeline. ​
- **Carpeta wp**: Adicionalmente se requiere tener todos los archivos que van a ser cargados en el blob storage dentro de una carpeta llamada 'wp'.​
- **Archivo VERSION**: Dentro de este archivo solo debe tener el numero de la versión de la aplicación para un mejor control de fuentes.​

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/estructura-carpeta-repo.png)

#### Devops Properties[](32_Pipeline%20despliegue%20Webpublica.md)

El repositorio dentro de la carpeta de cfg debe existir el archivo devops.properties, el cual debe tener lo siguiente:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/devops-properties.png)

1. 

Variables para indicar cuales son los stages que se van a ejecutar en el pipeline.​

2. 

Variables de la etapa del Delivery del pipeline, acá se definen:​
    - **Tipo de Delivery**: En este caso, es un blob de webpublica (blob_wp).​
    - **Fuente del Delivery**: Indica la carpeta que va a desplegarse en blob storage, en este caso es la carpeta 'wp'.​
    - **Container del Delivery**: Indica el contenedor del blob storage donde se desplegará la fuente, en este caso el contenido de la carpeta 'wp' se cargará en el container 'web-publica'.​
    - **Blob Storage del Delivery**: Indica el nombre del storage donde se va a realizar la carga del código. ​
    En caso de que la carga de la aplicación se deba realizar en varios blobs storages, debe anotarse separados por comas, como en el ejemplo: 'dev.stages.delivery.blobstorage'​

​Una plantilla del devops properties seria la siguiente: 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 | dev.flow=delivery cert.flow=delivery prod.flow=delivery  #DESARROLLO  # Delivery dev.stages.delivery.type=blob_wp dev.stages.delivery.source=wp dev.stages.delivery.container=web-publica dev.stages.delivery.blobstorage=scappdev1,scappdev2,scappdev3  #####################################  #CERTIFICACION  # Delivery cert.stages.delivery.type=blob_wp cert.stages.delivery.source=wp cert.stages.delivery.container=blob-wp cert.stages.delivery.blobstorage=scappcert  #####################################  #Production  # Delivery prod.stages.delivery.type=blob_wp prod.stages.delivery.source=wp prod.stages.delivery.container=blob-wp prod.stages.delivery.blobstorage=scappprod |
| --- | --- |

# **3. Pipeline de WebPublica - Desarrollo**[](32_Pipeline%20despliegue%20Webpublica.md)

Para ubicar  el pipeline de Desarrollo desde Jenkins, debe dirigirse a la carpeta del Team, en este caso "WebPublica" e ingresar en la carpeta de Dev, alli buscar el pipeline creado previamente con el Gencli.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/pipeline-dev.png)

Si se desea ejecutar el pipeline desde una rama feature en específico se debe marcar la opción "FEATURE_BRANCH" o en caso de seleccionarse esta opción, se ejecutará por defecto desde la rama develop.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/ejecutar-desarrollo.png)

# **4. Pipeline de WebPublica - Certificacion**[](32_Pipeline%20despliegue%20Webpublica.md)

Para ubicar  el pipeline de Certificacion desde Jenkins, debe dirigirse a la carpeta del Team, en este caso "WebPublica" e ingresar en la carpeta de Cert, alli buscar el pipeline creado previamente con el Gencli.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/pipeline-cert.png)

Si se desea ejecutar el pipeline desde una rama hotfix en específico se debe marcar la opción "HOTFIX_BRANCH" en caso de no seleccionar ninguna rama, se ejecutará por defecto desde la rama develop.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/ejecutar-cert.png)

Una vez se ejecute este pipeline, se realizará una nueva rama en el repositorio con esta versión, la cual se utilizará para realizar el pase a producción.​

​En los logs del pipeline, podemos visualizar el siguiente indicando:​
- Número de Versión​
- Rama release​
- Tag del release​

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/output-cert.png)

# **5. Pipeline de WebPublica - Produccion**[](32_Pipeline%20despliegue%20Webpublica.md)

Para ubicar  el pipeline de Produccion desde Jenkins, debe dirigirse a la carpeta del Team, en este caso "WebPublica" e ingresar en la carpeta de Prod, alli buscar el pipeline creado previamente con el Gencli.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/pipeline-prod.png)

Para la ejecución se debe de realizar lo siguiente:​
- Hacer click en Build with Parameter.​
- Ingresar la rama release, si no se especifica el pipeline fallará. La rama release se genera con la ejecucion del pipeline de Cert.​
- Hacer click en el botón de Ejecutar.​

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/frontend/pipeline-deploy-webpublica/ejecutar-prod.png)
