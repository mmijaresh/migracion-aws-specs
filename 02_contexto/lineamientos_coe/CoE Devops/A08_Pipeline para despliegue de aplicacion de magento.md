---
title: "Pipeline para despliegue de aplicacion de magento"
module: "CoE Devops"
source_html: "A08.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline para despliegue de aplicacion de magento[](A08_Pipeline%20para%20despliegue%20de%20aplicacion%20de%20magento.md)

Fecha: 28-09-2022 13:35

El propósito de este documento es guiar en el uso del pipeline para despliegue de aplicacion de magento.
Este documento está dirigido a los LT, Certificador y Operaciones que necesiten realizar el despliegue inicial en un AKS (Azure Kubernetes Service) o simplemente hacer despliegues evolutivos de la aplicacion de magento.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A08_Pipeline%20para%20despliegue%20de%20aplicacion%20de%20magento.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|28/09/2022|Versión inicial|Hans Farro|
​

### # 1. Propósito[](A08_Pipeline%20para%20despliegue%20de%20aplicacion%20de%20magento.md)

El propósito de este documento es guiar en el uso del pipeline para despliegue de aplicacion de magento.
Este documento está dirigido a los LT, Certificador y Operaciones que necesiten realizar el despliegue inicial en un AKS (Azure Kubernetes Service) o simplemente hacer despliegues evolutivos de la aplicacion de magento.

### 2. Requisitos[](A08_Pipeline%20para%20despliegue%20de%20aplicacion%20de%20magento.md)

- Solicitar al frente de DevOps del CoE de Tecnología la creación del pipeline **deploy-magento-app** en los tres ambientes (dev, cert y prod) que se encuentra ubicado en la carpeta de Ecommerce.

### 3. Diagrama de flujo de CI/CD[](A08_Pipeline%20para%20despliegue%20de%20aplicacion%20de%20magento.md)

![Flujo de CI/CD para el despliegue inicial de magento](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/pipeline-app-magento/FlujodeCICDparaeldespliegueinicialdemagento.png)

### 4. Propiedades de devops[](A08_Pipeline%20para%20despliegue%20de%20aplicacion%20de%20magento.md)

Referencia de propiedades de devops para realizar el despliegue inicial de magento para el ambiente de desarrollo

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 | magentoBaseVersion=2 magentoAppVersion=2.44  # ####################### CI/CD ####################### # dev.flow=install,build,initialdeploy  # #################### DEVELOPMENT #################### # # Install dev.stages.install.type=magento_aks dev.stages.install.mysqlHost=msql-magentodbbk-dev.mysql.database.azure.com dev.stages.install.webHost=myownhost.com  # Build dev.stages.build.type=magento_docker dev.stages.build.mysqlHost=msql-magentodbbk-dev.mysql.database.azure.com dev.stages.build.redisHost=redis-genesis-cache-dev.redis.cache.windows.net  # Initial Deploy dev.stages.initialdeploy.type=magento_k8s |
| --- | --- |

Referencia de propiedades de devops para realizar el despliegue evolutivo de nuevas versions de la aplicacion magento para el ambiente de desarrollo

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 | magentoBaseVersion=2 magentoAppVersion=2.44  # ####################### CI/CD ####################### # dev.flow=build,delivery  # #################### DEVELOPMENT #################### # # Build dev.stages.build.type=magento_docker dev.stages.build.mysqlHost=msql-magentodbbk-dev.mysql.database.azure.com dev.stages.build.redisHost=redis-genesis-cache-dev.redis.cache.windows.net  # Delivery dev.stages.delivery.type=magento_k8s dev.stages.delivery.requestCpu=1 dev.stages.delivery.limitCpu=3 dev.stages.delivery.requestMemory=4Gi dev.stages.delivery.limitMemory=8Gi |
| --- | --- |
