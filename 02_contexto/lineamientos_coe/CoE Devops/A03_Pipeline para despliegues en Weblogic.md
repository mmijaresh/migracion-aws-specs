---
title: "Pipeline para despliegues en Weblogic"
module: "CoE Devops"
source_html: "A03.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Pipeline para despliegues en Weblogic[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

Fecha: 05-03-2024 11:09

El siguiente documento tiene como propósito guiar al lector en la configuración para los pipelines de Backend de Wic y cualquier otro equipo que desee automatizar los despliegues en Weblogic dentro del ambiente Onpremise. Está dirigido a los Lideres técnicos, Arquitectos, Desarrolladores, Operaciones y demás personal técnico que tenga la necesidad de configurar los pipelines para Weblogic.

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|05/03/2024|Versión inicial|Daniel Márquez|
​

## **REQUISITOS:**[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

• Tener el repositorio ya cargado en el control de versiones Bitbucket.  

## **CONSIDERACIONES:**[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

• Se debe de utilizar la [versión 2.0 del workflow devops](https://ad-tdp.azurewebsites.net/lineamientos/devops/workflow-devops-2-0)
• Se debe tener creada la carpeta cfg dentro del repositorio
• Dentro de la carpeta cfg, se debe tener los archivos devops.properties y sonar.properties.
• La versión dentro del archivo pom.xml debe tener la nomenclatura X.Y.Z.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/cfg_files.png)

## **ARCHIVO DEVOPS.PROPERTIES**[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

1. Ubicarse en la rama develop dentro del repositorio del ms  
2. Crear el archivo devops.properties dentro de la carpeta “cfg”  
3. Variables para indicar los stages por donde se ejecuta el pipeline:  

```
```

```
```

| 1 2 3 | >       dev.flow=build,publish,delivery >       cert.flow=build,publish,delivery >       prod.flow=build,publish,delivery |
| --- | --- |

**Ambiente Desarrollo**

1. Variables de la etapa Build 

```
```

```
```

| 1 2 | >       dev.stages.build.type=maven_lib_artifactory >       dev.stages.build.commandParams=clean install -DskipTests=true |
| --- | --- |

1. Variables de la etapa Publish 

```
```

```
```

| 1 | >       dev.stages.publish.type=maven_lib_artifactory |
| --- | --- |

1. Variables de la etapa Delivery. 

```
```

```
```

| 1 | >       dev.stages.delivery.type=weblogic_op |
| --- | --- |

**Ambiente Certificación**

1. Variables de la etapa Build  

```
```

```
```

| 1 2 | >       cert.stages.build.type=maven_lib_artifactory >       cert.stages.build.commandParams=clean install -DskipTests=true |
| --- | --- |

1. Variables de la etapa Publish   

```
```

```
```

| 1 | >       cert.stages.publish.type=maven_lib_artifactory |
| --- | --- |

1. Variables de la etapa Delivery 

```
```

```
```

| 1 | >       cert.stages.delivery.type=weblogic_op |
| --- | --- |

**Ambiente Producción**

1. Variables de la etapa Publish 

```
```

```
```

| 1 | >       prod.stages.publish.type=maven_promote |
| --- | --- |

1. Variables de la etapa Delivery 

```
```

```
```

| 1 | >       prod.stages.delivery.type=weblogic_op |
| --- | --- |

**Ejemplo de archivo devops.properties**

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 | >       dev.flow=build,publish,delivery >       cert.flow=build,publish >       prod.flow=publish > >       # ####################### DEVELOPMENT ####################### # > >       # Build >       dev.stages.build.type=maven_lib_artifactory >       dev.stages.build.commandParams=clean install -DskipTests=true > >       # Publish >       dev.stages.publish.type=maven_lib_artifactory > >       # Delivery >       dev.stages.delivery.type=weblogic_op > >       # ####################### CERTIFICATION ####################### # > >       # Build >       cert.stages.build.type=maven_lib_artifactory >       cert.stages.build.commandParams=clean install -DskipTests=true > >       # Publish >       cert.stages.publish.type=maven_lib_artifactory > >       # Delivery >       cert.stages.delivery.type=weblogic_op > >       # ####################### PRODUCTION ####################### # > >       # Publish (Promote) >       prod.stages.publish.type=maven_promote > >       # Delivery >       prod.stages.delivery.type=weblogic_op |
| --- | --- |

## **ARCHIVO SONAR.PROPERTIES**[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

•   Crear el archivo “sonar.properties” dentro de la carpeta cfg
•   Tener en consideración que la variable sonar.projectName corresponde al nombre del registro que se creará en SonarQube 

```
```

```
```

| 1  2  3  4  5  6  7  8  9 10 11 12 13 | >       maven.test.skip=true >       # datos del proyecto >       sonar.host.url=http://10.226.12.46:9000 >       # sonar >       sonar.tests=src/test/java >       sonar.sources=src/main/java >       sonar.java.binaries=target >       sonar.coverage.jacoco.reportPaths=target/jacoco.exec >       sonar.coverage.jacoco.xmlReportPaths=target/site/jacoco/jacoco.xml >       # codificacion >       sonar.sourceEncoding=UTF-8 >       # librerias >       sonar.java.libraries=/home/jenkins/.m2/repository/org/projectlombok/lombok/1.18.20/lombok-1.18.20.jar |
| --- | --- |

## **EJECUTAR PIPELINE EN EL AMBIENTE DESARROLLO**[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

***En caso de tener más de un servidor para desplegar en Weblogic, por favor contactar con el equipo de DevOps de AD​***

1. Si se desea ejecutar el pipeline desde una rama feature en específico se debe marcar la opción "FEATURE_BRANCH" o en caso no se seleccione esta opción, se ejecutará por defecto desde la rama develop

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/pipeline_deploy_dev.png)

## **EJECUTAR PIPELINE EN EL AMBIENTE CERTIFICACIÓN**[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

***En caso de tener más de un servidor para desplegar en Weblogic, por favor contactar con el equipo de DevOps de AD​***

1. El pipeline se ejecutará automáticamente al dar clic en el botón construir

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/pipeline_deploy_cert.png)

1. Como resultado generará un rama release con la nomenclatura release/-rc.<#build>. La versión se obtiene del archivo pom.xml y el build es un contador que aumentará en 1 por cada ejecución. Esta rama release generada es la que se promoverá a la rama master cuando se ejecute el pipeline en producción

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/release_branch_pipeline.png)

## **EJECUTAR PIPELINE EN EL AMBIENTE PRODUCCIÓN**[](A03_Pipeline%20para%20despliegues%20en%20Weblogic.md)

***En caso de tener más de un servidor para desplegar en Weblogic, por favor contactar con el equipo de DevOps de AD​***

1. Cuando se ejecute el pipeline, pedirá una rama release (generada en el ambiente de certificación), la cual se integrará en la rama master.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/weblogic/pipeline-deploy/pipeline_prod.png)

1. Al finalizar se integrará la rama release colocada en el paso anterior con la rama master.
