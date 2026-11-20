---
title: "Pipeline continuous testing para iOS con Sauce Labs"
module: "CoE Devops"
source_html: "A24.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline continuous testing para iOS con Sauce Labs[](A24_Pipeline%20continuous%20testing%20para%20iOS%20con%20Sauce%20Labs.md)

Fecha: 16-06-2022 14:38

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma iOS. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma iOS con el uso de Sauce Labs.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A24_Pipeline%20continuous%20testing%20para%20iOS%20con%20Sauce%20Labs.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|16/06/2022|Versión inicial|Hans Farro|
|2.0|19/03/2024|Actualizacion de devops.properties|Hans Farro|
​

## # 1. Propósito[](A24_Pipeline%20continuous%20testing%20para%20iOS%20con%20Sauce%20Labs.md)

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma iOS. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma iOS con el uso de Sauce Labs.

## # 2. Requisitos[](A24_Pipeline%20continuous%20testing%20para%20iOS%20con%20Sauce%20Labs.md)

- Tener un pipeline de tipo MOBILE_SELENIUM con los lineamientos de Arquitectura Digital. [Creación de pipelines de gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli)

## # 3. Configuración[](A24_Pipeline%20continuous%20testing%20para%20iOS%20con%20Sauce%20Labs.md)

A continuacion se describe la configuración ideal del archivo (devops.properties) que deberan tener los arquetipos de iOS.

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 | # ####################### CI/CD ####################### #  # ####################### STAGES ####################### # dev.flow=testautomapp,pubtestresults cert.flow=testautomapp,pubtestresults  # ####################### DEVELOPMENT ####################### # # Testing Mobile Selenium dev.stages.testautomapp.appName=[NombreDeApp].zip dev.stages.testautomapp.type=ios_platform dev.stages.testautomapp.commandParams=clean install -Dspring.profiles.active=ios  # Publish Test Results dev.stages.pubtestresults.type=selenium_testmobile  # ####################### CERTIFICATION ####################### # # Testing Mobile Selenium cert.stages.testautomapp.type=ios_platform cert.stages.testautomapp.commandParams=clean install -Dspring.profiles.active=ios  # Publish Test Results cert.stages.pubtestresults.type=selenium_testmobile |
| --- | --- |

Importante: Debe modificar "[NombreDeApp]" por el nombre de la aplicacion que cargo en su repositorio de Artifactory. Por ejemplo, si la mesa es **genesis** deberia cargar la nueva version de la aplicacion en genesis-mobile-**ambiente**, supongamos que sea desarrollo entonces seria **genesis-mobile-dev** dentro de la carpeta **testing-ios**.

## # 4. Estructura de repositorio en Artifactory[](A24_Pipeline%20continuous%20testing%20para%20iOS%20con%20Sauce%20Labs.md)

`.
<mesa>-mobile-<ambiente>
├── testing-ios
│   ├── Mi_Movistar_App.ipa
│   └── Mi_Movistar_Peru_12.2.38.zip
├── convergente.apk
└── app-debug-P11.apk`
 Referencia : Estructura de un repositorio en Artifactory donde se guardarán las aplicaciones.

## # 5. Flujo de funcionamiento del pipeline iOS.[](A24_Pipeline%20continuous%20testing%20para%20iOS%20con%20Sauce%20Labs.md)

![Referencia flujo de funcionamiento del pipeline iOS](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/ios-sauce-labs/FlujodepipelineiOS.png)
