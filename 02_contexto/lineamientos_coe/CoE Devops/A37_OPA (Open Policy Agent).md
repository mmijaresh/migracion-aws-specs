---
title: "OPA (Open Policy Agent)"
module: "CoE Devops"
source_html: "A37.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# OPA (Open Policy Agent)[](A37_OPA%20%28Open%20Policy%20Agent%29.md)

El propósito de este documento es mostrar la configuración de OPA aplicada a la securización de un clúster AKS (Azure Kubernetes Service).

Este documento está dirigido al equipo de Arquitectura Digital.

## Arquitectura de OPA[](A37_OPA%20%28Open%20Policy%20Agent%29.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/opa/opa-architecture.png)

- La solución de OPA consiste en 3 contenedores dentro del POD del microservicio: Envoy, OPA y Service.
- El cliente hace la petición al POD, el container listener es "Envoy".
- El request va desde "Envoy" hacia "OPA".
- "OPA" evalúa el request en función de las reglas contenidas en archivo con formato '.rego' almacenado en Azure.
- Si el request es aprobado entonces llega a "Service" sino devuelve un mensaje de inconformidad a "Envoy".
- "Service" realiza su función y devuelve el resultado a "Envoy" y este a su vez lo devuelve a "Client".

## Repositorios de la solución[](A37_OPA%20%28Open%20Policy%20Agent%29.md)

- OPA: operador que permite controlar los procesos de autorización de los microservicios.

[https://bitbucket.org/telefonica-peru/authz-injector.git](https://bitbucket.org/telefonica-peru/authz-injector.git)

- Políticas: archivos que contienen las reglas de evaluación.

[https://bitbucket.org/telefonica-peru/authz-cfg-polsec.git](https://bitbucket.org/telefonica-peru/authz-cfg-polsec.git)

- Pipelines en Jenkins.

[https://bitbucket.org/telefonica-peru/authz-pipelines.git](https://bitbucket.org/telefonica-peru/authz-pipelines.git)

## Orden de despliegue[](A37_OPA%20%28Open%20Policy%20Agent%29.md)

1. Desplegar la solución OPA en el clúster que contiene los microservicios a validar.

[https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_prod/job/authz-deploy-opa-microservice/](https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_prod/job/authz-deploy-opa-microservice/)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/opa/authz-deploy-opa-microservice.png)

1. Desplegar el archivo .rego que contiene las políticas que evaluarán el tráfico al microservicio designado.

[https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_prod/job/authz-build-policies-opa-microservice/](https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_prod/job/authz-build-policies-opa-microservice/)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/opa/authz-build-policies-opa-microservice.png)

1. Registrar las anotaciones necesarias para que la solución OPA se active y evalúe el tráfico al microservicio designado.

[https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_prod/job/authz-annotations-opa-microservice/](https://jenkins.genesiswebapps.net/view/gestioniac/job/gestioniac_prod/job/authz-annotations-opa-microservice/)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/opa/authz-annotations-opa-microservice.png)

## Ejemplo de imagen final de despliegue[](A37_OPA%20%28Open%20Policy%20Agent%29.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/setting-tools/opa/lens-example-image.png)
