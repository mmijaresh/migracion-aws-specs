---
title: "Pipeline continuous testing para android"
module: "CoE Devops"
source_html: "A25.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline continuous testing para android[](A25_Pipeline%20continuous%20testing%20para%20android.md)

Fecha: 28-04-2022 11:07

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma Android. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma Android.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A25_Pipeline%20continuous%20testing%20para%20android.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|28/04/2022|Versión inicial|Hans Farro|
|2.0|20/06/2023|Versión actualizada Android 11|Javier Rengifo|
|3.0|19/03/2024|Actualizacion de devops.properties|Cesar Gutierrez T.|
​

## # 1. Propósito[](A25_Pipeline%20continuous%20testing%20para%20android.md)

El propósito de este documento consiste en guiar en la configuración de pipelines de continuous testing para la plataforma Android. Este documento está dirigido a los Lideres Tecnicos (LT), arquitectos, desarrolladores, operaciones y demás personal técnico que necesiten realizar pruebas automatizadas de aplicaciones moviles en la plataforma Android.

## # 2. Requisitos[](A25_Pipeline%20continuous%20testing%20para%20android.md)

- Tener un pipeline de tipo MOBILE_SELENIUM con los lineamientos de Arquitectura Digital. [Creación de pipelines de gencli](https://ad-tdp.azurewebsites.net/lineamientos/devops/modelo-operativos/crear-pipelines-con-gencli)

## # 3. Configuración para nuevos arquetipos[](A25_Pipeline%20continuous%20testing%20para%20android.md)

Dentro del directorio cfg del proyecto (sino existe crearlo), crear el archivo devops.properties con el contenido de referencia.

Referencia de configuración en el devops.properties:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/pipeline-cont-android/conf-continuous-testing-para-android.png)

Detalle paso a paso:

```
```

```
```

| 1 | # ####################### CI/CD ####################### # |
| --- | --- |

Aqui se coloca el nombre del APK que se debe de encontrar en el repositorio **genesis-mobile-dev**

```
```

```
```

| 1 2 3 | # ####################### STAGES ####################### # dev.flow=testautomapp,pubtestresults cert.flow=testautomapp,pubtestresults |
| --- | --- |

Por ambiente DEV (Desarrollo) y CERT (Certificación) se definen los stages por los que pasara su código de pruebas automatizadas, siendo **testautomapp** donde se conecte mediante un contenedor a una máquina virtual y proceda a enviar comandos que validen el estado de appium, selenium grid y emuladores. Posteriormente, se instalará el APK que especifico en el devops.properties y modificará las propiedades de conexión al dispositivo emulado que especifico en el devops.properties para finalmente  ejecutar su código con el comando que especifico en **commandParams**

```
```

```
```

| 1 2 3 4 5 6 7 | # Testing Mobile Selenium dev.stages.testautomapp.apkName=[NombreDeApk].apk dev.stages.testautomapp.type=android_platform dev.stages.testautomapp.device=nexus5_api29 dev.stages.testautomapp.commandParams=clean install dev.stages.testautomapp.releaseRepo=genesis-mvn-prd dev.stages.testautomapp.snapshotRepo=genesis-mvn-dev |
| --- | --- |

En **type** debe indicarse android_platform, luego en **device** el dispositivo con el que se quiere ejecutar las pruebas automatizadas, por el momento estan disponibles los dispositivos **nexus5_api29** (Nexus 5 Android 10) y **pixel4_api30** (Pixel 4 Android 11). Luego en **comandParams** pasar el comando de maven a ejecutar.
Se reemplaza [NombreDeApk] por el nombre del apk.

```
```

```
```

| 1 2 | # Publish Test Results dev.stages.pubtestresults.type=selenium_testmobile |
| --- | --- |

En **pubtestresults** colocar el **type** por defecto **selenium_testmobile** ello servirá para generar artefactos, reporte de pruebas y almacenar el reporte en formato HTML en un blob storage.

## # 4. Configuración para arquetipos legacy[](A25_Pipeline%20continuous%20testing%20para%20android.md)

Incluir la palabra **old** en el nombre del pipeline puede ser en cualquier parte, pero se recomienda ponerlo al final.
**Por ejemplo:** test-convergente-mimovistar-app-android-old.
Dentro del directorio cfg del proyecto (sino existe crearlo), crear el archivo devops.properties con el contenido de referencia.

Referencia de configuración en el devops.properties:

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/testing-continuo/pipeline-cont-android/conf-continuous-testing-para-android.png)

Detalle paso a paso:

Aqui se coloca el nombre del APK que se encuentra en el repositorio **genesis-mobile-dev**

```
```

```
```

| 1 2 3 | # ####################### STAGES ####################### # dev.flow=testautomapp,pubtestresults cert.flow=testautomapp,pubtestresults |
| --- | --- |

Por ambiente DEV (Desarrollo) y CERT (Certificación) se definen los stages por los que pasara su código de pruebas automatizadas, siendo **testautomapp** donde se conecte mediante un contenedor a una máquina virtual y proceda a enviar comandos que validen el estado de appium, selenium grid y emuladores. Posteriormente, se instalará el APK que especifico en el devops.properties y modificará las propiedades de conexión al dispositivo emulado que especifico en el devops.properties para finalmente  ejecutar su código con el comando que especifico en **commandParams**
Se define el nombre del apk reemplazando [NombreDeAPK] con el nombre real del apk.

```
```

```
```

| 1 2 3 4 5 | # Testing Mobile Selenium dev.stages.testautomapp.apkName=[NombreDeAPK].apk dev.stages.testautomapp.type=android_platform dev.stages.testautomapp.device=pixel4_api30 dev.stages.testautomapp.commandParams=clean install |
| --- | --- |

En **type** debe indicarse android_platform, luego en **device** el dispositivo con el que se quiere ejecutar las pruebas automatizadas, por el momento estan disponibles los dispositivos **nexus5_api29** (Nexus 5 Android 10) y **pixel4_api30** (Pixel 4 Android 11). Luego en **comandParams** pasar el comando de maven a ejecutar.

```
```

```
```

| 1 2 | # Publish Test Results dev.stages.pubtestresults.type=selenium_testmobile |
| --- | --- |

En **pubtestresults** colocar el **type** por defecto **selenium_testmobile**, ello servirá para generar reporte de pruebas y almacenar la evidencia en formato DOCX y videos en un blob storage.
