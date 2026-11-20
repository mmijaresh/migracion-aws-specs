---
title: "Flujo despliegue Bitbucket Jenkins"
module: "CoE Devops"
source_html: "15.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Flujo despliegue Bitbucket Jenkins[](16_Flujo%20despliegue%20Bitbucket%20Jenkins.md)

Consideraciones para el desarrollo y despliegue utilizando Bitbucket y Jenkins.

# Despliegue en el ambiente DESARROLLO[](16_Flujo%20despliegue%20Bitbucket%20Jenkins.md)

Para trabajar en el ambiente de desarrollo se tienen los siguientes escenarios:

## # ** Branch FEATURE**[](16_Flujo%20despliegue%20Bitbucket%20Jenkins.md)

Los equipos de desarrollo pueden trabajar de forma independiente sobre ramas del tipo FEATURE y desplegar el cambio puntual en el ambiente de desarrollo.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-jenkins-deploy/flujo_feature.png)

Para ello, al ingresar a Jenkins, seleccionar el checkbox "FEATURE_BRANCH" e ingresar el nombre de la rama,

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-jenkins-deploy/pipeline_desarrollo.png)

Si no selecciona el checkbox, por defecto el pipeline desplegará la versión que se encuentre en la rama "DEVELOP".

## **Branch DEVELOP**[](16_Flujo%20despliegue%20Bitbucket%20Jenkins.md)

Una vez que se tengan los cambios listos, estos pasan a la rama "DEVELOP". Para ello, el desarrollador genera una Pull Request que es aprobado y mergeado por el Líder Técnico, y al realizar el merge, de forma automatica se ejecuta el despliegue en el ambiente de desarrollo.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/bb-jenkins-deploy/flujo_develop.png)
