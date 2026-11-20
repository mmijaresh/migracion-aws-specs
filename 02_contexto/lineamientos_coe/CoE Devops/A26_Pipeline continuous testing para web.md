---
title: "Pipeline continuous testing para web"
module: "CoE Devops"
source_html: "A26.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline continuous testing para web[](A26_Pipeline%20continuous%20testing%20para%20web.md)

Fecha: 22-12-2023 08:30

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma Web. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma Web con el uso de Sauce Labs.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A26_Pipeline%20continuous%20testing%20para%20web.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 22/12/2023 | Versión inicial | Marizé Mijares H. |
| 1.1 | 12/03/2024 | Actualizacion Chrome Driver | Cesar Gutierrez T. |
| ​ |  |  |  |

## # 1. Propósito[](A26_Pipeline%20continuous%20testing%20para%20web.md)

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma Web. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma Web con el uso de Sauce Labs.

## # 2. Requisitos[](A26_Pipeline%20continuous%20testing%20para%20web.md)

- Tener un pipeline de tipo FRONTEND_SELENIUM con los lineamientos de Arquitectura Digital. [Creación de pipelines de gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli)

## # 3. Configuración[](A26_Pipeline%20continuous%20testing%20para%20web.md)

A continuacion se describe la configuración ideal del archivo (devops.properties) que deberan tener los arquetipos de Web.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 | dev.flow=testautomui,pubtestresults cert.flow=testautomui,pubtestresults  # Prueba API dev.stages.testautomapi.type=testing_api_artifactory dev.stages.testautomapi.typeTest=api dev.stages.testautomapi.commandParams=clean install  # #################### CI/CD ####################### # chromeVersion=122 # Se actualiza la version a la ultima (122 a la fecha)  # Regression Test dev.stages.testautomui.type=testing_ui_artifactory dev.stages.testautomui.typeTest=regression dev.stages.testautomui.commandParams=clean install dev.stages.testautomui.tags=MigracionDown  # Publish Test Results dev.stages.pubtestresults.type=selenium  # ####################### CERTIFICATION ####################### #  # Prueba API cert.stages.testautomapi.type=testing_lib_artifactory cert.stages.testautomapi.typeTest=api cert.stages.testautomapi.commandParams=test  # Regression Test cert.stages.testautomui.type=testing_ui_artifactory cert.stages.testautomui.typeTest=regression cert.stages.testautomui.commandParams=clean install cert.stages.testautomui.tags=BajaPostPago |
| --- | --- |

Importante: Debe modificar "" por el nombre de la aplicacion que cargo en su repositorio de Artifactory. Por ejemplo, si la mesa es **genesis** deberia cargar la nueva version de la aplicacion en genesis-mobile-**ambiente**, supongamos que sea desarrollo entonces seria **genesis-mobile-dev** dentro de la carpeta **testing-web**.

## # 4. Flujo de funcionamiento del pipeline Web[](A26_Pipeline%20continuous%20testing%20para%20web.md)

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/pipeline-cont-web/TestinPipelineWeb2.jpg)
