---
title: "Reinicio de microservicios en cloud"
module: "CoE Devops"
source_html: "40.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Reinicio de microservicios en cloud[](59_Reinicio%20de%20microservicios%20en%20cloud.md)

El propósito de este documento es guiar en el uso del pipeline para reiniciar microservicios cloud.
Este documento está dirigido a los lideres tecnicos, desarrolladores, equipo de certificación, operadores y demás personal técnico que requira conocer el proceso de reinicio de microservicios.

## 1. Propósito[](59_Reinicio%20de%20microservicios%20en%20cloud.md)

Habilitar un pipeline para reiniciar de forma automatica los microservicios cloud de cada equipo.

## 2. Ejecución del pipeline[](59_Reinicio%20de%20microservicios%20en%20cloud.md)

El pipeline de reinicio de microservicios se encuentra en la carpeta Tools de cada aplicativo en Jenkins, bajo el siguiente formato: **[miaplicativo]_[entorno]/Tools/restart_microservice**

Donde:

[miaplicativo] = Es el nombre de mi iequipo o aplicativo. Por ejemplo: Visor, wappe, etc.

[entorno] = Es el entorno donde se va a ejecutar el pipeline: dev, cert o prod._

Ejemplo:  [https://devopstdp.eastus2.cloudapp.azure.com/job/webfija_dev/job/Tools/restart_microservice](https://devopstdp.eastus2.cloudapp.azure.com/job/webfija_dev/job/Tools/restart_microservice)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio.png)

Para la ejecución del pipeline, seguir los siguientes pasos:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio_1.png)

1. Ingresar a la ruta del pipeline de acuerdo con el ambiente donde se requiere el reinicio (dev, cert o prod)
2. Seleccionar la opción "Build with Parameters"
3. Ingresar el nombre del microservicios que desea reiniciar y dar click en "Ejecución"
4. Para validar la ejecución del pipeline, ingresar a la opción "Console Output" y verificar el mensaje de reinicio exitoso como se muestra en la imagen.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio_2.png)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/azure/microservicios/restart-ms-cloud/pipeline_reinicio_microservicio_3.png)
