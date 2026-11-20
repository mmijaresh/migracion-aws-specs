---
title: "Rollback API Deployment"
module: "CoE Devops"
source_html: "73html.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Rollback API Deployment[](73html_Rollback%20API%20Deployment.md)

Fecha: 13-06-2022 18:58

El siguiente documento tiene como propósito guiar al lector en la utilización del Pipeline de rollback de APIM. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de utilizar el Pipeline de rollback de APIM para revertir los despliegues de sus API.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](73html_Rollback%20API%20Deployment.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|2.0|2/10/2022|Versión inicial|Arquitectura|
|1.0|6/05/2022|Versión inicial|Arquitectura|
​

### # 1. Propósito[](73html_Rollback%20API%20Deployment.md)

Para garantizar un proceso de DevOps con la continuidad y calidad esperada, se establece el proceso de rollback para los despliegues en el Azure  Apimangment.

Para poder realizar este proceso es necesario que se utilice la estructura estandar de repositorio de gobierno de apis

El job de rollback de Apis necesita una seria de parámetros necesarios para su ejecución, mostrados en este documento

# Introducción[](73html_Rollback%20API%20Deployment.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/005.png)

*Figura 1 - Flujo CI/CD Rollback*

Pipeline de Rollback APIM es un activo de DevOps que pretende agilizar el ciclo de vida del desarrollo de los proyectos de tipo API, coordinando la mesa de integración y el equipo de DevOps.

Con el siguiente activo se puede aplicar una estrategia de reversión que consiste en degradar la versión actual del servicio. Esto generalmente sucede debido a fallas que son tan importantes que la versión actual no puede seguir funcionando.

En este documento se describe los pasos a seguir configurar y ejecutar el pipeline de Rollback de APIM

# Alcance[](73html_Rollback%20API%20Deployment.md)

- El pipeline solo realiza rollback a proyectos publicados desde el pipeline de APIM.
- El pipeline realiza rollback a nivel de fuentes en la rama principal(main) de Bitbucket.
- El pipeline publica la versión que se especifica en el parámetro tag version.

# Limitaciones[](73html_Rollback%20API%20Deployment.md)

- Solo se soporta proyectos de API que tengan la estructura del proyecto recomendada.

# Requisitos[](73html_Rollback%20API%20Deployment.md)

- URL del repositorio de Bitbucket del proyecto de API.
- Permisos para ejecutar el pipeline de rollback.
- Tag de la versión hacia donde se quiere retroceder.

**Configuraciones a nivel de Bitbucket:**
* solicitar al LT que se active la opción "Allow rewriting branch history" en la sección Branch permission, siguiendo los siguientes pasos
* Primer paso:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/pagina1.png)

- Segundo paso:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/paso2.png)

- Tercer paso: ( Configurar como se muestra la siguiente imagen)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/paso3.png)

## Ejecución del Pipeline de Rollback APIM[](73html_Rollback%20API%20Deployment.md)

El pipeline de Rollback APIM se encuentra en Jenkins en la sección de Plataforma en el entorno de producción, la ubicación es [https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/rollback_ApiDeployment/](https://devopstdp.eastus2.cloudapp.azure.com/job/platform_prod/job/rollback_ApiDeployment/)

El pipeline está compuesto por 3 etapas en su ejecución. En la primera etapa realiza la reversión del código fuente de su proyecto en la rama principal(**main**) hasta el tag versión especificado como parámetro de entrada.

En la segunda etapa realiza el despliegue de la versión anterior del proyecto de API en la Azure API Management. Y en la última etapa publica y asocia las políticas que corresponden a la versión desplegada.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/apim/rollback-api-deploy/006.png)

*Figura 2 - Formulario del Pipeline de Rollback APIM*

**Descripción de los parámetros de pipeline del entorno de producción:**

- GIT URL **(requerido)**: La dirección url del repositorio de Bitbucket del proyecto, por ejemplo [https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git](https://bitbucket.org/telefonica/api-ne-integracion-demodevops-oc.git)

- TAG VERSION **(requerido): El tag de la versión hasta donde se quiere realizar la reversión del servicio.**

- BACKEND URL **(opcional):** La dirección url del servicio backend para asociar con el API. También puede asociarlo a través del portal de Azure APIM.

- DELETE **(opcional)**: Si la casilla de versificación está activada elimina el API del servicio de Azure API Management.

**¿Cuándo activar el parámetro DELETE?**
La casilla de verificación **DELETE** solo se recomienda activar en aquellas API que son revertidas hasta una versión inicial y no es necesario o importante mantener el API en el servicio de Azure API Management.
