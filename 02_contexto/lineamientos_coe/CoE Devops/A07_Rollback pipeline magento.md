---
title: "Rollback pipeline magento"
module: "CoE Devops"
source_html: "A07.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Rollback pipeline magento[](A07_Rollback%20pipeline%20magento.md)

Fecha: 13-02-2023 15:26

El propósito de este documento es guiar el pipeline de rollback de despliegue de nuevas versiones de Magento que realizará la reversión de fuentes de su repositorio dado un tag de git. Este documento está dirigido a los LT, arquitecto, developers, operaciones y demás personal técnico que necesite revertir cambios sobre el despliegue de Magento.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A07_Rollback%20pipeline%20magento.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|13/02/2023|Versión inicial|Hans Farro|
​

## 1. Descripción[](A07_Rollback%20pipeline%20magento.md)

El pipeline de rollback de despliegue de nuevas versiones de Magento realizará la reversión de fuentes de su repositorio dado un tag de git, luego se aplicará los parches de kubernetes con la versión basado en la propiedad de magentoAppVersion del archivo devops.properties.

## 2. Prerequisitos[](A07_Rollback%20pipeline%20magento.md)

- Tagear el commit en Bitbucket del repositorio container-images-tdp.
- Asegurar que la propiedad magentoAppVersion.

## 3. Alcance[](A07_Rollback%20pipeline%20magento.md)

- El pipeline de Rollback magento, no realiza rollback de componentes externos o algun servicio PaaS (AKS, blob storage, BD postgres)

## 4. Procedimiento de ejecución[](A07_Rollback%20pipeline%20magento.md)

1. Ubicar la vista platform y seleccionar la carpeta platform_prod.

![Paso 1](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso1.png)

1. Ubicar el pipeline Rollback-magento y dar clic.

![Paso 2](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso2.png)

1. En el pipeline Rollback-magento clic en Build with Parameters

![Paso 3](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso3.png)

1. Especificar los parámetros del pipeline de rollback magento

GITURL: URL del repositorio del repositorio de Bitbucket. Por defecto la URL del repositorio será [https://bitbucket.org/telefonica-peru/container-images-tdp.git](https://bitbucket.org/telefonica-peru/container-images-tdp.git).
TAG: Tag de Git al cual queremos hacerle el rollback. Por defecto el tag será v1.0. **El valor por defecto se puede borrar y colocar el tag del commit al cual quiere realizar el rollback.

![Paso 4](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso4.png)

1. Visualizar que la ejecución haya finalizado correctamente

Verificar que la ejecución haya finalizado y que las etapas Checkout, Rollback y Delivery estén de color verde.

![Paso 5](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/rollback-pipeline-magento/paso5.png)
