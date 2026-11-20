---
title: "Flujo del pase a producción de un microservicio"
module: "CoE Devops"
source_html: "51.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Flujo del pase a producción de un microservicio[](57_Flujo%20del%20pase%20a%20producci%C3%B3n%20de%20un%20microservicio.md)

## Importante[](57_Flujo%20del%20pase%20a%20producci%C3%B3n%20de%20un%20microservicio.md)

**Antes de realizar el pase a produccion, el Lider Tecnico debe crear un Pull Request de la rama de release/certification a la rama master o main.**

Ejemplo de creación del Pull Request (PR) en Bitbucket

![Ejemplo pull request](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/pullrequestexample.png)

## 1. Detalle del flujo de pase a produccion de un microservicio[](57_Flujo%20del%20pase%20a%20producci%C3%B3n%20de%20un%20microservicio.md)

A continuación, se detalla el flujo del pase a producción de un microservicio:
En un pase a producción mediante el flujo ágil se tiene en cuenta la ejecución de un pipeline que se encarga de realizar el despliegue a producción de un microservicio, es requisito indispensable contar la certificación del microservicio para el despliegue en producción. El pipeline consiste en 4 etapas que se detallan a continuación:
1. Checkout: En espacio de trabajo contenerizado se realiza la clonación del repositorio de Bitbucket donde se encuentra el código fuente del microservicio y se cambia a la rama master o main.
2. Publish: Se busca y descarga el artefacto (JAR y POM) del microservicio en el repositorio de certificación de la mesa en Artifactory, la version del microservicio a descargar se obtiene del archivo pom.xml. Luego de realizar la descarga del artefacto se procede a publicarlo en el repositorio de producción de la mesa en Artifactory.

![Publish Artifactory](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/etapapublish.png)

**Requisito: Es indispensable y responsabilidad del LT que la versión del pom.xml en producción sea la misma que se ha certificado.**

En un pase a producción se debe revisar el archivo pom.xml donde debemos ver principalmente estas etiquetas señaladas en la imagen a continuación (artifactId y version):

![Pomxml](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/pomxml.png)

1. Package: Se construye una imagen Docker con el Dockerfile del directorio cfg, tomando como argumento el nombre del microservicio y la version del pom.xml. Luego se publica la imagen en registro de contenedores de Azure con el nombre del microservicio y como etiqueta la versión.
EJEMPLO: El microservicioA con la version 1.2.0 es publicado en el registro de contenedores como una imagen bajo la nomenclatura microservicioA:1.2.0-latest.

![ACRPackage](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/packageACR.png)

1. Delivery: Clona un chart de Helm, el cual sirve como plantilla para el despliegue de microservicios en un clúster de Kubernetes, luego se instala el release de Helm con el nombre del microservicio y su version.

## 2. Comparativa de etapas en certificación vs producción:[](57_Flujo%20del%20pase%20a%20producci%C3%B3n%20de%20un%20microservicio.md)

![flujo comparativo entre ambientes de certificacion y producccion](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/prod-flow-microservices/flujodepasesaproducciondemicroservicios.png)

## 3. Posterior al despliegue[](57_Flujo%20del%20pase%20a%20producci%C3%B3n%20de%20un%20microservicio.md)

Posterior al despliegue del microservicio en el pipeline, se crean o actualizan un conjunto de recursos de Kubernetes útiles para el funcionamiento del microservicio, dentro de estos recursos se encuentran:
1. Deployment: Es donde vive la aplicación de microservicio como un conjunto de contenedores (PODS).
2. Service: Es una abstracción que define un conjunto lógico de PODS y una política para acceder a ellos. Se define el puerto interno y el conjunto de PODS asociados al microservicio en un solo recurso de Kubernetes denominado servicio.
3. Ingress Controller: Es un controlador que exponer las rutas HTTPS desde el exterior a servicios dentro del clúster. Este recurso expone un enlace que permite el uso del microservicio desde cualquier cliente (navegador).
